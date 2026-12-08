#!/usr/bin/env python3
"""Download public GEO supplements and audit provenance/coordinates.

No cross-stage merging, liftover, differential expression or causal inference.
All downloaded source files remain unmodified in the workflow workspace.
"""
from __future__ import annotations
import csv, gzip, hashlib, io, json, os, re, tarfile, time
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

ROOT = Path("geo_refresh")
RAW = ROOT / "raw"
REPORTS = ROOT / "reports"
RAW.mkdir(parents=True, exist_ok=True)
REPORTS.mkdir(parents=True, exist_ok=True)
UA = "NEBULA-N001-cardiac-evidence-refresh/1.0 (public GEO data audit)"

SOURCES = {
    "GSE79699_RAW.tar": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE79nnn/GSE79699/suppl/GSE79699_RAW.tar",
    "GSE79699_family.soft.gz": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE79nnn/GSE79699/soft/GSE79699_family.soft.gz",
    "GSE79700_RAW.tar": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE79nnn/GSE79700/suppl/GSE79700_RAW.tar",
    "GSE79700_family.soft.gz": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE79nnn/GSE79700/soft/GSE79700_family.soft.gz",
    "GSE81815_Day5_CPC_control_ATAC_seq_peaks_annot.bed.gz": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE81nnn/GSE81815/suppl/GSE81815_Day5_CPC_control_ATAC_seq_peaks_annot.bed.gz",
    "GSE81815_family.soft.gz": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE81nnn/GSE81815/soft/GSE81815_family.soft.gz",
    "GSE126401_Day5_CPC_Isl1_quanty_transcripts_diff_expr.txt.gz": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126401/suppl/GSE126401_Day5_CPC_Isl1_quanty_transcripts_diff_expr.txt.gz",
    "GSE126401_family.soft.gz": "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126401/soft/GSE126401_family.soft.gz",
}

def fetch(name, url):
    dest = RAW / name
    if dest.exists() and dest.stat().st_size:
        return dest, "CACHED"
    req = Request(url, headers={"User-Agent": UA})
    last = None
    for attempt in range(3):
        try:
            with urlopen(req, timeout=90) as response, dest.open("wb") as out:
                while True:
                    chunk = response.read(1024 * 1024)
                    if not chunk: break
                    out.write(chunk)
            if dest.stat().st_size == 0:
                raise ValueError("empty response")
            return dest, "DOWNLOADED"
        except Exception as exc:
            last = repr(exc)
            dest.unlink(missing_ok=True)
            time.sleep(attempt + 1)
    return None, "FAILED: " + str(last)

def sha256(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""): h.update(chunk)
    return h.hexdigest()

def text_stream(path):
    if path.suffix == ".gz":
        return gzip.open(path, "rt", encoding="utf-8", errors="replace")
    return path.open("rt", encoding="utf-8", errors="replace")

def parse_soft(path):
    if not path or not path.exists(): return []
    samples, current = [], None
    with text_stream(path) as f:
        for line in f:
            line = line.rstrip("\n")
            if line.startswith("^SAMPLE"):
                if current: samples.append(current)
                current = {"sample_block": line.split("=",1)[-1].strip()}
            elif current and line.startswith("!Sample_"):
                k, _, v = line.partition("=")
                key = k.replace("!Sample_", "")
                current.setdefault(key, []).append(v.strip().strip('"'))
        if current: samples.append(current)
    output=[]
    for s in samples:
        def first(k):
            vals=s.get(k,[])
            return " | ".join(vals)
        output.append({
            "gsm":s.get("sample_block",""),
            "title":first("title"),
            "source_name":first("source_name_ch1"),
            "organism":first("organism_ch1"),
            "characteristics":first("characteristics_ch1"),
            "library_strategy":first("library_strategy"),
            "supplementary_file":first("supplementary_file"),
            "data_processing":first("data_processing"),
        })
    return output

def audit_bed(path):
    result={"file":path.name,"format":"BED-like","valid_intervals":0,"invalid_or_header_lines":0,"examples":[],"coordinate_semantics":"BED-format candidate; preserve raw start/end; verify producer documentation before interval arithmetic"}
    opener=gzip.open if path.suffix==".gz" else open
    with opener(path,"rt",encoding="utf-8",errors="replace") as f:
        for line in f:
            if not line.strip() or line.startswith(("#","track","browser")): continue
            cols=line.rstrip("\n").split("\t")
            if len(cols)<3:
                result["invalid_or_header_lines"]+=1; continue
            try:
                start,end=int(cols[1]),int(cols[2])
                if start<0 or end<=start: raise ValueError()
            except Exception:
                result["invalid_or_header_lines"]+=1; continue
            result["valid_intervals"]+=1
            if len(result["examples"])<3:
                result["examples"].append({"chrom":cols[0],"start_raw":start,"end_raw":end,"extra_columns":cols[3:6]})
    return result

def audit_tabular(path):
    result={"file":path.name,"rows":0,"header_preview":[],"format_note":"GEO .xls exports may be tab-delimited text; parser does not assume binary Excel"}
    with text_stream(path) as f:
        for i,line in enumerate(f):
            if i==0: result["header_preview"]=line.rstrip("\n").split("\t")[:20]
            elif line.strip(): result["rows"]+=1
            if i>=2: break
    return result

def main():
    manifest=[]
    downloaded={}
    for name,url in SOURCES.items():
        path,status=fetch(name,url)
        entry={"name":name,"url":url,"status":status}
        if path:
            entry.update({"bytes":path.stat().st_size,"sha256":sha256(path)})
            downloaded[name]=path
        manifest.append(entry)

    samples={}
    for accession in ("GSE79699","GSE79700","GSE81815","GSE126401"):
        p=downloaded.get(accession+"_family.soft.gz")
        samples[accession]=parse_soft(p) if p else []

    bed_audits=[]
    for name,p in downloaded.items():
        if name.endswith(".bed.gz"): bed_audits.append(audit_bed(p))

    tar_members=[]
    for name,p in downloaded.items():
        if name.endswith(".tar"):
            try:
                with tarfile.open(p,"r:*") as tf:
                    for m in tf.getmembers():
                        tar_members.append({"archive":name,"member":m.name,"size":m.size})
                        if m.isfile() and m.name.lower().endswith((".bed",".bed.gz",".xls",".xls.gz")):
                            target=RAW / (Path(name).stem + "__" + Path(m.name).name)
                            with tf.extractfile(m) as src, target.open("wb") as dst:
                                dst.write(src.read())
                            if target.name.lower().endswith((".bed",".bed.gz")):
                                bed_audits.append(audit_bed(target))
                            elif target.name.lower().endswith((".xls",".xls.gz")):
                                bed_audits.append(audit_tabular(target))
            except Exception as exc:
                tar_members.append({"archive":name,"error":repr(exc)})

    txt_audits=[]
    p=downloaded.get("GSE126401_Day5_CPC_Isl1_quanty_transcripts_diff_expr.txt.gz")
    if p: txt_audits.append(audit_tabular(p))

    report={
        "record_date":"2026-12-08",
        "mode":"public_GEO_download_and_metadata_audit",
        "strata":{
            "WANG_2016_DAY7_EB":{"chip_series":"GSE79699","rna_series":"GSE79700","umbrella_series":"GSE79701","cross_stage_merge":False},
            "DOBREVA_2019_DAY5_CPC":{"atac_series":"GSE81815","chip_series":"GSE126400","rna_series":"GSE126401","cross_stage_merge":False}
        },
        "downloads":manifest,
        "samples_by_series":samples,
        "bed_coordinate_audits":bed_audits,
        "tabular_audits":txt_audits,
        "archive_members":tar_members,
        "limitations":[
            "A BED suffix alone is not proof of the producer's coordinate convention; source raw columns are preserved.",
            "No mm9-to-mm10 liftover was performed.",
            "No cross-stage merge was performed.",
            "Day-5 grouped DESeq2 table is not a per-replicate count matrix.",
            "RNA-to-peak gene associations require a declared gene annotation release and sample-level metadata review.",
            "A successful download is not biological validation or causal proof."
        ]
    }
    (REPORTS/"cardiac_geo_refresh_audit.json").write_text(json.dumps(report,indent=2),encoding="utf-8")
    with (REPORTS/"geo_download_manifest.tsv").open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=["name","url","status","bytes","sha256"],delimiter="\t",extrasaction="ignore")
        w.writeheader(); w.writerows(manifest)
    print(json.dumps({"downloads":[{k:v for k,v in x.items() if k!="url"} for x in manifest],"bed_audits":bed_audits,"sample_counts":{k:len(v) for k,v in samples.items()},"archive_members":len(tar_members)},indent=2))
    failed=[x for x in manifest if x["status"].startswith("FAILED")]
    if failed: raise SystemExit("One or more GEO source downloads failed; see manifest")

if __name__=="__main__": main()
