#!/usr/bin/env python3
"""RUN032: reconcile RUN031's apparent 42% match against Gao et al. (2019).
This is an evidence audit, not a substitute for replicate-level raw-read reprocessing.
"""
from pathlib import Path
import csv, gzip, hashlib, json, urllib.request
OUT=Path("results/isl1_run032"); RAW=Path("work/isl1_run032")
OUT.mkdir(parents=True,exist_ok=True); RAW.mkdir(parents=True,exist_ok=True)
UA="NEBULA-N001-ISL1-RUN032/1.0"
SOURCES={
 "chip":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126400/suppl/GSE126400_Day5_CPC_Isl1_peaks.txt.gz",
 "atac":"https://ftp.ncbi.nlm.nih.gov/geo/series/GSE81nnn/GSE81815/suppl/GSE81815_Day5_CPC_control_ATAC_seq_peaks_annot.bed.gz",
}
REPLICATES={"ISL1_ChIP_rep1":"GSM3597784","ISL1_ChIP_rep2":"GSM3597785",
 "ATAC_rep1":"GSM2176273","ATAC_rep2":"GSM2176274"}
PUBLISHED={"source":"Gao et al. 2019, Cell Research 29:486-501, Fig. 6c",
 "high_confidence_replicates_per_assay":2,
 "all_peaks":{"atac":26232,"isl1_chip":14082,"overlap":5860},
 "tss_plus_minus_10kb":{"atac":15372,"isl1_chip":6886,"overlap":5219},
 "definition":"high-confidence peaks found in two Isl1 ChIP-seq and two ATAC-seq replicates; Fig. 6c"}
def fetch(url,name):
 req=urllib.request.Request(url,headers={"User-Agent":UA})
 with urllib.request.urlopen(req,timeout=300) as r:b=r.read()
 p=RAW/name;p.write_bytes(b)
 return p,hashlib.sha256(b).hexdigest(),len(b)
def read_lines(p):
 b=p.read_bytes()
 try:b=gzip.decompress(b)
 except (OSError,EOFError):pass
 return b.decode("utf-8",errors="replace").splitlines()
def read_chip(p):
 out=[]
 for line in read_lines(p):
  if not line.strip() or line.startswith("#"):continue
  c=line.split("\t")
  if len(c)>=3:
   try:out.append((c[0],int(c[1]),int(c[2])))
   except ValueError:pass
 return out
def read_bed(p):
 out=[]
 for line in read_lines(p):
  if not line.strip() or line.startswith(("#","track","browser")):continue
  c=line.split("\t")
  if len(c)>=3:
   try:out.append((c[0],int(c[1]),int(c[2])))
   except ValueError:pass
 return out
def overlap_unique(a,b):
 bychr={}
 for j,(c,s,e) in enumerate(b):bychr.setdefault(c,[]).append((s,e,j))
 hits=set()
 for i,(c,s,e) in enumerate(a):
  for x,y,j in bychr.get(c,[]):
   if s<y and x<e:hits.add((i,j))
 return hits
def runinfo_for_gsm(gsm):
 fields="run_accession,experiment_accession,sample_accession,fastq_ftp,fastq_bytes,read_count,base_count"
 urls=[
  "https://www.ebi.ac.uk/ena/portal/api/filereport?accession="+gsm+"&result=read_run&fields="+fields+"&format=tsv",
  "https://trace.ncbi.nlm.nih.gov/Traces/sra-db-be/runinfo?acc="+gsm]
 errors=[]
 for url in urls:
  try:
   req=urllib.request.Request(url,headers={"User-Agent":UA})
   with urllib.request.urlopen(req,timeout=90) as r:body=r.read().decode("utf-8","replace")
   rows=list(csv.DictReader(body.splitlines(),delimiter="\t" if "ena" in url else ","))
   if rows and any(x.get("run_accession") or x.get("Run") for x in rows):
    norm=[]
    for x in rows:
     norm.append({"gsm":gsm,"run":x.get("run_accession") or x.get("Run",""),
      "experiment":x.get("experiment_accession") or x.get("Experiment",""),
      "sample":x.get("sample_accession") or x.get("BioSample") or x.get("Sample",""),
      "fastq_ftp":x.get("fastq_ftp") or x.get("fastqFTP",""),
      "fastq_bytes":x.get("fastq_bytes",""),"sra_size_mb":x.get("size_MB",""),
      "read_count":x.get("read_count") or x.get("spots",""),
      "base_count":x.get("base_count") or x.get("bases",""),"metadata_url":url})
    for item in norm:
     run=item.get("run","")
     if not run: continue
     ena_url="https://www.ebi.ac.uk/ena/portal/api/filereport?accession="+run+"&result=read_run&fields=run_accession,fastq_ftp,fastq_bytes,read_count,base_count&format=tsv"
     try:
      req2=urllib.request.Request(ena_url,headers={"User-Agent":UA})
      with urllib.request.urlopen(req2,timeout=60) as rr: eb=rr.read().decode("utf-8","replace")
      erows=list(csv.DictReader(eb.splitlines(),delimiter="\t"))
      if erows:
       item["fastq_ftp"]=erows[0].get("fastq_ftp","")
       item["fastq_bytes"]=erows[0].get("fastq_bytes","")
       item["ena_metadata_url"]=ena_url
     except Exception as e:
      item["ena_metadata_error"]=str(e)
    return norm,"MAPPED"
   errors.append(url+": no rows")
  except Exception as e:errors.append(url+": "+str(e))
 return [],"HOLD_METADATA_LOOKUP: "+" | ".join(errors)
def main():
 manifest=[];paths={}
 for k,u in SOURCES.items():
  p,sha,n=fetch(u,k+".gz");paths[k]=p
  manifest.append({"key":k,"url":u,"sha256":sha,"bytes":n})
 chip=read_chip(paths["chip"]);atac=read_bed(paths["atac"])
 hits_bed=overlap_unique(chip,atac)
 chip_macs=[(c,s-1,e) for c,s,e in chip]
 hits_macs=overlap_unique(chip_macs,atac)
 chip_bed_idx={i for i,j in hits_bed};chip_macs_idx={i for i,j in hits_macs}
 pct_published=100*PUBLISHED["all_peaks"]["overlap"]/PUBLISHED["all_peaks"]["isl1_chip"]
 pct_current=100*len(chip_bed_idx)/len(chip) if chip else 0
 pct_current_macs=100*len(chip_macs_idx)/len(chip_macs) if chip_macs else 0
 run_rows=[];run_status={}
 for role,gsm in REPLICATES.items():
  rows,status=runinfo_for_gsm(gsm);run_rows.extend([{**x,"role":role} for x in rows]);run_status[role]=status
 with (OUT/"REPLICATE_RUN_MANIFEST_RUN032.tsv").open("w",newline="") as f:
  fields=["role","gsm","run","experiment","sample","fastq_ftp","fastq_bytes","sra_size_mb","read_count","base_count","metadata_url","ena_metadata_url","ena_metadata_error"]
  w=csv.DictWriter(f,fieldnames=fields,delimiter="\t");w.writeheader()
  for r in run_rows:w.writerow(r)
 audit={"run":"RUN032","branch":"n001-bridge-live","genome_build":"mm9","paper_reference":PUBLISHED,
  "paper_figure6c_recalculated_percent":round(pct_published,4),"paper_figure6c_rounds_to_percent":round(pct_published),
  "current_deposited_series_file":{"chip_peaks":len(chip),"atac_peaks":len(atac),
   "unique_chip_peaks_overlapping_atac_bed_hypothesis":len(chip_bed_idx),
   "unique_chip_peaks_overlapping_atac_macs_shift_hypothesis":len(chip_macs_idx),
   "percent_bed_hypothesis":round(pct_current,4),"percent_macs_shift_hypothesis":round(pct_current_macs,4),
   "overlap_pairs_bed_hypothesis":len(hits_bed),"overlap_pairs_macs_shift_hypothesis":len(hits_macs)},
  "delta_vs_published_counts":{"chip_peak_count":len(chip)-PUBLISHED["all_peaks"]["isl1_chip"],
   "atac_peak_count":len(atac)-PUBLISHED["all_peaks"]["atac"],
   "overlap_peak_count":len(chip_bed_idx)-PUBLISHED["all_peaks"]["overlap"],
   "percentage_points":round(pct_current-pct_published,4)},
  "replicate_sample_accessions":REPLICATES,"replicate_run_lookup_status":run_status,
  "replicate_runs_returned":len(run_rows),"reproduction_status":"NOT_REPRODUCED_FROM_REPLICATE_LEVEL_INPUTS",
  "reason":"RUN031 used series-level deposited peak tables (14,165 ChIP; 26,429 ATAC), while Gao Fig. 6c reports high-confidence peak sets from two replicates per assay (14,082 ChIP; 26,232 ATAC). Similar rounded percentages are not proof of identical peak sets.",
  "required_next_step":"Retrieve raw reads for each GSM, align to mm9, call peaks per replicate with publication parameters, remove ENCODE blacklist, intersect replicate peaks with bedtools -wa (>=1 bp), then intersect the resulting high-confidence ChIP and ATAC sets. Compare exact counts and interval identities to Fig. 6c.",
  "causal_claim":"NONE; interval overlap is association/co-occurrence, not proof of ISL1-caused chromatin opening.","sources":manifest}
 (OUT/"AUDIT_RUN032.json").write_text(json.dumps(audit,indent=2),encoding="utf-8")
 (OUT/"STATUS_RUN032.txt").write_text(
  "RUN032=EVIDENCE_RECONCILIATION_COMPLETE_WITH_REPRODUCTION_HOLD\n"
  "PUBLISHED_FIG6C=5860_OF_14082_ISL1_PEAKS_OVERLAP_26232_ATAC_PEAKS; 41.6134_PERCENT; ROUNDS_TO_42_PERCENT\n"
  f"CURRENT_SERIES_FILE={len(chip)}_CHIP; {len(atac)}_ATAC; {len(chip_bed_idx)}_UNIQUE_CHIP_PEAKS_OVERLAP; {pct_current:.4f}_PERCENT\n"
  "PRIOR_41_7_PERCENT_COMPARISON=NOT_A_VALID_REPRODUCTION_CLAIM\n"
  "REPLICATE_LEVEL_REPROCESSING=HOLD_PENDING_RAW_READ_RETRIEVAL_AND_REANALYSIS\n"
  "CAUSALITY=NOT_ESTABLISHED\n",encoding="utf-8")
 print(json.dumps(audit,indent=2))
if __name__=="__main__":main()
