#!/usr/bin/env python3
"""RUN031: source-aware Day-5 CPC coordinate sensitivity, SRA mapping and integration.
No nearest-TSS causal inference; Day-5 CPC and Day-7 EB remain separate.
"""
from pathlib import Path
import csv,gzip,hashlib,json,re,urllib.request

OUT=Path("results/isl1_run031"); RAW=Path("work/isl1_run031_raw")
OUT.mkdir(parents=True,exist_ok=True); RAW.mkdir(parents=True,exist_ok=True)
UA="NEBULA-N001-ISL1-RUN031/1.1"
URLS={
 "day5_chip":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126400/suppl/GSE126400_Day5_CPC_Isl1_peaks.txt.gz",
 "day5_atac":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE81nnn/GSE81815/suppl/GSE81815_Day5_CPC_control_ATAC_seq_peaks_annot.bed.gz",
 "day5_rna":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126401/suppl/GSE126401_Day5_CPC_Isl1_quanty_transcripts_diff_expr.txt.gz",
 "mm9_sizes":"https://hgdownload.soe.ucsc.edu/goldenPath/mm9/bigZips/mm9.chrom.sizes",
 "mm9_refgene":"https://hgdownload.soe.ucsc.edu/goldenPath/mm9/database/refGene.txt.gz",
 "day7_geo_soft":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE79nnn/GSE79700/soft/GSE79700_family.soft.gz",
}
RUNS={"SRR3309944","SRR3309945","SRR3309946","SRR3309947"}

def fetch(url,name):
 p=RAW/name; req=urllib.request.Request(url,headers={"User-Agent":UA})
 with urllib.request.urlopen(req,timeout=300) as r:b=r.read()
 p.write_bytes(b); return p,hashlib.sha256(b).hexdigest(),len(b)

def readtxt(p):
 b=p.read_bytes()
 try:b=gzip.decompress(b)
 except (OSError,EOFError):pass
 return b.decode("utf-8",errors="replace")

def parse_geo_table(p,bed=False):
 lines=readtxt(p).splitlines()
 lines=[x for x in lines if x.strip() and not x.startswith(("track","browser"))]
 # Keep an explicit #chr header when present; otherwise BED is headerless.
 header=None
 for i,line in enumerate(lines):
  if line.startswith("#") and re.search(r"(?i)chr",line) and re.search(r"(?i)start",line) and re.search(r"(?i)end",line):
   header=re.split(r"\t+|\s+",line.lstrip("#").strip())
   lines=lines[i+1:]; break
 if header is None and bed:
  header=["chr","start","end","score","refseq","symbol"]
 if header is None:
  return [],[],{"status":"HOLD_NO_HEADER"}
 data=[]
 for line in lines:
  if line.startswith("#"):continue
  c=line.split("\t")
  if len(c)==1:c=re.split(r"\s+",line.strip())
  if len(c)>=3:data.append(c)
 return header,data,{"status":"HEADER_PARSED" if data else "HOLD_EMPTY","rows":len(data)}


def parse_expression_table(p):
 lines=[x for x in readtxt(p).splitlines() if x.strip()]
 if not lines:return [],[]
 header=lines[0].lstrip("#").split("\t")
 data=[]
 for line in lines[1:]:
  c=line.split("\t")
  if len(c)>=len(header):data.append(c)
 return header,data

def nm(s):return re.sub(r"[^a-z0-9]","",s.lower())
def colidx(h,*names):
 d={nm(x):i for i,x in enumerate(h)}
 for n in names:
  if nm(n) in d:return d[nm(n)]
 return None

def parse_intervals(h,data,sizes,mode,bed=False):
 ci=colidx(h,"chr","chrom","chromosome")
 si=colidx(h,"start","chromstart","peakstart")
 ei=colidx(h,"end","chromend","peakend")
 if bed and h==["chr","start","end","score","refseq","symbol"]:ci,si,ei=0,1,2
 if None in (ci,si,ei):return [],{"status":"HOLD_SCHEMA","header":h}
 out=[];bad=0
 for r in data:
  try:
   c=r[ci]; s=int(float(r[si])); e=int(float(r[ei]))
   if mode=="MACS_1_BASED_CLOSED":s-=1
   if c not in sizes or s<0 or e<=s or e>sizes.get(c,-1):bad+=1;continue
   out.append((c,s,e))
  except Exception:bad+=1
 return out,{"mode":mode,"rows":len(data),"valid":len(out),"invalid":bad,
             "status":"PASS" if out and bad==0 else "HOLD_BOUNDS"}

def intersections(a,b):
 idx={}
 for j,(c,s,e) in enumerate(b):idx.setdefault(c,[]).append((s,e,j))
 out=set()
 for i,(c,s,e) in enumerate(a):
  for x,y,j in idx.get(c,[]):
   if s<y and x<e:out.add((i,j))
 return out

def tsv(p,h,rs):
 with p.open("w",newline="",encoding="utf-8") as f:
  w=csv.writer(f,delimiter="\t");w.writerow(h);w.writerows(rs)

def ena_runs():
 url="https://trace.ncbi.nlm.nih.gov/Traces/sra-db-be/runinfo?acc=PRJNA316736"
 req=urllib.request.Request(url,headers={"User-Agent":UA})
 with urllib.request.urlopen(req,timeout=180) as r:body=r.read().decode()
 rec=list(csv.DictReader(body.splitlines()))
 out=[]
 for x in rec:
  run=x.get("Run","")
  if run in RUNS:
   out.append({"run_accession":run,"experiment_accession":x.get("Experiment",""),
    "sample_accession":x.get("BioSample",x.get("Sample","")),"sample_title":x.get("SampleName",""),
    "study_accession":x.get("SRAStudy",""),"library_name":x.get("LibraryName",""),
    "library_strategy":x.get("LibraryStrategy",""),"library_source":x.get("LibrarySource",""),
    "platform":x.get("Platform",""),"model":x.get("Model","")})
 return out,url

def parse_geo_soft(p):
 samples={}; cur=None
 for line in readtxt(p).splitlines():
  if line.startswith("^SAMPLE = "):
   cur=line.split("=",1)[1].strip();samples[cur]={}
  elif cur and line.startswith("!Sample_"):
   k,v=line[1:].split("=",1);samples[cur].setdefault(k.strip(),[]).append(v.strip())
  elif line.startswith("^") and not line.startswith("^SAMPLE"):
   cur=None
 return samples

def main():
 manifest=[];files={}
 for k,u in URLS.items():
  try:
   p,sha,n=fetch(u,k+(".gz" if u.endswith(".gz") else ".txt"));files[k]=p
   manifest.append({"key":k,"url":u,"sha256":sha,"bytes":n,"status":"DOWNLOADED"})
  except Exception as e:manifest.append({"key":k,"url":u,"status":"HOLD_DOWNLOAD","error":str(e)})
 sizes={}
 if "mm9_sizes" in files:
  for l in readtxt(files["mm9_sizes"]).splitlines():
   a=l.split()
   if len(a)>1:
    try:sizes[a[0]]=int(a[1])
    except:pass
 ch,cd,chmeta=parse_geo_table(files["day5_chip"]) if "day5_chip" in files else ([],[],{})
 ah,ad,ameta=parse_geo_table(files["day5_atac"],bed=True) if "day5_atac" in files else ([],[],{})
 (OUT/"DAY5_CHIP_SCHEMA_PROBE_RUN031.json").write_text(json.dumps({"header":ch,"first_rows":cd[:5],"row_count":len(cd),"parse":chmeta},indent=2))
 (OUT/"DAY5_ATAC_SCHEMA_PROBE_RUN031.json").write_text(json.dumps({"header":ah,"first_rows":ad[:3],"row_count":len(ad),"parse":ameta},indent=2))
 atac,aa=parse_intervals(ah,ad,sizes,"BED_0_BASED_HALF_OPEN",bed=True) if ah else ([],{"status":"HOLD_NO_DATA"})
 # The GSE126400 deposited six-column table is annotated, not a raw narrowPeak/BED declaration.
 # Original GEO metadata says MACS14 + annotatePeaks; MACS XLS is 1-based closed,
 # whereas BED is 0-based half-open. Since GEO does not label this export's coordinate convention,
 # calculate both explicit interpretations and retain a sensitivity/HOLD state.
 chip0,c0=parse_intervals(ch,cd,sizes,"BED_0_BASED_HALF_OPEN") if ch else ([],{"status":"HOLD_NO_DATA"})
 chip1,c1=parse_intervals(ch,cd,sizes,"MACS_1_BASED_CLOSED") if ch else ([],{"status":"HOLD_NO_DATA"})
 coordinate_resolved=False
 hits0=intersections(chip0,atac) if c0.get("status")=="PASS" and aa.get("status")=="PASS" else set()
 hits1=intersections(chip1,atac) if c1.get("status")=="PASS" and aa.get("status")=="PASS" else set()
 robust=hits0 & hits1
 if hits0 or hits1:
  tsv(OUT/"DAY5_CPC_CHIP_ATAC_SENSITIVITY_RUN031.tsv",
      ["chip_peak_index_1based","atac_peak_index_1based","coordinate_model","overlap_1bp_or_more"],
      [(i+1,j+1,m,"YES") for m,ss in [("BED_0_BASED_HALF_OPEN",hits0),("MACS_1_BASED_CLOSED",hits1)] for i,j in sorted(ss)])
 overlap_status="SENSITIVITY_COMPUTED_BUT_COORDINATE_MODEL_UNRESOLVED"
 if robust:
  tsv(OUT/"DAY5_CPC_CHIP_ATAC_ROBUST_OVERLAP_RUN031.tsv",
      ["chip_peak_index_1based","atac_peak_index_1based","robust_under_both_coordinate_models"],
      [(i+1,j+1,"YES") for i,j in sorted(robust)])
 else: overlap_status="HOLD_NO_ROBUST_OVERLAP_OR_INPUT_VALIDATION"
 # SRA mapping via ENA run->experiment/sample and GEO SOFT GSM->SRX relation.
 sra=[];ena_url="";ena_error=""
 try:sra,ena_url=ena_runs()
 except Exception as e:ena_error=str(e)
 geo={};geo_error=""
 if "day7_geo_soft" in files:
  try:geo=parse_geo_soft(files["day7_geo_soft"])
  except Exception as e:geo_error=str(e)
 srx_to_gsm={}
 for gsm,attrs in geo.items():
  for rel in attrs.get("Sample_relation",[]):
   m=re.search(r"(SRX\d+)",rel)
   if m:srx_to_gsm[m.group(1)]=gsm
 mapping=[]
 for r in sra:
  gsm=srx_to_gsm.get(r.get("experiment_accession",""),"")
  attrs=geo.get(gsm,{})
  mapping.append({"run":r.get("run_accession",""),"experiment":r.get("experiment_accession",""),
   "sample_accession":r.get("sample_accession",""),"GSM":gsm,
   "GEO_title":";".join(attrs.get("Sample_title",[])),
   "GEO_source":";".join(attrs.get("Sample_source_name_ch1",[])),
   "GEO_characteristics":";".join(attrs.get("Sample_characteristics_ch1",[])),
   "ENA_experiment_title":r.get("experiment_title",""),"ENA_sample_title":r.get("sample_title","")})
 tsv(OUT/"DAY7_GSE79700_SRA_MAPPING_RUN031.tsv",
  ["run","experiment","sample_accession","GSM","GEO_title","GEO_source","GEO_characteristics","ENA_experiment_title","ENA_sample_title"],[list(x.values()) for x in mapping])
 map_complete=len(mapping)==len(RUNS) and all(x["GSM"] for x in mapping)
 mapping_status="RUN_TO_GSM_AND_TREATMENT_MAPPED; STAGE_AS_PUBLISHED" if map_complete and all(x["GEO_characteristics"] for x in mapping) else "HOLD_INCOMPLETE_RUN_TO_GSM_MAPPING"
 # Gene-body peak links under both coordinate models; not regulatory causality.
 genes={}
 if "mm9_refgene" in files:
  for line in readtxt(files["mm9_refgene"]).splitlines():
   z=line.split("\t")
   if len(z)>=13:
    try:
     chrom,st,en,sym=z[2],int(z[4]),int(z[5]),z[12]
     if chrom in sizes and 0<=st<en<=sizes[chrom] and sym:genes.setdefault(chrom,[]).append((st,en,sym))
    except:pass
 def gene_links(peaks,model):
  out=set()
  for i,(c,s,e) in enumerate(peaks):
   for gs,ge,sym in genes.get(c,[]):
    if s<ge and gs<e:out.add((i,sym,model))
  return out
 gl0=gene_links(chip0,"BED_0_BASED_HALF_OPEN") if c0.get("status")=="PASS" else set()
 gl1=gene_links(chip1,"MACS_1_BASED_CLOSED") if c1.get("status")=="PASS" else set()
 robust_genes={(i,g) for i,g,m in gl0}&{(i,g) for i,g,m in gl1}
 tsv(OUT/"DAY5_CPC_PEAK_GENE_BODY_SENSITIVITY_RUN031.tsv",
  ["chip_peak_index_1based","gene_symbol","coordinate_model","link_type","causal_status"],
  [(i+1,g,m,"GENE_BODY_OVERLAP","NON_CAUSAL_ANNOTATION") for i,g,m in sorted(gl0|gl1)])
 tsv(OUT/"DAY5_CPC_PEAK_GENE_BODY_ROBUST_RUN031.tsv",
  ["chip_peak_index_1based","gene_symbol","link_type","causal_status"],
  [(i+1,g,"GENE_BODY_OVERLAP_UNDER_BOTH_MODELS","NON_CAUSAL_ANNOTATION") for i,g in sorted(robust_genes)])
 rh,rd=parse_expression_table(files["day5_rna"]) if "day5_rna" in files else ([],[])
 si=colidx(rh,"SYMBOL","gene_symbol")
 rnas={r[si].strip().upper() for r in rd if si is not None and len(r)>si}
 linked=sorted({g.upper() for i,g in robust_genes}&rnas)
 tsv(OUT/"DAY5_CPC_PEAK_GENE_RNA_JOIN_RUN031.tsv",
  ["gene_symbol","peak_gene_evidence","RNA_evidence","causal_status"],
  [(g,"REFGENE_GENE_BODY_OVERLAP_ROBUST_TO_COORDINATE_SHIFT","GSE126401_TRANSCRIPT_LEVEL_SYMBOL","NOT_CAUSAL") for g in linked])
 audit={"run":"RUN031","branch":"n001-bridge-live","genome_build":"mm9","contexts_kept_separate":True,
  "day5_chip_source_rows":len(cd),"day5_atac_source_rows":len(ad),
  "day5_chip_coordinate_model":"UNRESOLVED_BETWEEN_BED_0_BASED_HALF_OPEN_AND_MACS_1_BASED_CLOSED",
  "day5_chip_mm9_bed_hypothesis":c0,"day5_chip_mm9_macs_hypothesis":c1,
  "day5_atac_mm9_bed_validation":aa,"day5_atac_schema":ameta,
  "day5_chip_atac_overlap_status":overlap_status,"overlap_pairs_bed_model":len(hits0),
  "overlap_pairs_macs_model":len(hits1),"overlap_pairs_robust_under_both_models":len(robust),
  "unique_day5_chip_peaks_overlapping_atac":len({i for i,j in robust}),
  "unique_day5_atac_peaks_overlapping_chip":len({j for i,j in robust}),
  "day7_sra_runs_returned":len(sra),"day7_sra_gsm_mappings":len([x for x in mapping if x["GSM"]]),
  "day7_sra_mapping_status":mapping_status,"ena_error":ena_error,"geo_soft_error":geo_error,"day7_run_ids_returned":[x.get("run_accession","") for x in sra],
  "day5_peak_gene_body_links_bed_model":len(gl0),"day5_peak_gene_body_links_macs_model":len(gl1),
  "day5_peak_gene_body_links_robust":len(robust_genes),"day5_peak_gene_body_unique_symbols_robust":len({g for i,g in robust_genes}),
  "day5_peak_gene_rna_symbols_robust":len(linked),
  "peak_to_gene_rule":"mm9 RefSeq gene-body overlap, coordinate-model sensitivity; RNA symbol intersection; descriptive only",
  "nearest_tss_used_as_causal_evidence":False,
  "wang2016_scope":"DAY7_EB_LOCUS_SPECIFIC_ISL1_JMJD3_H3K27me3_MYOCD_MEF2C_ENHANCERS",
  "wang2016_genomewide_h3k27me3_peak_dataset":"NOT_AVAILABLE",
  "wang2016_matched_atac_dataset":"NOT_AVAILABLE","cross_context_join":False,"sources":manifest}
 (OUT/"AUDIT_RUN031.json").write_text(json.dumps(audit,indent=2),encoding="utf-8")
 tsv(OUT/"SOURCE_MANIFEST_RUN031.tsv",["key","url","sha256","bytes","status","error"],
  [[x.get(k,"") for k in ["key","url","sha256","bytes","status","error"]] for x in manifest])
 (OUT/"STATUS_RUN031.txt").write_text("\n".join([
  "RUN031=COMPLETED_WITH_EXPLICIT_COORDINATE_SENSITIVITY",
  "CONTEXTS=DAY5_CPC_AND_DAY7_EB_SEPARATE",
  "DAY5_CHIP_COORDINATES=MM9_BOUNDS_CHECKED_UNDER_TWO_MODELS; SOURCE_CONVENTION_UNRESOLVED",
  "DAY5_CHIP_ATAC_OVERLAP="+overlap_status,
  "DAY7_GSE79700_SRA_MAPPING="+mapping_status,
  "PEAK_TO_GENE=REFGENE_GENE_BODY_OVERLAP_AND_RNA_SYMBOL; DESCRIPTIVE_NOT_CAUSAL",
  "NEAREST_TSS_CAUSAL_EVIDENCE=PROHIBITED",
  "WANG2016=DAY7_EB_LOCUS_SPECIFIC_ISL1_JMJD3_H3K27me3_MYOCD_MEF2C",
  "GENOMEWIDE_H3K27me3_PEAKS=NOT_AVAILABLE","CROSS_CONTEXT_JOIN=NO"])+"\n",encoding="utf-8")
 print(json.dumps(audit,indent=2))

if __name__=="__main__":main()
