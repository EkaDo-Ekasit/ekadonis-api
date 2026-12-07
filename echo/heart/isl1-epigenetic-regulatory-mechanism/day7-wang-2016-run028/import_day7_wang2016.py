#!/usr/bin/env python3
"""RUN028: Day-7 mESC cardiac EB ISL1/JMJD3 published peak integration."""
from pathlib import Path
import csv,gzip,hashlib,json,re,urllib.request
OUT=Path("results/isl1_run028"); OUT.mkdir(parents=True,exist_ok=True)
RAW=Path("work/isl1_run028_raw"); RAW.mkdir(parents=True,exist_ok=True)
UA="NEBULA-ISL1-RUN028/1.0"
SOURCES=[
 ("ISL1","GSM2101276","https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM2101nnn/GSM2101276/suppl/GSM2101276_isl-7d_peaks.tss.bed.gz"),
 ("JMJD3","GSM2101277","https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM2101nnn/GSM2101277/suppl/GSM2101277_jmjd3-7d_peaks.tss.bed.gz"),
]
TARGETS={"MYOCD":"PUBLISHED_CHIP_QPCR_AND_RNA_TARGET","MEF2C":"PUBLISHED_CHIP_QPCR_AND_RNA_TARGET","BMP2":"PUBLISHED_TARGET","FGF10":"PUBLISHED_TARGET","GATA6":"PUBLISHED_TARGET","SMARCD3":"PUBLISHED_TARGET","TBX3":"PUBLISHED_TARGET","TBX20":"PUBLISHED_TARGET"}
RUNS=["SRR3309944","SRR3309945","SRR3309946","SRR3309947"]
def get(url,name):
 req=urllib.request.Request(url,headers={"User-Agent":UA})
 with urllib.request.urlopen(req,timeout=240) as r: b=r.read()
 p=RAW/name;p.write_bytes(b);return p,hashlib.sha256(b).hexdigest(),len(b)
def readtxt(p):
 b=p.read_bytes()
 return gzip.decompress(b).decode("utf-8",errors="replace") if p.suffix==".gz" else b.decode("utf-8",errors="replace")
def parse_bed(s,assay,sample):
 out=[]
 for line in s.splitlines():
  if not line.strip() or line.startswith("#"): continue
  a=line.rstrip().split("\t")
  if len(a)<3: a=re.split(r"\s+",line.strip())
  if len(a)<3: continue
  try:
   st,en=int(a[1]),int(a[2])
   if st<0 or en<=st: continue
   bed_field5_raw=a[4] if len(a)>4 else ""
   out.append({"assay":assay,"sample":sample,"chrom":a[0],"start":st,"end":en,"bed_field5_raw":bed_field5_raw,"summit_method":"NOT_PROVIDED_IN_BED"})
  except: continue
 return out
def write_tsv(path,records,fields):
 with path.open("w",newline="") as f:
  w=csv.DictWriter(f,fieldnames=fields,delimiter="\t",extrasaction="ignore");w.writeheader();w.writerows(records)
def main():
 audit=[];peaks=[]
 for assay,sample,url in SOURCES:
  p,sha,n=get(url,url.rsplit("/",1)[-1]);rs=parse_bed(readtxt(p),assay,sample)
  audit.append({"dataset":"GSE79699","sample":sample,"assay":assay,"url":url,"sha256":sha,"bytes":n,"rows":len(rs),"format":"BED","build":"mm9","coordinate_convention":"BED_0_BASED_HALF_OPEN","status":"IMPORTED" if rs else "HOLD_EMPTY"})
  peaks.extend(rs)
 cp,csha,cn=get("https://hgdownload.soe.ucsc.edu/goldenPath/mm9/bigZips/mm9.chrom.sizes","mm9.chrom.sizes")
 chroms={a:int(b) for a,b in (x.split("\t")[:2] for x in cp.read_text().splitlines() if "\t" in x)}
 for p in peaks:
  lim=chroms.get(p["chrom"]);p["coordinate_valid"]=bool(lim and p["start"]>=0 and p["end"]>p["start"] and p["end"]<=lim)
  p["coordinate_convention"]="BED_0_BASED_HALF_OPEN";p["genome_build"]="mm9";p["context"]="Day7_mESC_derived_cardiac_EB"
 by={}
 for p in peaks:
  if p["coordinate_valid"]: by.setdefault(p["chrom"],{"ISL1":[],"JMJD3":[]})[p["assay"]].append(p)
 overlaps=[]
 for chrom,groups in by.items():
  for i in groups["ISL1"]:
   for j in groups["JMJD3"]:
    if i["start"]<j["end"] and j["start"]<i["end"]:
     overlaps.append({"chrom":chrom,"start":max(i["start"],j["start"]),"end":min(i["end"],j["end"]),"isl1_start":i["start"],"isl1_end":i["end"],"jmjd3_start":j["start"],"jmjd3_end":j["end"],"overlap_bp":min(i["end"],j["end"])-max(i["start"],j["start"]),"evidence":"PUBLISHED_ISL1_AND_JMJD3_PEAK_INTERVAL_OVERLAP"})
 gp,gsha,gn=get("https://hgdownload.soe.ucsc.edu/goldenPath/mm9/database/refGene.txt.gz","mm9.refGene.txt.gz")
 genes={}
 with gzip.open(gp,"rt") as f:
  for line in f:
   a=line.rstrip("\n").split("\t")
   if len(a)<13:continue
   try:tss=int(a[4] if a[3]=="+" else a[5])
   except:continue
   sym=a[12].upper()
   if sym:genes.setdefault(a[2],[]).append((tss,sym))
 for chrom in genes:genes[chrom].sort()
 for p in peaks:
  mid=(p["start"]+p["end"])//2;cand=genes.get(p["chrom"],[])
  if cand:
   tss,sym=min(cand,key=lambda z:abs(z[0]-mid));p["nearest_gene"]=sym;p["nearest_tss"]=tss;p["distance_to_tss"]=mid-tss
  else:p["nearest_gene"]="";p["nearest_tss"]="";p["distance_to_tss"]=""
 rr=[{"bioproject":"PRJNA316736","geo_series":"GSE79700","sra_run":x,"assay":"RNA-seq","context":"Day7_mESC_derived_cardiac_EB","sample_group":"PENDING_GEO_SAMPLE_METADATA","quantification":"NOT_RECOMPUTED","use":"HOLD_UNTIL_SAMPLE_CONTRAST_VERIFIED"} for x in RUNS]
 bygene={}
 for p in peaks:
  g=p.get("nearest_gene","")
  if g:bygene.setdefault(g,{"ISL1":0,"JMJD3":0})[p["assay"]]+=1
 gene_rows=[{"gene":g,"ISL1_nearest_peak_count":v["ISL1"],"JMJD3_nearest_peak_count":v["JMJD3"],"published_target_status":TARGETS.get(g,"NOT_IN_CURATED_TARGET_LIST"),"RNAseq_status":"PENDING_RAW_READ_REPROCESSING","ATAC_status":"NOT_AVAILABLE_IN_GSE79699_STUDY","causal_status":"NOT_ESTABLISHED"} for g,v in sorted(bygene.items())]
 write_tsv(OUT/"DAY7_ISL1_JMJD3_PEAKS_RUN028.tsv",peaks,["assay","sample","chrom","start","end","bed_field5_raw","summit_method","coordinate_valid","coordinate_convention","genome_build","context","nearest_gene","nearest_tss","distance_to_tss"])
 write_tsv(OUT/"DAY7_ISL1_JMJD3_OVERLAPS_RUN028.tsv",overlaps,["chrom","start","end","isl1_start","isl1_end","jmjd3_start","jmjd3_end","overlap_bp","evidence"])
 write_tsv(OUT/"DAY7_GENE_EVIDENCE_MATRIX_RUN028.tsv",gene_rows,["gene","ISL1_nearest_peak_count","JMJD3_nearest_peak_count","published_target_status","RNAseq_status","ATAC_status","causal_status"])
 write_tsv(OUT/"GSE79700_RNA_SRA_RUN_REGISTER_RUN028.tsv",rr,["bioproject","geo_series","sra_run","assay","context","sample_group","quantification","use"])
 literature=[
  {"gene":"MYOCD","published_evidence":"ISL1 enhancer occupancy; Day3-Day7 H3K27me3 decrease with active enhancer marks; ISL1 depletion increases H3K27me3; JMJD3 depletion increases H3K27me3 at tested enhancers","assay_scope":"LOCUS_SPECIFIC_CHIP_QPCR_AND_PERTURBATION","nearest_tss_link":"NOT_ESTABLISHED","rnaseq_link":"PUBLISHED_TARGET; GSE79700 RAW RNA-SEQ NOT QUANTIFIED","status":"LITERATURE_SUPPORTED_TARGET"},
  {"gene":"MEF2C","published_evidence":"ISL1 enhancer occupancy; Day3-Day7 H3K27me3 decrease with active enhancer marks; ISL1 depletion increases H3K27me3; JMJD3 depletion increases H3K27me3 at tested enhancers","assay_scope":"LOCUS_SPECIFIC_CHIP_QPCR_AND_PERTURBATION","nearest_tss_link":"NOT_ESTABLISHED","rnaseq_link":"PUBLISHED_TARGET; GSE79700 RAW RNA-SEQ NOT QUANTIFIED","status":"LITERATURE_SUPPORTED_TARGET"},
 ]
 for g in ["BMP2","FGF10","GATA6","SMARCD3","TBX3","TBX20"]:
  literature.append({"gene":g,"published_evidence":"Reported ISL1 downstream target; included in enhancer H3K27me3 ChIP-qPCR panel in Wang et al. 2016","assay_scope":"LOCUS_SPECIFIC_CHIP_QPCR_AND_PERTURBATION","nearest_tss_link":"NOT_ESTABLISHED","rnaseq_link":"PUBLISHED_TARGET; GSE79700 RAW RNA-SEQ NOT QUANTIFIED","status":"LITERATURE_SUPPORTED_TARGET"})
 write_tsv(OUT/"PUBLISHED_TARGET_EVIDENCE_RUN028.tsv",literature,["gene","published_evidence","assay_scope","nearest_tss_link","rnaseq_link","status"])
 (OUT/"AUDIT_RUN028.json").write_text(json.dumps({"run":"RUN028","status":"COMPLETED_WITH_HOLDS","context":"Day7_mESC_derived_cardiac_EB","genome_build":"mm9","sources":audit,"chrom_sizes_sha256":csha,"refgene_sha256":gsha,"ISL1_JMJD3_overlapping_intervals":len(overlaps),"valid_peak_rows":sum(x["coordinate_valid"] for x in peaks),"total_peak_rows":len(peaks),"RNA_runs":RUNS,"RNA_sample_contrast_mapping":"HOLD","ATAC_in_this_study":"NOT_AVAILABLE","H3K27me3_genomewide_ChIPseq":"NOT_AVAILABLE; published locus-specific ChIP-qPCR evidence only","raw_RNA_recomputed":False,"bed_field5":"PRESERVED_RAW_UNINTERPRETED","summit":"NOT_PROVIDED_IN_BED","curated_literature_target_rows":len(literature),"causal_peak_to_gene_claims":False},indent=2))
 (OUT/"STATUS_RUN028.txt").write_text("RUN028=COMPLETED_WITH_HOLDS\nCONTEXT=Day7_mESC_derived_cardiac_EB\nBUILD=mm9\nCHIP=GSE79699_GSM2101276_ISL1;GSM2101277_JMJD3\nRNA=GSE79700_PRJNA316736;SRR3309944-47_REGISTERED_NOT_QUANTIFIED\nATAC=NOT_AVAILABLE_IN_THIS_STUDY\nH3K27me3=LOCUS_SPECIFIC_CHIP_QPCR_IN_PUBLICATION;NO_GENOMEWIDE_PEAK_TRACK\nDAY5_CPC_JOIN=PROHIBITED\nCAUSALITY=NOT_ESTABLISHED\n")
 print(json.dumps({"audit":audit,"peaks":len(peaks),"valid":sum(x["coordinate_valid"] for x in peaks),"isl1_jmjd3_overlaps":len(overlaps),"genes":len(gene_rows),"rna_runs":len(rr)},indent=2))
if __name__=="__main__":main()
