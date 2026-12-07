#!/usr/bin/env python3
"""RUN031: Day-5 CPC coordinate/schema audit, ChIP-ATAC overlap,
Day-7 GSE79700 SRA mapping, and conservative peak-to-gene integration.
No nearest-TSS causal inference; Day-5 CPC and Day-7 EB remain separate.
"""
from pathlib import Path
import csv, gzip, hashlib, json, re, urllib.request

OUT=Path("results/isl1_run031"); RAW=Path("work/isl1_run031_raw")
OUT.mkdir(parents=True,exist_ok=True); RAW.mkdir(parents=True,exist_ok=True)
UA="NEBULA-N001-ISL1-RUN031/1.0 (public research provenance)"
URLS={
 "day5_chip":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126400/suppl/GSE126400_Day5_CPC_Isl1_peaks.txt.gz",
 "day5_atac":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE81nnn/GSE81815/suppl/GSE81815_Day5_CPC_control_ATAC_seq_peaks_annot.bed.gz",
 "day5_rna":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126401/suppl/GSE126401_Day5_CPC_Isl1_quanty_transcripts_diff_expr.txt.gz",
 "mm9_sizes":"https://hgdownload.soe.ucsc.edu/goldenPath/mm9/bigZips/mm9.chrom.sizes",
 "mm9_refgene":"https://hgdownload.soe.ucsc.edu/goldenPath/mm9/database/refGene.txt.gz",
}
RUNS=["SRR3309944","SRR3309945","SRR3309946","SRR3309947"]

def get(url,name):
 p=RAW/name
 req=urllib.request.Request(url,headers={"User-Agent":UA})
 with urllib.request.urlopen(req,timeout=300) as r: b=r.read()
 p.write_bytes(b)
 return p,hashlib.sha256(b).hexdigest(),len(b)

def text(p):
 b=p.read_bytes()
 try: b=gzip.decompress(b)
 except (OSError,EOFError): pass
 return b.decode("utf-8",errors="replace")

def rows(p):
 lines=[x for x in text(p).splitlines() if x.strip() and not x.startswith(("#","track","browser"))]
 if not lines:return [],[]
 # GEO annotated peak table is tab-delimited; preserve exact header.
 first=lines[0].split("\t")
 if len(first)==1:first= re.split(r"\s+",lines[0].strip())
 data=[]
 for line in lines[1:]:
  c=line.split("\t")
  if len(c)==1:c=re.split(r"\s+",line.strip())
  if len(c)>=len(first):data.append(c)
 return first,data

def norm(s): return re.sub(r"[^a-z0-9]","",s.lower())

def pick(header,*aliases):
 m={norm(x):i for i,x in enumerate(header)}
 for a in aliases:
  if norm(a) in m:return m[norm(a)]
 return None

def parse_intervals(header,data,chrom_sizes,mode):
 ci=pick(header,"chr","chrom","chromosome","seqnames")
 si=pick(header,"start","chromstart","peakstart")
 ei=pick(header,"end","chromend","peakend")
 if None in (ci,si,ei): return [],{"status":"HOLD_SCHEMA","reason":"No unambiguous chromosome/start/end columns"}
 out=[]; invalid=0
 for r in data:
  try:
   c=r[ci]; s=int(float(r[si])); e=int(float(r[ei]))
   if mode=="ONE_BASED_CLOSED": s-=1
   if c not in chrom_sizes or s<0 or e<=s or e>chrom_sizes.get(c,-1): invalid+=1; continue
   out.append((c,s,e))
  except Exception: invalid+=1
 return out,{"status":"PARSED","mode":mode,"rows":len(data),"valid":len(out),"invalid":invalid,
             "columns":{"chrom":header[ci],"start":header[si],"end":header[ei]}}

def overlap(a,b):
 idx={}
 for c,s,e in b: idx.setdefault(c,[]).append((s,e))
 out=[]
 for c,s,e in a:
  for x,y in idx.get(c,[]):
   if s<y and x<e: out.append((c,s,e,x,y,max(s,x),min(e,y)))
 return out

def write_tsv(path,header,data):
 with path.open("w",newline="",encoding="utf-8") as f:
  w=csv.writer(f,delimiter="\t"); w.writerow(header); w.writerows(data)

def ena_run_metadata():
 q=",".join(RUNS)
 fields="run_accession,experiment_accession,sample_accession,study_accession,scientific_name,library_name,library_strategy,library_source,library_selection,experiment_title,sample_title,sample_alias,experiment_alias,fastq_ftp"
 url="https://www.ebi.ac.uk/ena/portal/api/filereport?accession="+q+"&result=read_run&fields="+fields+"&format=tsv"
 req=urllib.request.Request(url,headers={"User-Agent":UA})
 with urllib.request.urlopen(req,timeout=120) as r: body=r.read().decode()
 lines=body.splitlines()
 if len(lines)<2:return [],url
 return list(csv.DictReader(lines,delimiter="\t")),url

def main():
 manifest=[]
 downloaded={}
 for key,url in URLS.items():
  try:
   p,sha,n=get(url,key+(".gz" if url.endswith(".gz") else ".txt"))
   downloaded[key]=p; manifest.append({"key":key,"url":url,"sha256":sha,"bytes":n,"status":"DOWNLOADED"})
  except Exception as e: manifest.append({"key":key,"url":url,"status":"HOLD_DOWNLOAD","error":str(e)})
 sizes={}
 if "mm9_sizes" in downloaded:
  for line in text(downloaded["mm9_sizes"]).splitlines():
   c=line.split()
   if len(c)>1:
    try:sizes[c[0]]=int(c[1])
    except:pass
 # Exact schema probe and coordinate model: do not infer convention from mm9 bounds alone.
 chip_h,chip_d=rows(downloaded["day5_chip"]) if "day5_chip" in downloaded else ([],[])
 atac_h,atac_d=rows(downloaded["day5_atac"]) if "day5_atac" in downloaded else ([],[])
 chip_probe={"header":chip_h,"first_rows":chip_d[:5],"row_count":len(chip_d)}
 atac_probe={"header":atac_h,"row_count":len(atac_d)}
 (OUT/"DAY5_CHIP_SCHEMA_PROBE_RUN031.json").write_text(json.dumps(chip_probe,indent=2),encoding="utf-8")
 (OUT/"DAY5_ATAC_SCHEMA_PROBE_RUN031.json").write_text(json.dumps(atac_probe,indent=2),encoding="utf-8")
 # BED convention is explicit for GSE81815; GSE126400 stays HOLD unless source table declares BED or original publication's processing makes it unambiguous.
 atac,atac_audit=parse_intervals(atac_h,atac_d,sizes,"BED_0_BASED_HALF_OPEN") if atac_h else ([],{"status":"HOLD_NO_DATA"})
 chip_mode="UNRESOLVED"
 # Header/format can establish BED only when a standard BED schema is explicit, not just because numeric coordinates fit mm9.
 if chip_h and len(chip_h)>=3 and [norm(x) for x in chip_h[:3]] in (["chrom","chromstart","chromend"],["chr","start","end"]):
  chip_mode="BED_0_BASED_HALF_OPEN"
 chip=[]
 chip_audit={"status":"HOLD_COORDINATE_CONVENTION","reason":"Coordinate semantics not independently established from the deposited file and source documentation"}
 if chip_mode!="UNRESOLVED":
  chip,chip_audit=parse_intervals(chip_h,chip_d,sizes,chip_mode)
  if chip_audit.get("status")!="PARSED" or chip_audit.get("invalid",1)>0: chip_audit["status"]="HOLD_COORDINATE_VALIDATION"
 if chip and atac and chip_audit.get("status")=="PARSED" and atac_audit.get("status")=="PARSED":
  hits=overlap(chip,atac)
  write_tsv(OUT/"DAY5_CPC_CHIP_ATAC_OVERLAP_RUN031.tsv",
   ["chip_chrom","chip_start0","chip_end","atac_start0","atac_end","overlap_start0","overlap_end"],
   hits)
  overlap_status="COMPUTED_INTERVAL_OVERLAP_NOT_CAUSAL"
 else:
  hits=[]; overlap_status="HOLD_COORDINATE_SCHEMA_OR_VALIDATION"
 # Day-7 SRA run-to-sample metadata: report exact archive metadata; group assignment requires sample-level condition evidence.
 sra_rows=[]; sra_url=""
 try:sra_rows,sra_url=ena_run_metadata()
 except Exception as e:sra_rows=[{"error":str(e)}]
 if sra_rows:
  write_tsv(OUT/"DAY7_GSE79700_SRA_MAPPING_RUN031.tsv",
   list(sra_rows[0].keys()),[list(x.values()) for x in sra_rows])
 # Join mapping: GSM/sample/experiment identity resolved if ENA returns sample_accession and sample_alias.
 mapped=sum(1 for r in sra_rows if r.get("run_accession") and r.get("sample_accession"))
 mapping_status="ARCHIVE_RUN_TO_SAMPLE_MAPPED_CONDITION_REVIEW_REQUIRED" if mapped==len(RUNS) else "HOLD_INCOMPLETE_RUN_SAMPLE_MAPPING"
 # RefGene gene-body overlap is non-causal. Only compute if ChIP coords validated.
 gene_hits=[]
 if chip and chip_audit.get("status")=="PARSED" and "mm9_refgene" in downloaded:
  genes={}
  for line in text(downloaded["mm9_refgene"]).splitlines():
   c=line.split("\t")
   if len(c)>=13:
    chrom=c[2]; start=int(c[4]); end=int(c[5]); symbol=c[12]
    if symbol and chrom in sizes and 0<=start<end<=sizes[chrom]:
     genes.setdefault(chrom,[]).append((start,end,symbol))
  for chrom,s,e in chip:
   for gs,ge,sym in genes.get(chrom,[]):
    if s<ge and gs<e: gene_hits.append((chrom,s,e,sym,"GENE_BODY_OVERLAP","NON_CAUSAL_ANNOTATION"))
  write_tsv(OUT/"DAY5_CPC_PEAK_GENE_BODY_RUN031.tsv",
   ["chrom","peak_start0","peak_end","gene_symbol","link_type","causal_status"],gene_hits)
 # Gene-body overlap joined to Day-5 RNA transcript rows by symbol only, never nearest-TSS.
 rna_h,rna_d=rows(downloaded["day5_rna"]) if "day5_rna" in downloaded else ([],[])
 symbol_i=pick(rna_h,"SYMBOL","gene_symbol")
 rna_symbols={r[symbol_i].strip().upper() for r in rna_d if symbol_i is not None and len(r)>symbol_i}
 peak_symbols={r[3].strip().upper() for r in gene_hits if r[3]}
 common=sorted(rna_symbols & peak_symbols)
 write_tsv(OUT/"DAY5_CPC_PEAK_GENE_RNA_JOIN_RUN031.tsv",
  ["gene_symbol","evidence_1","evidence_2","causal_status"],
  [(g,"CHIP_PEAK_OVERLAPS_REFGENE_GENE_BODY","GSE126401_TRANSCRIPT_LEVEL_RNA","NOT_CAUSAL") for g in common])
 audit={
  "run":"RUN031","branch":"n001-bridge-live","genome_build":"mm9",
  "contexts_kept_separate":True,"day5_chip_coordinate_audit":chip_audit,
  "day5_atac_coordinate_audit":atac_audit,"day5_chip_rows":len(chip_d),
  "day5_atac_rows":len(atac_d),"day5_chip_atac_overlap_status":overlap_status,
  "day5_chip_atac_overlap_intervals":len(hits),"day7_gse79700_sra_url":sra_url,
  "day7_gse79700_sra_rows":len(sra_rows),"day7_sra_run_to_sample_mapped":mapped,
  "day7_sra_mapping_status":mapping_status,"day5_gene_body_peak_links":len(gene_hits),
  "day5_gene_body_rna_symbol_links":len(common),
  "peak_to_gene_rule":"mm9 RefSeq gene-body interval overlap plus GSE126401 symbol match; annotation only, not causal",
  "nearest_tss_used_as_causal_evidence":False,
  "wang2016_scope":"DAY7_EB_LOCUS_SPECIFIC_ISL1_JMJD3_H3K27me3_MY0CD_MEF2C_ENHANCERS",
  "wang2016_genomewide_h3k27me3_peak_dataset":"NOT_AVAILABLE",
  "wang2016_matched_atac_dataset":"NOT_AVAILABLE",
  "cross_context_join":False,"source_manifest":manifest
 }
 (OUT/"AUDIT_RUN031.json").write_text(json.dumps(audit,indent=2),encoding="utf-8")
 write_tsv(OUT/"SOURCE_MANIFEST_RUN031.tsv",["key","url","sha256","bytes","status","error"],
  [[x.get(k,"") for k in ["key","url","sha256","bytes","status","error"]] for x in manifest])
 (OUT/"STATUS_RUN031.txt").write_text("\n".join([
  "RUN031=COMPLETED_WITH_HOLDS_OR_VALIDATED_SUBTASKS",
  "CONTEXTS=DAY5_CPC_AND_DAY7_EB_SEPARATE",
  "DAY5_CHIP_COORDINATES="+chip_audit.get("status","HOLD"),
  "DAY5_CHIP_ATAC_OVERLAP="+overlap_status,
  "DAY7_GSE79700_SRA_MAPPING="+mapping_status,
  "PEAK_TO_GENE=GENE_BODY_OVERLAP_ANNOTATION_ONLY; NEAREST_TSS_NOT_CAUSAL",
  "WANG2016=DAY7_EB_LOCUS_SPECIFIC_ISL1_JMJD3_H3K27me3_MYOCD_MEF2C",
  "GENOMEWIDE_H3K27me3_PEAKS=NOT_AVAILABLE",
  "CROSS_CONTEXT_JOIN=NO",
 ])+"\n",encoding="utf-8")
 print(json.dumps(audit,indent=2))

if __name__=="__main__":main()
