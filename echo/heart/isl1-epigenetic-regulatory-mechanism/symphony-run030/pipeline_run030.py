#!/usr/bin/env python3
"""RUN030 public GEO provenance and mm9 BED-coordinate audit.
Keeps Day-5 CPC and Day-7 mESC cardiac EB data in separate contexts.
No raw-read reprocessing; no causal peak-to-gene claims.
"""
from pathlib import Path
import csv, gzip, hashlib, json, urllib.request

OUT = Path("results/isl1_run030")
RAW = Path("work/isl1_run030_raw")
OUT.mkdir(parents=True, exist_ok=True)
RAW.mkdir(parents=True, exist_ok=True)
UA = "NEBULA-N001-ISL1-RUN030/1.0 (public research provenance)"
SOURCES = {
    "day7_isl1_bed": ("GSE79699", "DAY7_EB", "ISL1_ChIPseq", "https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM2101nnn/GSM2101276/suppl/GSM2101276_isl-7d_peaks.tss.bed.gz", "BED"),
    "day7_jmjd3_bed": ("GSE79699", "DAY7_EB", "JMJD3_ChIPseq", "https://ftp.ncbi.nlm.nih.gov/geo/samples/GSM2101nnn/GSM2101277/suppl/GSM2101277_jmjd3-7d_peaks.tss.bed.gz", "BED"),
    "day5_atac_bed": ("GSE81815", "DAY5_CPC", "ATACseq", "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE81nnn/GSE81815/suppl/GSE81815_Day5_CPC_control_ATAC_seq_peaks_annot.bed.gz", "BED"),
    "day5_chip_table": ("GSE126400", "DAY5_CPC", "ISL1_ChIPseq", "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126400/suppl/GSE126400_Day5_CPC_Isl1_peaks.txt.gz", "TABULAR_COORDINATES_HOLD"),
    "day5_rna_table": ("GSE126401", "DAY5_CPC", "RNAseq_DE", "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE126nnn/GSE126401/suppl/GSE126401_Day5_CPC_Isl1_quanty_transcripts_diff_expr.txt.gz", "TABULAR_GENE_EXPRESSION"),
    "mm9_chrom_sizes": ("UCSC_mm9", "REFERENCE", "chromosome_sizes", "https://hgdownload.soe.ucsc.edu/goldenPath/mm9/bigZips/mm9.chrom.sizes", "TXT"),
}
DAY7_RNA_RUNS = ["SRR3309944", "SRR3309945", "SRR3309946", "SRR3309947"]

def download(url, dest):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=240) as response:
        data = response.read()
    dest.write_bytes(data)
    return hashlib.sha256(data).hexdigest(), len(data)

def read_text(path):
    data = path.read_bytes()
    try:
        data = gzip.decompress(data)
    except (OSError, EOFError):
        pass
    return data.decode("utf-8", errors="replace")

def parse_bed(text):
    rows = []
    for line in text.splitlines():
        if not line.strip() or line.startswith(("#", "track", "browser")):
            continue
        cols = line.rstrip().split("\\t")
        if len(cols) < 3:
            cols = line.split()
        if len(cols) < 3:
            continue
        try:
            start, end = int(cols[1]), int(cols[2])
        except ValueError:
            continue
        if start >= 0 and end > start:
            rows.append((cols[0], start, end))
    return rows

def intersect(a, b):
    by_chrom = {}
    for chrom, start, end in b:
        by_chrom.setdefault(chrom, []).append((start, end))
    hits = []
    for chrom, start, end in a:
        for bstart, bend in by_chrom.get(chrom, []):
            if start < bend and bstart < end:
                hits.append((chrom, max(start, bstart), min(end, bend)))
    return hits

def main():
    manifest, parsed = [], {}
    for key, (dataset, context, assay, url, fmt) in SOURCES.items():
        path = RAW / (key + (".gz" if url.endswith(".gz") else ".txt"))
        try:
            sha, size = download(url, path)
            row = {"key": key, "dataset": dataset, "context": context, "assay": assay,
                   "url": url, "sha256": sha, "bytes": size, "format": fmt, "status": "DOWNLOADED"}
            if fmt == "BED":
                intervals = parse_bed(read_text(path))
                parsed[key] = intervals
                row["rows"] = len(intervals)
            elif fmt == "TABULAR_COORDINATES_HOLD":
                lines = [x for x in read_text(path).splitlines() if x.strip()]
                row["rows"] = max(0, len(lines)-1)
                row["coordinate_status"] = "HOLD_UNTIL_SCHEMA_AND_CONVENTION_VALIDATED"
                row["header_preview"] = lines[0][:500] if lines else ""
            elif fmt == "TABULAR_GENE_EXPRESSION":
                lines = [x for x in read_text(path).splitlines() if x.strip()]
                row["rows"] = max(0, len(lines)-1)
                row["integration_status"] = "PRESERVED_AS_DAY5_CPC_RNA; GENE_SCHEMA_AND_CONTRAST_REVIEW_REQUIRED"
                row["header_preview"] = lines[0][:500] if lines else ""
            manifest.append(row)
        except Exception as exc:
            manifest.append({"key": key, "dataset": dataset, "context": context,
                             "assay": assay, "url": url, "format": fmt,
                             "status": "DOWNLOAD_HOLD", "error": str(exc)})

    chroms = {}
    if (RAW / "mm9_chrom_sizes.txt").exists():
        chrom_path = RAW / "mm9_chrom_sizes.txt"
        if chrom_path.exists():
            for line in read_text(chrom_path).splitlines():
                cols = line.split()
                if len(cols) >= 2:
                    try: chroms[cols[0]] = int(cols[1])
                    except ValueError: pass

    coordinate_audit = []
    for key in ("day7_isl1_bed", "day7_jmjd3_bed", "day5_atac_bed"):
        intervals = parsed.get(key, [])
        valid = sum(1 for c, s, e in intervals if c in chroms and 0 <= s < e <= chroms[c])
        context = "DAY5_CPC" if key == "day5_atac_bed" else "DAY7_EB"
        coordinate_audit.append({"key": key, "context": context, "genome_build": "mm9",
                                 "coordinate_convention": "BED_0_BASED_HALF_OPEN",
                                 "intervals": len(intervals), "valid": valid,
                                 "invalid": len(intervals)-valid,
                                 "status": "PASS" if intervals and valid == len(intervals) else "HOLD"})

    day7_hits = intersect(parsed.get("day7_isl1_bed", []), parsed.get("day7_jmjd3_bed", []))
    # No Day-5 CPC ChIP-to-ATAC overlap is calculated while GSE126400 coordinates remain unresolved.
    # No Day-7 EB RNA join is calculated while GSE79700 sample-group mapping is unverified.
    rna_register = [
        {"context": "DAY7_EB", "dataset": "GSE79700", "sra_run": run,
         "assay": "RNA-seq", "sample_group": "HOLD_UNVERIFIED", "quantification": "NOT_RECOMPUTED",
         "join_status": "HOLD"} for run in DAY7_RNA_RUNS
    ]
    day5_rna_targets = []
    rna_path = RAW / "day5_rna_table.gz"
    if rna_path.exists():
        rna_lines = [line for line in read_text(rna_path).splitlines() if line.strip()]
        if rna_lines:
            reader = csv.DictReader(rna_lines, delimiter="\t")
            wanted = {"MYOCD", "MEF2C", "BMP2", "FGF10", "GATA6", "SMARCD3", "TBX3", "TBX20"}
            for row in reader:
                symbol = (row.get("SYMBOL") or "").strip().upper()
                if symbol in wanted:
                    day5_rna_targets.append({
                        "gene": symbol, "refseq": row.get("Refseq", ""), "context": "DAY5_CPC", "dataset": "GSE126401",
                        "contrast": "AS_DEPOSITED; direction not independently interpreted",
                        "baseMean": row.get("baseMean", ""), "log2FoldChange": row.get("log2FoldChange", ""),
                        "pvalue": row.get("pvalue", ""), "padj": row.get("padj", ""),
                        "join_status": "TRANSCRIPT_LEVEL_ONLY; NOT_LINKED_TO_PEAKS_WHILE_GSE126400_COORDINATES_HOLD"
                    })
    target_evidence = [
        {"gene": gene, "context": "DAY7_EB", "evidence": "WANG_2016_LOCUS_SPECIFIC_CHIP_QPCR_RECHIP_PERTURBATION",
         "enhancer_status": "LITERATURE_SUPPORTED", "genomewide_H3K27me3_peak": "NOT_AVAILABLE",
         "nearest_TSS_causality": "NOT_ESTABLISHED"}
        for gene in ("MYOCD", "MEF2C")
    ]
    report = {
        "run": "RUN030", "status": "COMPLETED_WITH_HOLDS", "branch": "n001-bridge-live",
        "genome_build": "mm9", "contexts_kept_separate": True,
        "sources": manifest, "coordinate_audit": coordinate_audit,
        "day7_isl1_jmjd3_interval_overlaps": len(day7_hits),
        "day5_cpc_chip_atac_overlap": "HOLD_GSE126400_COORDINATE_SCHEMA",
        "day5_cpc_rna": "SOURCE_DOWNLOADED_TRANSCRIPT_LEVEL_TARGETS_EXTRACTED; PEAK_JOIN_HOLD",
        "day5_cpc_target_rna_rows": len(day5_rna_targets),
        "day7_eb_rna": "HOLD_SAMPLE_GROUP_MAPPING", "day7_rna_runs": DAY7_RNA_RUNS,
        "target_evidence": target_evidence,
        "matched_atac_in_wang_study": "NOT_AVAILABLE",
        "genomewide_h3k27me3_chipseq_in_wang_study": "NOT_AVAILABLE",
        "raw_rna_reprocessed": False, "cross_context_peak_join": False,
        "causal_peak_to_gene_claims": False,
    }
    OUT.joinpath("AUDIT_RUN030.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
    with OUT.joinpath("SOURCE_MANIFEST_RUN030.tsv").open("w", newline="", encoding="utf-8") as f:
        fields = ["key", "dataset", "context", "assay", "url", "sha256", "bytes", "format", "rows", "status", "coordinate_status", "integration_status", "error"]
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t", extrasaction="ignore"); w.writeheader(); w.writerows(manifest)
    with OUT.joinpath("COORDINATE_AUDIT_RUN030.tsv").open("w", newline="", encoding="utf-8") as f:
        fields = ["key", "context", "genome_build", "coordinate_convention", "intervals", "valid", "invalid", "status"]
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t"); w.writeheader(); w.writerows(coordinate_audit)
    with OUT.joinpath("DAY7_ISL1_JMJD3_OVERLAPS_RUN030.tsv").open("w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, delimiter="\t"); w.writerow(["chrom", "start", "end"]); w.writerows(day7_hits)
    with OUT.joinpath("DAY7_RNA_RUN_REGISTER_RUN030.tsv").open("w", newline="", encoding="utf-8") as f:
        fields = list(rna_register[0]); w = csv.DictWriter(f, fieldnames=fields, delimiter="\t"); w.writeheader(); w.writerows(rna_register)
    with OUT.joinpath("DAY5_CPC_TARGET_RNA_RUN030.tsv").open("w", newline="", encoding="utf-8") as f:
        fields = ["gene", "refseq", "context", "dataset", "contrast", "baseMean", "log2FoldChange", "pvalue", "padj", "join_status"]
        w = csv.DictWriter(f, fieldnames=fields, delimiter="\t"); w.writeheader(); w.writerows(day5_rna_targets)
    with OUT.joinpath("WANG2016_TARGET_EVIDENCE_RUN030.tsv").open("w", newline="", encoding="utf-8") as f:
        fields = list(target_evidence[0]); w = csv.DictWriter(f, fieldnames=fields, delimiter="\t"); w.writeheader(); w.writerows(target_evidence)
    OUT.joinpath("STATUS_RUN030.txt").write_text(chr(10).join([
        "RUN030=COMPLETED_WITH_HOLDS",
        "CONTEXTS=DAY5_CPC_AND_DAY7_EB_SEPARATE",
        "DAY5_CPC_CHIP_ATAC=HOLD_COORDINATE_SCHEMA",
        "DAY5_CPC_RNA=TRANSCRIPT_LEVEL_TARGET_ROWS_EXTRACTED; PEAK_JOIN_HOLD",
        "DAY7_EB_CHIP=MM9_BED_VALIDATION",
        "DAY7_EB_RNA=HOLD_SAMPLE_MAPPING",
        "WANG2016_MYOCD_MEF2C=LOCUS_SPECIFIC_LITERATURE_EVIDENCE",
        "MATCHED_WANG_ATAC=NOT_AVAILABLE",
        "GENOMEWIDE_H3K27ME3=NOT_AVAILABLE",
        "CROSS_CONTEXT_JOIN=NO",
        "CAUSALITY=NOT_ESTABLISHED",
    ]) + chr(10), encoding="utf-8")
    print(json.dumps({"status": report["status"], "day7_overlaps": len(day7_hits),
                      "coordinate_audit": coordinate_audit, "source_count": len(manifest)}, indent=2))

if __name__ == "__main__":
    main()
