#!/usr/bin/env python3
"""RUN026: published-coordinate import, provenance/schema audit and context-aware ATAC/RNA links.
No raw-read reprocessing; no causal claims. Unknown schemas/conventions remain HOLD.
"""
from pathlib import Path
import csv, gzip, hashlib, io, json, re, tarfile, urllib.request

OUT=Path("results/isl1_run026"); OUT.mkdir(parents=True,exist_ok=True); RAW=Path("work/isl1_run026_raw"); RAW.mkdir(parents=True,exist_ok=True)
STATUS=[]; AUDIT=[]; PEAKS=[]; ATAC=[]; RNA=[]
UA="NEBULA-ISL1-RUN026/1.1 (public GEO research)"
SOURCES=[
 {"id":"GSE126400","context":"Day5_mouse_CPC","build":"mm9","kind":"CHIP","file":"GSE126400_Day5_CPC_Isl1_peaks.txt.gz","url":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126400/suppl/GSE126400_Day5_CPC_Isl1_peaks.txt.gz","format":"homer_annot","convention":"PENDING_TSS_DISTANCE_CROSSCHECK"},
 {"id":"GSE79699","context":"Day7_mESC_cardiac_EB","build":"mm9","kind":"CHIP","file":"GSM2101276_isl-7d_peaks.tss.bed.gz","url":"https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM2101nnn/GSM2101276/suppl/GSM2101276_isl-7d_peaks.tss.bed.gz","format":"bed","convention":"BED_0_BASED_HALF_OPEN"},
 {"id":"GSE79699","context":"Day7_mESC_cardiac_EB","build":"mm9","kind":"CHIP","file":"GSM2101276_isl1-7d_peaks.xls.gz","url":"https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM2101nnn/GSM2101276/suppl/GSM2101276_isl1-7d_peaks.xls.gz","format":"macs_xls","convention":"MACS_XLS_1_BASED_INCLUSIVE"},
]
def fetch(url,name):
 p=RAW/name
 req=urllib.request.Request(url,headers={"User-Agent":UA})
 with urllib.request.urlopen(req,timeout=240) as r: data=r.read()
 p.write_bytes(data)
 return p,hashlib.sha256(data).hexdigest(),len(data)
def read_text(p):
 b=p.read_bytes()
 try: return gzip.decompress(b).decode("utf-8",errors="replace")
 except (OSError,EOFError): return b.decode("utf-8",errors="replace")
def splitline(line):
 return line.rstrip("\r\n").split("\t") if "\t" in line else re.split(r"\s+",line.strip())
def norm(s): return re.sub(r"[^a-z0-9]","",s.lower().lstrip("#"))
def chrom_ok(s): return bool(re.match(r"^(chr)?([0-9]+|X|Y|M|MT)$",str(s),re.I))
def parse_bed(txt,source):
 rows=[]
 for line in txt.splitlines():
  if not line.strip() or line.startswith("#"): continue
  a=splitline(line)
  if len(a)<3 or not chrom_ok(a[0]): continue
  try:
   st,en=int(a[1]),int(a[2])
   if st<0 or en<=st: continue
   summit=None; method="NOT_PROVIDED"
   if len(a)>=10:
    try:
     off=int(a[9])
     if off>=0: summit=st+off; method="PUBLISHED_NARROWPEAK_OFFSET"
    except ValueError: pass
   if summit is None: summit=(st+en)//2; method="MIDPOINT_PROXY"
   score=None
   if len(a)>4:
    try: score=float(a[4])
    except ValueError: pass
   rows.append({"dataset":source["id"],"context":source["context"],"build":source["build"],"kind":source["kind"],"chrom":a[0],"start":st,"end":en,"summit":summit,"summit_method":method,"score":score,"coordinate_convention":"BED_0_BASED_HALF_OPEN","origin":"PUBLISHED_PROCESSED"})
  except (ValueError,IndexError): continue
 return rows,{"schema":"BED_like","first_data_fields":len(splitline(next((x for x in txt.splitlines() if x.strip() and not x.startswith("#")),"")))}
def parse_table(txt,source):
 lines=txt.splitlines(); preview=[x for x in lines if x.strip()][:25]
 # Keep #PeakID headers; discard other comment lines.
 candidates=[x for x in lines if x.strip() and (not x.startswith("#") or re.search(r"chr|chrom|start|end",x,re.I))]
 header_i=None; fields=[]
 for i,line in enumerate(candidates[:40]):
  vals=splitline(line); ns=[norm(x) for x in vals]
  if any(x in ("chr","chrom","chromosome") for x in ns) and any(x in ("start","chromstart") for x in ns) and any(x in ("end","chromend") for x in ns):
   header_i=i; fields=vals; break
 if header_i is None:
  # Strict headerless BED-like fallback only if the first three fields validate in several rows.
  valid=[]
  for line in candidates[:12]:
   a=splitline(line)
   if len(a)>=3 and chrom_ok(a[0]) and a[1].isdigit() and a[2].isdigit() and int(a[2])>int(a[1]): valid.append(a)
  if len(valid)>=3:
   rows,meta=parse_bed("\n".join("\t".join(x) for x in valid),source)
   for r in rows: r["coordinate_convention"]="BED_LIKE_ASSUMPTION_HOLD"
   return rows,{"schema":"HEADERLESS_BED_LIKE_ASSUMPTION_HOLD","validated_preview_rows":len(valid),"header":None}
  return [],{"schema":"UNRECOGNIZED_HOLD","header":None,"preview":preview}
 normfields={norm(x):i for i,x in enumerate(fields)}
 def col(keys):
  for k in keys:
   if k in normfields:return normfields[k]
  return None
 ci=col(["chr","chrom","chromosome"]); si=col(["start","chromstart"]); ei=col(["end","chromend"])
 if None in (ci,si,ei): return [],{"schema":"HEADER_FOUND_BUT_COORD_COLUMNS_MISSING_HOLD","header":fields,"preview":preview}
 scorei=col(["score","pileup","foldenrichment","foldenrich","logp","pvalue"])
 sumi=col(["summit","peak"]); dti=col(["distance_to_tss"]); rfi=col(["refseq"]); syi=col(["symbol","genesymbol"])
 rows=[]
 for line in candidates[header_i+1:]:
  a=splitline(line)
  if len(a)<=max(ci,si,ei) or not chrom_ok(a[ci]):continue
  try:
   rawst,rawen=int(float(a[si])),int(float(a[ei]))
   if source["format"]=="macs_xls":
    st,en=rawst-1,rawen
   else:
    st,en=rawst,rawen
   if st<0 or en<=st:continue
   summit=None; method="NOT_PROVIDED"
   if sumi is not None and len(a)>sumi:
    try:
     sv=int(float(a[sumi]))
     if source["format"]=="macs_xls":
      summit=(st+sv-1) if 0<=sv<=(en-st+1) else sv-1
      method="MACS_XLS_SUMMIT_INTERPRETATION_REQUIRES_SOURCE_CHECK"
     else:
      summit=sv; method="PUBLISHED_SUMMIT_FIELD"
    except ValueError:pass
   if summit is None:
    summit=(st+en)//2; method="MIDPOINT_PROXY"
   score=None
   if scorei is not None and len(a)>scorei:
    try:score=float(a[scorei])
    except ValueError:pass
   rows.append({"dataset":source["id"],"context":source["context"],"build":source["build"],"kind":source["kind"],"chrom":a[ci],"start":st,"end":en,"summit":summit,"summit_method":method,"score":score,"coordinate_convention":source["convention"],"reported_tss_distance":(int(float(a[dti])) if dti is not None and len(a)>dti and re.match(r"^-?\d+$",a[dti]) else None),"refseq":(a[rfi] if rfi is not None and len(a)>rfi else ""),"gene_symbol":(a[syi] if syi is not None and len(a)>syi else ""),"raw_start":rawst,"raw_end":rawen,"origin":"PUBLISHED_PROCESSED"})
  except (ValueError,IndexError):continue
 return rows,{"schema":"tabular","header":fields,"coordinate_columns":{"chrom":fields[ci],"start":fields[si],"end":fields[ei]},"rows_parsed":len(rows)}
def parse_rna(txt):
 lines=[x for x in txt.splitlines() if x.strip() and not x.startswith("#")]
 if not lines:return [],{"schema":"EMPTY"}
 h=splitline(lines[0]); nh=[norm(x) for x in h]
 def find(opts):
  for o in opts:
   if o in nh:return nh.index(o)
  return None
 gi=find(["gene","genesymbol","symbol","geneid","gene_name","external_gene_name","transcript"])
 lfi=find(["log2foldchange","logfc","log2fc","logfoldchange"])
 pi=find(["padj","fdr","adjpval","adjustedpvalue","qvalue"])
 pvi=find(["pvalue","pval"])
 if gi is None:return [],{"schema":"RNA_HEADER_UNRECOGNIZED_HOLD","header":h,"preview":lines[:5]}
 rows=[]
 for line in lines[1:]:
  a=splitline(line)
  if len(a)<=gi:continue
  g=a[gi].strip()
  if not g:continue
  def val(i):
   try:return float(a[i]) if i is not None and len(a)>i and a[i] not in ("","NA","NaN") else None
   except ValueError:return None
  rows.append({"gene":g,"log2FC":val(lfi),"padj":val(pi),"pvalue":val(pvi)})
 return rows,{"schema":"RNA_DE_table","header":h,"gene_column":h[gi],"log2FC_column":h[lfi] if lfi is not None else None,"padj_column":h[pi] if pi is not None else None,"rows_parsed":len(rows)}
def download_atac_tar():
 rna_text=None; bed=None; member=None
 url="https://ftp.ncbi.nlm.nih.gov/geo/series/GSE80nnn/GSE80383/suppl/GSE80383_RAW.tar"
 p,sha,size=fetch(url,"GSE80383_RAW.tar")
 with tarfile.open(p,"r:") as tf:
  names=tf.getnames()
  candidates=[n for n in names if "CPC" in n.upper() and "ATAC" in n.upper() and "PEAK" in n.upper() and n.lower().endswith((".bed",".txt",".bed.gz",".txt.gz"))]
  if not candidates:
   candidates=[n for n in names if "ATAC" in n.upper() and "PEAK" in n.upper() and n.lower().endswith((".bed",".txt",".bed.gz",".txt.gz"))]
  if candidates:
   member=candidates[0]; f=tf.extractfile(member)
   if f:
    raw=f.read(); bed=(gzip.decompress(raw).decode("utf-8",errors="replace") if member.lower().endswith(".gz") else raw.decode("utf-8",errors="replace"))
  rna_candidates=[n for n in names if "quanty_transcripts_diff_expr.txt" in n.lower()]
  if rna_candidates:
   rf=tf.extractfile(rna_candidates[0])
   if rf:
    rawr=rf.read(); rna_text=(gzip.decompress(rawr).decode("utf-8",errors="replace") if rna_candidates[0].lower().endswith(".gz") else rawr.decode("utf-8",errors="replace"))
 if bed is not None:
  out=RAW/"GSE81815_Day5_CPC_ATAC_peaks.bed";out.write_text(bed)
  src={"id":"GSE81815","context":"Day5_mouse_CPC","build":"mm9","kind":"ATAC","format":"bed"}
  rows,meta=parse_bed(bed,src)
 else:
  rows=[]; meta={"schema":"ATAC_MEMBER_NOT_FOUND_HOLD","archive_peak_members":[n for n in names if "PEAK" in n.upper() and n.lower().endswith((".bed",".txt",".bed.gz",".txt.gz"))][:100]}
 rna_rows=[]; rna_meta={"schema":"RNA_MEMBER_NOT_FOUND_HOLD"}
 if rna_text is not None:
  rp=RAW/"Day5_CPC_Isl1_quanty_transcripts_diff_expr.txt";rp.write_text(rna_text)
  rna_rows,rna_meta=parse_rna(rna_text)
 return rows,{"archive":url,"archive_sha256":sha,"archive_bytes":size,"member":member,"rows":len(rows),"schema":meta},rna_rows,{"member":rna_candidates[0] if rna_candidates else None,"sha256":hashlib.sha256(rna_text.encode()).hexdigest() if rna_text is not None else None,"rows":len(rna_rows),"schema":rna_meta}
# Import published ChIP and RNA sources independently; preserve diagnostics on failure.
for s in SOURCES:
 try:
  p,sha,size=fetch(s["url"],s["file"])
  txt=read_text(p)
  if s["format"]=="bed": rows,meta=parse_bed(txt,s)
  elif s["format"]=="rna_table": rows,meta=parse_rna(txt)
  else: rows,meta=parse_table(txt,s)
  if s["kind"]=="CHIP": PEAKS.extend(rows)
  AUDIT.append({"dataset":s["id"],"context":s["context"],"build":s["build"],"kind":s["kind"],"file":s["file"],"sha256":sha,"bytes":size,"rows":len(rows),"meta":meta,"url":s["url"]})
  STATUS.append(s["id"]+":"+("IMPORTED" if rows else "SCHEMA_HOLD"))
  if s["kind"]=="RNA_DE": RNA=rows
 except Exception as e:
  AUDIT.append({"dataset":s["id"],"context":s["context"],"file":s["file"],"status":"DOWNLOAD_OR_PARSE_HOLD","error":str(e),"url":s["url"]})
  STATUS.append(s["id"]+":HOLD:"+str(e))
# ATAC matched Day5 CPC, from the GSE81815 series raw archive of processed tracks.
try:
 ATAC,ameta,RNA,rmeta=download_atac_tar()
 AUDIT.append({"dataset":"GSE81815","context":"Day5_mouse_CPC","build":"mm9","kind":"ATAC","status":"IMPORTED","meta":ameta})
 STATUS.append("GSE81815:IMPORTED")
 AUDIT.append({"dataset":"GSE126401","context":"Day5_mouse_CPC","build":"mm9","kind":"RNA_DE","status":"IMPORTED" if RNA else "SCHEMA_OR_MEMBER_HOLD","meta":rmeta})
 STATUS.append("GSE126401:"+( "IMPORTED" if RNA else "HOLD"))
except Exception as e:
 AUDIT.append({"dataset":"GSE81815","status":"DOWNLOAD_OR_PARSE_HOLD","error":str(e)})
 AUDIT.append({"dataset":"GSE126401","status":"HOLD","error":"Shared GSE80383 archive unavailable"})
 STATUS.append("GSE81815:HOLD:"+str(e))
 STATUS.append("GSE126401:HOLD")
# Chromosome bounds for mm9 coordinate validation.
try:
 cp,csha,csize=fetch("https://hgdownload.soe.ucsc.edu/goldenPath/mm9/bigZips/mm9.chrom.sizes","mm9.chrom.sizes")
 CHRS={a[0]:int(a[1]) for a in (x.split() for x in cp.read_text().splitlines()) if len(a)>=2}
except Exception as e:
 CHRS={}; AUDIT.append({"dataset":"UCSC_mm9_chrom_sizes","status":"HOLD","error":str(e)})
# Conservative nearest-TSS association using UCSC mm9 refGene; this is proximity, not enhancer-target proof.
GENES=[]
try:
 gp,gsha,gsize=fetch("https://hgdownload.soe.ucsc.edu/goldenPath/mm9/database/refGene.txt.gz","mm9.refGene.txt.gz")
 for line in read_text(gp).splitlines():
  a=line.split("\t")
  if len(a)<13 or not chrom_ok(a[2]): continue
  try:
   txs,txe=int(a[4]),int(a[5]); strand=a[3]; tss=txs if strand=="+" else txe-1
   GENES.append({"chrom":a[2],"tss":tss,"symbol":a[12],"strand":strand,"refseq":a[1]})
  except (ValueError,IndexError): continue
 AUDIT.append({"dataset":"UCSC_mm9_refGene","status":"IMPORTED","sha256":gsha,"bytes":gsize,"transcripts":len(GENES),"url":"https://hgdownload.soe.ucsc.edu/goldenPath/mm9/database/refGene.txt.gz"})
except Exception as e:
 AUDIT.append({"dataset":"UCSC_mm9_refGene","status":"HOLD","error":str(e)})
# Infer GSE126400 coordinate convention empirically from its RefSeq and distance_to_TSS annotations.
REFSEQ={re.sub(r"\.\d+$","",g["refseq"]):g for g in GENES}
gse=[p for p in PEAKS if p["dataset"]=="GSE126400" and p.get("reported_tss_distance") is not None and p.get("refseq")]
counts={"BED_0_BASED_HALF_OPEN":0,"HOMER_1_BASED_INCLUSIVE":0}; tested=0
for p in gse:
 g=REFSEQ.get(re.sub(r"\.\d+$","",p["refseq"]))
 if not g: continue
 tested+=1; d=p["reported_tss_distance"]
 mids={"BED_0_BASED_HALF_OPEN":(p["raw_start"]+p["raw_end"])/2,"HOMER_1_BASED_INCLUSIVE":(p["raw_start"]-1+p["raw_end"])/2}
 for conv,mid in mids.items():
  signed=(mid-g["tss"])*(1 if g["strand"]=="+" else -1)
  if round(signed)==d: counts[conv]+=1
rates={k:(v/tested if tested else 0) for k,v in counts.items()}
best=max(rates,key=rates.get)
chosen=best if tested>=500 and rates[best]>=0.80 and rates[best]-min(rates.values())>=0.05 else None
if chosen:
 for p in PEAKS:
  if p["dataset"]=="GSE126400":
   if chosen=="HOMER_1_BASED_INCLUSIVE": p["start"]=p["raw_start"]-1; p["end"]=p["raw_end"]
   else: p["start"]=p["raw_start"]; p["end"]=p["raw_end"]
   p["coordinate_convention"]=chosen
   p["summit"]=(p["start"]+p["end"])//2; p["summit_method"]="MIDPOINT_PROXY"
AUDIT.append({"dataset":"GSE126400_coordinate_convention_crosscheck","tested_refseq_rows":tested,"matches":counts,"rates":rates,"selected_convention":chosen or "HOLD"})
# Validate intervals, annotate ATAC overlap only within identical Day5 CPC/mm9 context.
for p in PEAKS:
 size=CHRS.get(p["chrom"])
 p["coordinate_valid"]=bool(size is not None and p["coordinate_convention"] not in ("UNKNOWN","BED_LIKE_ASSUMPTION_HOLD","PENDING_TSS_DISTANCE_CROSSCHECK") and p["start"]>=0 and p["end"]>p["start"] and p["end"]<=size)
 overlaps=[a for a in ATAC if a["chrom"]==p["chrom"] and a["start"]<p["end"] and a["end"]>p["start"]] if p["context"]=="Day5_mouse_CPC" and p["coordinate_valid"] else []
 p["atac_overlap_count"]=len(overlaps)
 p["atac_link"]="OVERLAP" if overlaps else ("NO_OVERLAP_IN_IMPORTED_ATAC" if p["context"]=="Day5_mouse_CPC" and p["coordinate_valid"] and ATAC else ("NOT_TESTED_UNVALIDATED_COORDINATES" if p["context"]=="Day5_mouse_CPC" and not p["coordinate_valid"] else "NOT_TESTED_CONTEXT_OR_ATAC_UNAVAILABLE"))
 p["rna_link_status"]="GENE_LINK_PENDING"
# Verify GSE126400 coordinate convention against published RefSeq and distance_to_TSS annotations.
REFSEQ={re.sub(r"\.\d+$","",g["refseq"]):g for g in GENES}
gse=[p for p in PEAKS if p["dataset"]=="GSE126400" and p.get("reported_tss_distance") is not None and p.get("refseq")]
counts={"BED_0_BASED_HALF_OPEN":0,"HOMER_1_BASED_INCLUSIVE":0}; tested=0
for p in gse:
 g=REFSEQ.get(re.sub(r"\.\d+$","",p["refseq"]))
 if not g: continue
 tested+=1; d=p["reported_tss_distance"]
 mids={"BED_0_BASED_HALF_OPEN":(p["raw_start"]+p["raw_end"])/2,"HOMER_1_BASED_INCLUSIVE":(p["raw_start"]-1+p["raw_end"])/2}
 for conv,mid in mids.items():
  signed=(mid-g["tss"])*(1 if g["strand"]=="+" else -1)
  if abs(round(signed)-d)<=1: counts[conv]+=1
rates={k:(v/tested if tested else 0) for k,v in counts.items()}
best=max(rates,key=rates.get)
chosen=best if tested>=500 and rates[best]>=0.80 and rates[best]-min(rates.values())>=0.05 else None
if chosen:
 for p in PEAKS:
  if p["dataset"]=="GSE126400":
   p["start"]=p["raw_start"]-1 if chosen=="HOMER_1_BASED_INCLUSIVE" else p["raw_start"]
   p["end"]=p["raw_end"]; p["coordinate_convention"]=chosen
   p["summit"]=(p["start"]+p["end"])//2; p["summit_method"]="MIDPOINT_PROXY"
AUDIT.append({"dataset":"GSE126400_coordinate_convention_crosscheck","tested_refseq_rows":tested,"matches":counts,"rates":rates,"selected_convention":chosen or "HOLD"})
# Re-evaluate coordinate bounds and matched-context ATAC overlaps after convention verification.
for p in PEAKS:
 size=CHRS.get(p["chrom"])
 p["coordinate_valid"]=bool(size is not None and p["coordinate_convention"] not in ("UNKNOWN","BED_LIKE_ASSUMPTION_HOLD","PENDING_TSS_DISTANCE_CROSSCHECK") and p["start"]>=0 and p["end"]>p["start"] and p["end"]<=size)
 overlaps=[a for a in ATAC if a["chrom"]==p["chrom"] and a["start"]<p["end"] and a["end"]>p["start"]] if p["context"]=="Day5_mouse_CPC" and p["coordinate_valid"] else []
 p["atac_overlap_count"]=len(overlaps)
 p["atac_link"]="OVERLAP" if overlaps else ("NO_OVERLAP_IN_IMPORTED_ATAC" if p["context"]=="Day5_mouse_CPC" and p["coordinate_valid"] and ATAC else ("NOT_TESTED_UNVALIDATED_COORDINATES" if p["context"]=="Day5_mouse_CPC" and not p["coordinate_valid"] else "NOT_TESTED_CONTEXT_OR_ATAC_UNAVAILABLE"))
RNA_BY_GENE={re.sub(r"[^a-z0-9]","",r["gene"].lower()):r for r in RNA}
for p in PEAKS:
 if p["context"]!="Day5_mouse_CPC" or not p.get("coordinate_valid"):
  p["nearest_gene"]=""; p["nearest_tss_distance_bp"]=""; p["rna_gene_match"]="NOT_TESTED_CONTEXT" if p["context"]!="Day5_mouse_CPC" else "NOT_TESTED_UNVALIDATED_COORDINATES"; p["gene_link_evidence"]="HOLD_UNVALIDATED_COORDINATES"; continue
 mid=(p["start"]+p["end"])//2
 candidates=[g for g in GENES if g["chrom"]==p["chrom"]]
 if candidates:
  nearest=min(candidates,key=lambda g:abs(g["tss"]-mid))
  dist=0 if p["start"]<=nearest["tss"]<p["end"] else abs(nearest["tss"]-mid)
  p["nearest_gene"]=nearest["symbol"]; p["nearest_tss_distance_bp"]=dist
  rr=RNA_BY_GENE.get(re.sub(r"[^a-z0-9]","",nearest["symbol"].lower()))
  if rr:
   p["rna_gene_match"]="MATCH_BY_NEAREST_TSS_SYMBOL"
   p["rna_log2FC"]=rr["log2FC"]; p["rna_padj"]=rr["padj"]; p["rna_pvalue"]=rr["pvalue"]
   p["gene_link_evidence"]="NEAREST_TSS_PLUS_DAY5_CPC_RNA_DE; CANDIDATE_ONLY"
  else:
   p["rna_gene_match"]="NO_SYMBOL_MATCH_IN_RNA_TABLE"
   p["rna_log2FC"]=""; p["rna_padj"]=""; p["rna_pvalue"]=""; p["gene_link_evidence"]="NEAREST_TSS_ONLY"
 else:
  p["nearest_gene"]=""; p["nearest_tss_distance_bp"]=""; p["rna_gene_match"]="NO_REFGENE_ON_CHROM"; p["gene_link_evidence"]="UNAVAILABLE"
# Export data and diagnostics.
fields=["dataset","cell_context","genome_build","kind","chromosome","start_0based","end_exclusive","summit_0based","summit_method","score","coordinate_convention","coordinate_valid","atac_overlap_count","atac_link","nearest_gene","nearest_tss_distance_bp","rna_gene_match","rna_log2FC","rna_padj","rna_pvalue","gene_link_evidence","coordinate_origin"]
with (OUT/"PUBLISHED_PEAKS_NORMALIZED_RUN026.tsv").open("w",newline="") as f:
 w=csv.writer(f,delimiter="\t");w.writerow(fields)
 for p in PEAKS:w.writerow([p["dataset"],p["context"],p["build"],p["kind"],p["chrom"],p["start"],p["end"],p["summit"],p["summit_method"],p["score"],p["coordinate_convention"],p.get("coordinate_valid"),p.get("atac_overlap_count"),p.get("atac_link"),p.get("nearest_gene",""),p.get("nearest_tss_distance_bp",""),p.get("rna_gene_match",""),p.get("rna_log2FC",""),p.get("rna_padj",""),p.get("rna_pvalue",""),p.get("gene_link_evidence",""),p["origin"]])
with (OUT/"ATAC_PEAKS_GSE81815_RUN026.tsv").open("w",newline="") as f:
 w=csv.writer(f,delimiter="\t");w.writerow(["chromosome","start_0based","end_exclusive","summit_0based","summit_method","score","cell_context","genome_build"])
 for a in ATAC:w.writerow([a["chrom"],a["start"],a["end"],a["summit"],a["summit_method"],a["score"],a["context"],a["build"]])
with (OUT/"RNA_DIFFERENTIAL_GSE126401_RUN026.tsv").open("w",newline="") as f:
 w=csv.writer(f,delimiter="\t");w.writerow(["gene_or_transcript_id","log2FC","padj","pvalue"])
 for r in globals().get("RNA",[]):w.writerow([r["gene"],r["log2FC"],r["padj"],r["pvalue"]])
(OUT/"SCHEMA_AUDIT_RUN026.json").write_text(json.dumps(AUDIT,indent=2))
(OUT/"RUN026_STATUS.txt").write_text("STATUS="+("|".join(STATUS))+"\nCHIP_ROWS="+str(len(PEAKS))+"\nATAC_ROWS="+str(len(ATAC))+"\nRNA_ROWS="+str(len(globals().get("RNA",[])))+"\nRAW_READS_RECOMPUTED=NO\nGSE126398_EMBRYO_CHIP=NOT_IMPORTED_SINGLE_IP_EXPLORATORY_ONLY\nGENE_LINK=NEAREST_TSS_CANDIDATE_ONLY; NOT_CAUSAL; NO_ENHANCER_TARGET_CLAIM\nUNKNOWN_COORDINATE_CONVENTION=HOLD\n")
print(json.dumps({"status":STATUS,"chip_rows":len(PEAKS),"atac_rows":len(ATAC),"rna_rows":len(globals().get("RNA",[])),"audit":AUDIT},indent=2))
