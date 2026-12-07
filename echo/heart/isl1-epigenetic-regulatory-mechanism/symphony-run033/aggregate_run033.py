#!/usr/bin/env python3
"""Aggregate RUN033 replicate peak intervals without threshold tuning."""
import pathlib, subprocess, json, datetime, os, urllib.request, gzip, hashlib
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

# Coordinate comparison against deposited GEO series-level peak tables.
# These are useful coordinate proxies, NOT the unpublished Fig. 6c replicate-consensus BEDs.
def fetch_bed(url, dest):
    req=urllib.request.Request(url,headers={"User-Agent":"NEBULA-N001-ISL1-RUN033/1.0"})
    with urllib.request.urlopen(req,timeout=180) as r: data=r.read()
    pathlib.Path(str(dest)+".gz").write_bytes(data)
    raw=gzip.decompress(data) if data[:2]==b"\\x1f\\x8b" else data
    pathlib.Path(dest).write_bytes(raw)
    rows=[]
    for line in raw.decode("utf-8","replace").splitlines():
        if not line.strip() or line.startswith(("#","track","browser")): continue
        c=line.split("\\t")
        if len(c)>=3:
            try: rows.append((c[0],int(c[1]),int(c[2])))
            except ValueError: continue
    pathlib.Path(dest).write_text("".join("%s\\t%d\\t%d\\n"%x for x in rows))
    return {"url":url,"download_sha256":hashlib.sha256(data).hexdigest(),"interval_count":len(rows),"bed":str(dest)}
geo_chip=O/"GSE126400_Day5_CPC_Isl1_peaks.bed"
geo_atac=O/"GSE81815_Day5_CPC_ATAC_peaks.bed"
geo_chip_meta=fetch_bed("https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126400/suppl/GSE126400_Day5_CPC_Isl1_peaks.txt.gz",geo_chip)
geo_atac_meta=fetch_bed("https://ftp.ncbi.nlm.nih.gov/geo/series/GSE81nnn/GSE81815/suppl/GSE81815_Day5_CPC_control_ATAC_seq_peaks_annot.bed.gz",geo_atac)
for name, ours, refbed in [("chip_vs_geo_series_peaks",hc["chip"],geo_chip),("atac_vs_geo_series_peaks",hc["atac"],geo_atac)]:
    dest=O/(name+".bed")
    intersect(ours,refbed,dest)
    report.setdefault("geo_coordinate_proxy_comparisons",{})[name]={"our_intervals":count(ours),"geo_series_intervals":count(refbed),"our_intervals_overlapping_geo":count(dest),"overlap_fraction_of_our_intervals":(count(dest)/count(ours)) if count(ours) else None,"overlap_bed":str(dest)}
report["geo_coordinate_proxy_sources"]={"chip":geo_chip_meta,"atac":geo_atac_meta}
report["figure6c_exact_coordinate_reference"]="NOT_IDENTIFIED_AS_A_SEPARATE_PUBLIC_BED; GEO series-level peak tables are coordinate proxies, not confirmed Fig. 6c replicate-consensus coordinates."
(O/"AUDIT_RUN033.json").write_text(json.dumps(report,indent=2)+"\\n")
(O/"STATUS_RUN033.txt").write_text("RUN033 raw-read pipeline completed. GEO coordinate comparisons are series-level proxies; exact Fig. 6c consensus BED not identified. See AUDIT_RUN033.json and BED outputs.\\n")

print(json.dumps(report,indent=2))
