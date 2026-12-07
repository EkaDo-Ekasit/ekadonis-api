#!/usr/bin/env python3
"""Conservative mm9 ISL1 ChIP/ATAC/RNA integration from public GEO processed files.

Only BED inputs are treated as 0-based, half-open. Other tabular peak schemas are
audited but held until their coordinate convention is explicitly established.
Nearest-TSS links are associations, never causal assignments.
"""
from pathlib import Path
import csv, gzip, hashlib, io, json, re, tarfile, urllib.request

ROOT=Path("results/isl1_run027"); RAW=ROOT/"raw"; EX=ROOT/"extracted"
RAW.mkdir(parents=True,exist_ok=True); EX.mkdir(parents=True,exist_ok=True)
URLS={
 "GSE126400_peaks":"https://www.ncbi.nlm.nih.gov/geo/download/?acc=GSE126400&file=GSE126400_Day5_CPC_Isl1_peaks.txt.gz&format=file",
 "GSE79699_ISL1_BED":"https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM2101nnn/GSM2101276/suppl/GSM2101276_isl-7d_peaks.tss.bed.gz",
 "GSE81815_CPC_ATAC_BED":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE81nnn/GSE81815/suppl/GSE81815_Day5_CPC_control_ATAC_seq_peaks_annot.bed.gz",
 "GSE110436_EMBRYO_ATAC":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE110nnn/GSE110436/suppl/GSE110436_E8_75_control_ATAC-seq_peaks_annot.txt.gz",
 "GSE126401_CPC_RNA":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126401/suppl/GSE126401_Day5_CPC_Isl1_quanty_transcripts_diff_expr.txt.gz",
 "GSE126406_EMBRYO_RNA":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126406/suppl/GSE126406_E8_75_Isl1_KO_quanty_transcripts_diff_expr.txt.gz",
 "GSE126398_EMBRYO_CHIP":"https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM3597nnn/GSM3597759/suppl/GSM3597759_E8_75_Isl1_ChIP_seq_peaks.txt.gz",
 "mm9_refGene":"https://hgdownload.soe.ucsc.edu/goldenPath/mm9/database/refGene.txt.gz",
}
def download(key,url):
 p=RAW/(key+(".tar" if url.endswith(".tar") else ".gz"))
 if not p.exists():
  req=urllib.request.Request(url,headers={"User-Agent":"NEBULA-ISL1-RUN027/1.0"})
  with urllib.request.urlopen(req,timeout=300) as r, p.open("wb") as w:
   while True:
    b=r.read(1024*1024)
    if not b: break
    w.write(b)
 return p,hashlib.sha256(p.read_bytes()).hexdigest()
def read_gz(p):
 b=p.read_bytes()
 try: return gzip.decompress(b)
 except OSError: return b
archive_manifest=[]
def tar_text_members(p,archive):
 out=[]
 with tarfile.open(p,"r:*",ignore_zeros=True) as tf:
  for m in tf.getmembers():
   archive_manifest.append({"archive":archive,"member":m.name,"size_bytes":m.size,"is_file":m.isfile()})
   if not m.isfile(): continue
   n=m.name.lower()
   if n.endswith((".bed",".bed.gz",".txt",".txt.gz",".tsv",".tsv.gz")) and m.size<80_000_000:
    f=tf.extractfile(m)
    if f:
     raw=f.read()
     try: raw=gzip.decompress(raw)
     except OSError: pass
     out.append((m.name,raw.decode("utf-8",errors="replace")))
 return out
def parse_bed(name,txt,dataset,context):
 rows=[]
 for ln in txt.splitlines():
  if not ln.strip() or ln.startswith(("#","track","browser")): continue
  a=re.split(r"\s+",ln.strip())
  if len(a)<3 or not a[1].isdigit() or not a[2].isdigit(): continue
  st,en=int(a[1]),int(a[2])
  if en<=st or not re.match(r"^(chr)?([0-9]+|X|Y|M|MT)$",a[0]): continue
  rows.append({"dataset":dataset,"context":context,"source_file":name,"chrom":a[0] if a[0].startswith("chr") else "chr"+a[0],"start":st,"end":en,"coordinate_convention":"BED_0_BASED_HALF_OPEN"})
 return rows
def parse_refgene(p):
 data=read_gz(p).decode("utf-8",errors="replace"); genes=[]
 for ln in data.splitlines():
  a=ln.split("\t")
  if len(a)<13: continue
  try:
   chrom=a[2]; strand=a[3]; txs=int(a[4]); txe=int(a[5]); name=a[12]
   tss=txs if strand=="+" else txe-1
   genes.append((chrom,tss,name,strand,txs,txe))
  except (ValueError,IndexError): pass
 return genes
def nearest_gene(peak,genes):
 chrom=peak["chrom"]; mid=(peak["start"]+peak["end"])//2
 best=None
 for g in genes:
  if g[0]!=chrom: continue
  d=abs(mid-g[1])
  if best is None or d<best[0]: best=(d,g)
 if best is None: return ("","")
 return (best[1][2],best[0])
def parse_rna_table(name,txt):
 low=name.lower()
 context="Day5_mouse_CPC" if ("day5" in low or "cpc" in low or "gse126401" in low) else ("E8.75_mouse_embryo" if ("e8" in low or "embryo" in low or "gse126406" in low) else "UNRESOLVED")
 lines=[x for x in txt.splitlines() if x.strip() and not x.startswith("#")]
 if len(lines)<2: return []
 delim="\t" if "\t" in lines[0] else ","
 head=[re.sub(r"[^a-z0-9]","",x.lower()) for x in lines[0].split(delim)]
 def col(opts):
  for o in opts:
   if o in head: return head.index(o)
  return None
 gi=col(["symbol","genesymbol","gene_name","genename","gene","externalgeneid","geneid","name"])
 fi=col(["log2foldchange","log2fc","logfc","foldchange"])
 pi=col(["padj","fdr","adjpvalue","pvalue","pval"])
 if gi is None: return []
 out=[]
 for ln in lines[1:]:
  a=ln.split(delim)
  if len(a)<=gi: continue
  gene=a[gi].strip()
  if not gene: continue
  fc=a[fi].strip() if fi is not None and len(a)>fi else ""
  pv=a[pi].strip() if pi is not None and len(a)>pi else ""
  out.append({"gene":gene,"log2fc":fc,"pvalue_or_padj":pv,"source_file":name,"context":context})
 return out
def parse_annotated_peak_table(name,txt,dataset,context):
 lines=[x for x in txt.splitlines() if x.strip()]
 if not lines: return []
 header=lines[0].lstrip("#").split("\t")
 norm=[re.sub(r"[^a-z0-9]","",x.lower()) for x in header]
 def idx(opts):
  for x in opts:
   if x in norm: return norm.index(x)
  return None
 ci=idx(["chr","chrom","chromosome"]); si=idx(["start"]); ei=idx(["end"])
 gi=idx(["symbol","genesymbol","gene"]); di=idx(["distancetotss","distancetss","distance_to_tss"])
 if ci is None or si is None or ei is None: return []
 out=[]
 for ln in lines[1:]:
  a=ln.split("\t")
  try:
   chrom=a[ci].strip(); st=int(a[si]); en=int(a[ei])
   if en<=st or not re.match(r"^(chr)?([0-9]+|X|Y|M|MT)$",chrom): continue
   gene=a[gi].strip() if gi is not None and len(a)>gi else ""
   dist=a[di].strip() if di is not None and len(a)>di else ""
   out.append({"dataset":dataset,"context":context,"source_file":name,"chrom":chrom if chrom.startswith("chr") else "chr"+chrom,"start":st,"end":en,"source_gene":gene,"source_tss_distance":dist,"coordinate_convention":"UNVERIFIED_ANNOTATED_TABLE"})
  except (ValueError,IndexError): pass
 return out
def overlap(a,b):
 return a["chrom"]==b["chrom"] and min(a["end"],b["end"])>max(a["start"],b["start"])
def write_tsv(path,fields,rows):
 with path.open("w",newline="",encoding="utf-8") as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter="\t",extrasaction="ignore"); w.writeheader(); w.writerows(rows)

manifest=[]; downloaded={}
for k,u in URLS.items():
 try:
  p,sha=download(k,u); downloaded[k]=p
  manifest.append({"source":k,"url":u,"file":str(p),"sha256":sha,"size_bytes":p.stat().st_size,"status":"DOWNLOADED"})
 except Exception as e:
  manifest.append({"source":k,"url":u,"file":"","sha256":"","size_bytes":"","status":"DOWNLOAD_FAILED:"+str(e)[:300]})
# Inspect the two GEO archives without extracting bigWig payloads to disk.
members=[]
for k in ("GSE80383_RAW","GSE126398_RAW"):
 if k in downloaded:
  try:
   vals=tar_text_members(downloaded[k],k)
   for n,t in vals: members.append((k,n,t))
   with tarfile.open(downloaded[k],"r:*",ignore_zeros=True) as tf:
    for m in tf.getmembers():
     if m.isfile() and m.name.lower().endswith((".bw",".bigwig")):
      manifest.append({"source":k+"_TRACK","url":"","file":m.name,"sha256":"","status":"ARCHIVE_BIGWIG_MEMBER_NOT_EXTRACTED"})
  except Exception as e:
   manifest.append({"source":k+"_TAR_INSPECTION","url":"","file":"","sha256":"","status":"FAILED:"+str(e)[:300]})
# Published ChIP peak inputs: BED is safe; the Day5 GEO TXT is schema-audited and held unless explicit BED header.
chip=[]; chip_annotated=[]; coordinate_audit=[]
if "GSE79699_ISL1_BED" in downloaded:
 raw=read_gz(downloaded["GSE79699_ISL1_BED"]).decode("utf-8",errors="replace")
 vals=parse_bed("GSM2101276_isl-7d_peaks.tss.bed.gz",raw,"GSE79699","Day7_mESC_cardiac_EB")
 chip.extend(vals)
 coordinate_audit.append({"source":"GSE79699 GSM2101276 BED","rows":len(vals),"build":"mm9","convention":"BED_0_BASED_HALF_OPEN","status":"ACCEPTED_BED"})
if "GSE126400_peaks" in downloaded:
 raw=read_gz(downloaded["GSE126400_peaks"]).decode("utf-8",errors="replace")
 first=[x for x in raw.splitlines() if x.strip()][:8]
 parsed=parse_annotated_peak_table("GSE126400_Day5_CPC_Isl1_peaks.txt.gz",raw,"GSE126400","Day5_mouse_CPC")
 chip_annotated.extend(parsed)
 coordinate_audit.append({"source":"GSE126400 Day5 CPC peaks TXT","rows":len(parsed),"build":"mm9","convention":"UNVERIFIED_ANNOTATED_TABLE","status":"PARSED_HOLD_COORDINATE_CONVENTION","header_preview":" | ".join(first)[:1000]})
# Direct published embryonic ISL1 ChIP peak table; one IP only.
if "GSE126398_EMBRYO_CHIP" in downloaded:
 raw=read_gz(downloaded["GSE126398_EMBRYO_CHIP"]).decode("utf-8",errors="replace")
 parsed=parse_annotated_peak_table("GSM3597759_E8_75_Isl1_ChIP_seq_peaks.txt.gz",raw,"GSE126398","E8.75_mouse_embryo")
 chip_annotated.extend(parsed)
 coordinate_audit.append({"source":"GSE126398 GSM3597759 embryo ChIP peaks","rows":len(parsed),"build":"mm9","convention":"UNVERIFIED_ANNOTATED_TABLE","status":"PARSED_HOLD_SINGLE_IP_AND_COORDINATE_CONVENTION"})
# Identify published ATAC BED peak tables and RNA differential-expression tables in GEO archives.
atac=[]; atac_annotated=[]; rna=[]
for archive,name,txt in members:
 low=name.lower()
 if ("atac" in low and "peak" in low and low.endswith((".bed",".bed.gz",".txt",".txt.gz",".tsv",".tsv.gz"))):
  ds="GSE110436" if ("e8" in low or "embryo" in low) else ("GSE81815" if ("day5" in low or "cpc" in low) else archive)
  ctx="E8.75_mouse_embryo" if ds=="GSE110436" else ("Day5_mouse_CPC" if ds=="GSE81815" else "UNRESOLVED")
  vals=parse_bed(name,txt,ds,ctx)
  if vals:
   atac.extend(vals); coordinate_audit.append({"source":name,"rows":len(vals),"build":"mm9","convention":"BED_0_BASED_HALF_OPEN","status":"ACCEPTED_BED"})
 if ("diff_expr" in low or "quanty_transcripts" in low or "differential" in low) and low.endswith((".txt",".txt.gz",".tsv",".tsv.gz")):
  rr=parse_rna_table(name,txt)
  if rr: rna.extend(rr)
# Direct published CPC BED and embryonic annotated ATAC peak table.
if "GSE81815_CPC_ATAC_BED" in downloaded:
 raw=read_gz(downloaded["GSE81815_CPC_ATAC_BED"]).decode("utf-8",errors="replace")
 vals=parse_bed("GSE81815_Day5_CPC_control_ATAC_seq_peaks_annot.bed.gz",raw,"GSE81815","Day5_mouse_CPC")
 atac.extend(vals)
 coordinate_audit.append({"source":"GSE81815 CPC ATAC BED","rows":len(vals),"build":"mm9","convention":"BED_0_BASED_HALF_OPEN","status":"ACCEPTED_BED"})
if "GSE110436_EMBRYO_ATAC" in downloaded:
 raw=read_gz(downloaded["GSE110436_EMBRYO_ATAC"]).decode("utf-8",errors="replace")
 vals=parse_annotated_peak_table("GSE110436_E8_75_control_ATAC-seq_peaks_annot.txt.gz",raw,"GSE110436","E8.75_mouse_embryo")
 atac_annotated.extend(vals)
 coordinate_audit.append({"source":"GSE110436 E8.75 ATAC annotated TXT","rows":len(vals),"build":"mm9","convention":"UNVERIFIED_ANNOTATED_TABLE","status":"PARSED_HOLD_COORDINATE_CONVENTION"})
for key,ctx in (("GSE126401_CPC_RNA","Day5_mouse_CPC"),("GSE126406_EMBRYO_RNA","E8.75_mouse_embryo")):
 if key in downloaded:
  raw=read_gz(downloaded[key]).decode("utf-8",errors="replace")
  rr=parse_rna_table(key+".txt.gz",raw)
  for x in rr: x["context"]=ctx
  rna.extend(rr)
# De-duplicate the same GEO sample file when it appears in both the SuperSeries and SubSeries archives.
def dedupe(rows,keys):
 seen=set(); out=[]
 for row in rows:
  k=tuple(row.get(x,"") for x in keys)
  if k in seen: continue
  seen.add(k); out.append(row)
 return out
chip_annotated=dedupe(chip_annotated,["dataset","source_file","chrom","start","end"])
atac=dedupe(atac,["dataset","source_file","chrom","start","end"])
atac_annotated=dedupe(atac_annotated,["dataset","source_file","chrom","start","end"])
rna=dedupe(rna,["context","gene","source_file"])
# Nearest TSS using UCSC mm9 refGene is explicitly associative only.
genes=[]
if "mm9_refGene" in downloaded:
 try: genes=parse_refgene(downloaded["mm9_refGene"])
 except Exception: genes=[]
for p in chip:
 p["nearest_gene"],p["tss_distance_bp"]=nearest_gene(p,genes)
 p["gene_link_type"]="NEAREST_TSS_ASSOCIATION_ONLY" if p["nearest_gene"] else "UNASSIGNED"
# RNA expression is linked only through nearest-TSS gene symbol; this is not enhancer causality.
rna_by={(r["context"],r["gene"].upper()):r for r in rna}
rna_genes_by_context={}
for r in rna: rna_genes_by_context.setdefault(r["gene"].upper(),set()).add(r["context"])
peak_rna=[]
for p in chip:
 gene=p.get("nearest_gene","").upper()
 r=rna_by.get((p["context"],gene))
 mismatch=bool(gene and gene in rna_genes_by_context and p["context"] not in rna_genes_by_context[gene])
 peak_rna.append({"chip_dataset":p["dataset"],"chip_context":p["context"],"chrom":p["chrom"],"start":p["start"],"end":p["end"],"nearest_gene":p.get("nearest_gene",""),"tss_distance_bp":p.get("tss_distance_bp",""),"rna_context":r.get("context","") if r else "","rna_source":r.get("source_file","") if r else "","rna_log2fc":r.get("log2fc","") if r else "","rna_pvalue_or_padj":r.get("pvalue_or_padj","") if r else "","link_status":"NEAREST_TSS_PLUS_SAME_CONTEXT_RNA_MATCH_NOT_CAUSAL" if r else ("CONTEXT_MISMATCH_NO_JOIN" if mismatch else "NO_MATCH_OR_RNA_FILE_UNAVAILABLE")})
# Source-annotated gene-symbol joins are kept separate from coordinate certainty.
for p in chip_annotated:
 gene=p.get("source_gene","").upper()
 r=rna_by.get((p["context"],gene))
 mismatch=bool(gene and gene in rna_genes_by_context and p["context"] not in rna_genes_by_context[gene])
 peak_rna.append({"chip_dataset":p["dataset"],"chip_context":p["context"],"chrom":p["chrom"],"start":p["start"],"end":p["end"],"nearest_gene":p.get("source_gene",""),"tss_distance_bp":p.get("source_tss_distance",""),"rna_context":r.get("context","") if r else "","rna_source":r.get("source_file","") if r else "","rna_log2fc":r.get("log2fc","") if r else "","rna_pvalue_or_padj":r.get("pvalue_or_padj","") if r else "","link_status":("SAME_MODEL_CONTEXT_CROSS_COHORT_RNA_JOIN_NOT_CAUSAL" if p["dataset"]=="GSE126400" else "SIMILAR_DEVELOPMENTAL_WINDOW_CROSS_COHORT_RNA_JOIN_NOT_CAUSAL") if r else ("CONTEXT_MISMATCH_NO_JOIN" if mismatch else "NO_MATCH_OR_RNA_FILE_UNAVAILABLE")})
# Coordinate overlap is computed only for same-context mm9 BED sets.
chip_atac=[]
for c in chip:
 for a in atac:
  if c["context"]==a["context"] and overlap(c,a):
   chip_atac.append({"chip_dataset":c["dataset"],"atac_dataset":a["dataset"],"context":c["context"],"chip_chrom":c["chrom"],"chip_start":c["start"],"chip_end":c["end"],"atac_source":a["source_file"],"atac_start":a["start"],"atac_end":a["end"],"overlap_bp":min(c["end"],a["end"])-max(c["start"],a["start"]),"status":"BED_INTERVAL_OVERLAP_ONLY"})
write_tsv(ROOT/"SOURCE_MANIFEST_RUN027.tsv",["source","url","file","sha256","size_bytes","status"],manifest)
write_tsv(ROOT/"ARCHIVE_MEMBER_MANIFEST_RUN027.tsv",["archive","member","size_bytes","is_file"],archive_manifest)
preview=[]
for archive,name,txt in members:
 if any(x in name.lower() for x in ("atac","diff_expr","quanty_transcripts","peak")):
  preview.append("### "+archive+" :: "+name+"\n"+"\n".join(txt.splitlines()[:6]))
for key in ("GSE126400_peaks","GSE126398_EMBRYO_CHIP","GSE81815_CPC_ATAC_BED","GSE110436_EMBRYO_ATAC","GSE126401_CPC_RNA","GSE126406_EMBRYO_RNA"):
 if key in downloaded:
  raw=read_gz(downloaded[key]).decode("utf-8",errors="replace")
  preview.append("### "+key+"\n"+"\n".join(raw.splitlines()[:8]))
(ROOT/"SOURCE_PREVIEWS_RUN027.txt").write_text("\n\n".join(preview)[:50000],encoding="utf-8")
write_tsv(ROOT/"COORDINATE_AUDIT_RUN027.tsv",["source","rows","build","convention","status","header_preview"],coordinate_audit)
write_tsv(ROOT/"CHIP_ATAC_OVERLAP_RUN027.tsv",["chip_dataset","atac_dataset","context","chip_chrom","chip_start","chip_end","atac_source","atac_start","atac_end","overlap_bp","status"],chip_atac)
sensitivity=[]
for c in chip_annotated:
 if c["context"]!="Day5_mouse_CPC": continue
 for conv,st,en in (("AS_REPORTED_AS_0_BASED_HALF_OPEN",c["start"],c["end"]),("AS_1_BASED_CLOSED_TO_0_BASED_HALF_OPEN",max(0,c["start"]-1),c["end"])):
  probe={"chrom":c["chrom"],"start":st,"end":en}
  for a in atac+atac_annotated:
   if c["context"]!=a["context"]: continue
   ast=a["start"]
   aen=a["end"]
   if a in atac_annotated and conv=="AS_1_BASED_CLOSED_TO_0_BASED_HALF_OPEN": ast=max(0,ast-1)
   aprob={"chrom":a["chrom"],"start":ast,"end":aen}
   if overlap(probe,aprob):
    sensitivity.append({"chip_dataset":c["dataset"],"context":c["context"],"candidate_convention":conv,"chrom":c["chrom"],"candidate_start":st,"candidate_end":en,"atac_source":a["source_file"],"atac_start":ast,"atac_end":aen,"overlap_bp":min(en,aen)-max(st,ast),"status":"SENSITIVITY_ONLY_COORDINATE_CONVENTION_UNVERIFIED"})
write_tsv(ROOT/"CHIP_ATAC_OVERLAP_SENSITIVITY_RUN027.tsv",["chip_dataset","context","candidate_convention","chrom","candidate_start","candidate_end","atac_source","atac_start","atac_end","overlap_bp","status"],sensitivity)
write_tsv(ROOT/"PEAK_RNA_NEAREST_TSS_RUN027.tsv",["chip_dataset","chip_context","chrom","start","end","nearest_gene","tss_distance_bp","rna_context","rna_source","rna_log2fc","rna_pvalue_or_padj","link_status"],peak_rna)
status={
 "run":"RUN027","genome_build":"mm9","chip_bed_rows":len(chip),"atac_bed_rows":len(atac),
 "chip_annotated_table_rows":len(chip_annotated),"atac_annotated_table_rows":len(atac_annotated),"chip_atac_overlap_pairs":len(chip_atac),"chip_atac_sensitivity_pairs":len(sensitivity),"rna_rows_parsed":len(rna),"peak_rna_rows":len(peak_rna),
 "rna_link_status_counts":{k:sum(1 for x in peak_rna if x["link_status"]==k) for k in sorted(set(x["link_status"] for x in peak_rna))},
 "atac_sensitivity_pairs_by_context":{k:sum(1 for x in sensitivity if x["context"]==k) for k in sorted(set(x["context"] for x in sensitivity))},
 "archive_text_members":len(members),"archive_members_total":len(archive_manifest),
 "nearest_gene_method":"UCSC mm9 refGene nearest TSS; association only",
 "coordinate_rule":"Only explicit BED inputs accepted as 0-based half-open; other schemas held",
 "causal_status":"NOT_ESTABLISHED","raw_read_recomputation":"NOT_PERFORMED",
 "context_separation":["Day5_mouse_CPC","Day7_mESC_cardiac_EB","E8.75_mouse_embryo"],
 "notes":["No cross-context interval overlap is performed.","RNA links are nearest-TSS gene-symbol joins only.","Missing archive members or schema mismatches remain HOLD.","GSE126398 single IP is descriptive and not replicate-reproducible."]
}
(ROOT/"RUN027_STATUS.json").write_text(json.dumps(status,indent=2),encoding="utf-8")
print(json.dumps(status,indent=2))
