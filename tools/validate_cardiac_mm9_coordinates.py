#!/usr/bin/env python3
"""Validate all cardiac GEO peak intervals against the UCSC mm9 assembly bounds.

BED records are interpreted as 0-based, half-open per BED specification.
MACS XLS records are interpreted as 1-based, closed; normalized BED coordinates
are [start-1, end). Raw coordinates are never overwritten.
This is contig/bounds validation, not base-by-base sequence alignment.
"""
from __future__ import annotations
import csv, hashlib, json, urllib.request
from pathlib import Path

ROOT = Path("geo_refresh/reports")
SIZES_URL = "https://hgdownload.soe.ucsc.edu/goldenPath/mm9/bigZips/mm9.chrom.sizes"
ASSEMBLY = "mm9"
OUT_TSV = ROOT / "mm9_reference_coordinate_audit.tsv"
OUT_JSON = ROOT / "mm9_reference_coordinate_audit.json"

def download_sizes():
    req = urllib.request.Request(SIZES_URL, headers={"User-Agent":"NEBULA-N001-mm9-coordinate-audit/1.0"})
    with urllib.request.urlopen(req, timeout=60) as response:
        raw = response.read()
    digest = hashlib.sha256(raw).hexdigest()
    sizes = {}
    for line in raw.decode("utf-8").splitlines():
        if not line.strip():
            continue
        chrom, length = line.split()[:2]
        sizes[chrom] = int(length)
    if not sizes:
        raise RuntimeError("UCSC mm9 chromosome-size file was empty")
    return sizes, digest, len(raw)

def validate(chrom, start, end, sizes, coordinate_system):
    length = sizes.get(chrom)
    if length is None:
        return "UNKNOWN_CONTIG", "NOT_CHECKED", "", "", ""
    if coordinate_system == "BED_0_BASED_HALF_OPEN":
        ok = start >= 0 and end > start and end <= length
        s0, e0 = start, end
    else:
        ok = start >= 1 and end >= start and end <= length
        s0, e0 = start - 1, end
    if not ok:
        return "KNOWN_CONTIG", "OUT_OF_BOUNDS_OR_INVALID", s0, e0, length
    if s0 < 0 or e0 > length or e0 <= s0:
        return "KNOWN_CONTIG", "NORMALIZATION_INVALID", s0, e0, length
    return "KNOWN_CONTIG", "PASS", s0, e0, length

def load_rows(path):
    with path.open("r", encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f, delimiter="\t"))

def main():
    sizes, sizes_sha, sizes_bytes = download_sizes()
    rows_out = []
    summary = {}
    bed_index = {}
    for filename, kind, coord in [
        ("peak_coordinates.tsv", "GEO_BED", "BED_0_BASED_HALF_OPEN"),
        ("macs_peak_coordinates.tsv", "MACS_XLS", "MACS_1_BASED_CLOSED"),
    ]:
        path = ROOT / filename
        if not path.exists():
            raise FileNotFoundError(path)
        rows = load_rows(path)
        counts = {"records":len(rows), "pass":0, "unknown_contig":0, "invalid_or_out_of_bounds":0}
        for row in rows:
            try:
                start, end = int(float(row["start_raw"])), int(float(row["end_raw"]))
            except Exception:
                counts["invalid_or_out_of_bounds"] += 1
                rows_out.append({"source_table":filename,"record_type":kind,"stage":row.get("stage",""),
                  "assay":row.get("assay",""),"series_accession":row.get("series_accession",""),
                  "source_file":row.get("source_file",""),"genome_build":row.get("genome_build",""),
                  "chrom":row.get("chrom",""),"start_raw":row.get("start_raw",""),"end_raw":row.get("end_raw",""),
                  "coordinate_system":coord,"contig_status":"NOT_CHECKED","bounds_status":"PARSE_ERROR",
                  "normalized_start0":"","normalized_end0":"","reference_length_bp":""})
                continue
            chrom = row.get("chrom","").strip()
            contig, bounds, s0, e0, length = validate(chrom,start,end,sizes,coord)
            counts["pass" if bounds=="PASS" else ("unknown_contig" if contig=="UNKNOWN_CONTIG" else "invalid_or_out_of_bounds")] += 1
            out = {"source_table":filename,"record_type":kind,"stage":row.get("stage",""),
              "assay":row.get("assay",""),"series_accession":row.get("series_accession",""),
              "source_file":row.get("source_file",""),"genome_build":row.get("genome_build",""),
              "chrom":chrom,"start_raw":start,"end_raw":end,"coordinate_system":coord,
              "contig_status":contig,"bounds_status":bounds,"normalized_start0":s0,
              "normalized_end0":e0,"reference_length_bp":length}
            rows_out.append(out)
            if kind=="GEO_BED" and bounds=="PASS":
                bed_index.setdefault((row.get("stage",""),row.get("assay","")),set()).add((chrom,s0,e0))
        summary[filename] = counts

    # Independently reconcile MACS XLS coordinates to PeakAnalyzer BED after
    # the documented MACS 1-based -> BED 0-based conversion.
    reconciliation = {}
    for assay in ("ISL1_ChIP","JMJD3_ChIP"):
        bed = bed_index.get(("DAY7_EB",assay),set())
        macs = set()
        for r in rows_out:
            if r["record_type"]=="MACS_XLS" and r["stage"]=="DAY7_EB" and r["assay"]==assay and r["bounds_status"]=="PASS":
                macs.add((r["chrom"],int(r["normalized_start0"]),int(r["normalized_end0"])))
        reconciliation[assay] = {"macs_valid_intervals":len(macs),"bed_valid_intervals":len(bed),
          "exact_interval_matches_after_normalization":len(macs & bed),
          "macs_only":len(macs-bed),"bed_only":len(bed-macs)}

    columns = ["source_table","record_type","stage","assay","series_accession","source_file","genome_build",
      "chrom","start_raw","end_raw","coordinate_system","contig_status","bounds_status",
      "normalized_start0","normalized_end0","reference_length_bp"]
    with OUT_TSV.open("w",encoding="utf-8",newline="") as f:
        w=csv.DictWriter(f,fieldnames=columns,delimiter="\t"); w.writeheader(); w.writerows(rows_out)
    total = sum(v["records"] for v in summary.values())
    passed = sum(v["pass"] for v in summary.values())
    failed = total-passed
    report = {"audit_date":"2026-12-08","assembly":"mm9","assembly_alias":"NCBI37 / GRCm37",
      "reference_source":"UCSC mm9 chromosome sizes","reference_url":SIZES_URL,
      "reference_file_sha256":sizes_sha,"reference_file_bytes":sizes_bytes,
      "reference_contigs":len(sizes),"coordinate_records_checked":total,"passed":passed,
      "hold_or_failed":failed,"quality_gate":"PASS" if failed==0 else "HOLD",
      "input_summaries":summary,"macs_bed_reconciliation":reconciliation,
      "coordinate_rules":{"GEO_BED":"0-based, half-open [start,end)",
        "MACS_XLS":"1-based, closed [start,end]; normalized to [start-1,end)"},
      "limitations":["Validates contig identity and interval bounds against the mm9 assembly; does not perform base-by-base sequence alignment.",
        "No liftover to mm10/mm39 was performed.","Raw source coordinates are preserved; normalized coordinates are additional audit fields.",
        "Day-5 CPC and Day-7 EB remain separate biological strata."],
      "external_references":["https://genome.ucsc.edu/FAQ/FAQformat.html",
        "https://macs3-project.github.io/MACS/docs/callpeakxls.html",
        "https://hgdownload.soe.ucsc.edu/goldenPath/mm9/chromosomes/"]}
    OUT_JSON.write_text(json.dumps(report,indent=2),encoding="utf-8")
    print(json.dumps({"coordinate_records_checked":total,"passed":passed,"hold_or_failed":failed,
      "quality_gate":report["quality_gate"],"input_summaries":summary,
      "macs_bed_reconciliation":reconciliation,"reference_file_sha256":sizes_sha},indent=2))

if __name__=="__main__":
    main()
