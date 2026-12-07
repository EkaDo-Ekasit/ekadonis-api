#!/usr/bin/env python3
"""Aggregate RUN033 replicate peak intervals without threshold tuning."""
import pathlib, subprocess, json, datetime, os
R=pathlib.Path("results"); O=R/"RUN033_AGGREGATE"; O.mkdir(parents=True,exist_ok=True)
def run(cmd,out=None):
 with (open(out,"w") if out else open(os.devnull,"w")) as f:
  subprocess.run(cmd,stdout=f,check=True)
def count(p): return sum(1 for x in open(p) if x.strip() and not x.startswith(("#","track","browser")))
def intersect(a,b,out):
 run(["bedtools","intersect","-a",str(a),"-b",str(b),"-wa"],out)
 # Preserve first-file peak identity while de-duplicating identical BED records.
 lines=sorted(set(x.rstrip("\n") for x in open(out) if x.strip()),key=lambda x:(x.split("\t")[0],int(x.split("\t")[1]),int(x.split("\t")[2])))
 pathlib.Path(out).write_text("".join(x+"\n" for x in lines))
def sortbed(p):
 lines=sorted(set(x.rstrip("\n") for x in open(p) if x.strip()),key=lambda x:(x.split("\t")[0],int(x.split("\t")[1]),int(x.split("\t")[2])))
 pathlib.Path(p).write_text("".join(x+"\n" for x in lines))
files={
 "chip1":R/"chip_rep1/chip_rep1.blacklist_filtered.bed",
 "chip2":R/"chip_rep2/chip_rep2.blacklist_filtered.bed",
 "atac1":R/"atac_rep1/atac_rep1.blacklist_filtered.bed",
 "atac2":R/"atac_rep2/atac_rep2.blacklist_filtered.bed"}
for k,p in files.items():
 if not p.exists(): raise RuntimeError("Missing replicate peak BED "+str(p))
 hc={"chip":O/"ISL1_ChIP_high_confidence.bed","atac":O/"ATAC_high_confidence.bed"}
intersect(files["chip1"],files["chip2"],hc["chip"])
intersect(files["atac1"],files["atac2"],hc["atac"])
shared=O/"ISL1_ChIP_x_ATAC_shared_ChIP_intervals.bed"
intersect(hc["chip"],hc["atac"],shared)
# Also retain pairwise coordinate intersections in both directions for asymmetry audit.
intersect(hc["atac"],hc["chip"],O/"ATAC_x_ChIP_shared_ATAC_intervals.bed")
published={"atac":26232,"chip":14082,"shared_chip_intervals":5860}
observed={"atac":count(hc["atac"]),"chip":count(hc["chip"]),"shared_chip_intervals":count(shared)}
report={"run_label":"RUN033","status":"RAW_REPROCESSING_COMPLETED","created_utc":datetime.datetime.now(datetime.timezone.utc).isoformat(),
 "published_fig6c":published,"observed":observed,
 "percent_shared_of_chip":(100.0*observed["shared_chip_intervals"]/observed["chip"]) if observed["chip"] else None,
 "difference_observed_minus_published":{k:observed[k]-published[k] for k in published},
 "replicate_peak_counts":{k:count(v) for k,v in files.items()},
 "high_confidence_definition":"Bedtools intersect -wa, >=1 bp, replicate1 as A and replicate2 as B; unique A BED records",
 "cross_assay_definition":"Bedtools intersect -wa, >=1 bp, high-confidence ChIP as A and high-confidence ATAC as B",
 "threshold_tuning":"NONE","interpretation":"Peak overlap is spatial co-occurrence, not causal proof.",
 "coordinate_files":{"chip_high_confidence":str(hc["chip"]),"atac_high_confidence":str(hc["atac"]),"shared_chIP_intervals":str(shared)}}
(O/"AUDIT_RUN033.json").write_text(json.dumps(report,indent=2)+"\n")
(O/"STATUS_RUN033.txt").write_text("RUN033 raw-read pipeline completed. See AUDIT_RUN033.json and BED coordinate outputs.\n")
print(json.dumps(report,indent=2))
