# Cardiac GEO refresh — Time/Data Echo event record

RECORD_DATE=2026-12-08
BRANCH=n001-bridge-live
TGPSC=NO_VERSION
MODE=SIMULATION_ONLY

## Event sequence

1. SOURCE_DISCOVERED: GEO public accession metadata reviewed.
2. SOURCE_FETCHED: GitHub Actions downloads each public GEO supplementary file using the accession-specific NCBI FTP URL.
3. FILE_VALIDATED: record byte size, SHA-256, archive members and parser checks.
4. SAMPLE_MAPPED: parse GEO SOFT family metadata; preserve GSM accession and design labels.
5. COORDINATE_AUDITED: inspect BED-like rows, retain raw coordinates and flag coordinate convention.
6. REPORT_UPLOADED: attach source files and JSON/TSV report as GitHub Actions artifact.

Exact retrieval, processing, workflow and commit times must come from the actual GitHub Actions run and GitHub commit metadata, not from this date-only record.

## Source accessions

Wang Day-7 EB: GSE79699 ChIP + GSE79700 RNA; GSE79701 is the umbrella/SuperSeries.
Dobreva Day-5 CPC: GSE81815 ATAC + GSE126400 ChIP + GSE126401 RNA.

## Safety and interpretation

- Keep Day-7 EB and Day-5 CPC in separate strata.
- Do not infer physical same-sample assay pairing from a shared cell-stage label.
- No liftover or pooled cross-stage model.
- GEO files are public research data; preserve original files and SHA-256 in the run artifact.
- CI output is a reproducibility/audit artifact, not a wet-lab experiment or clinical result.


## Verified GitHub Actions receipt — final persisted run

workflow_run_id=47962915887
job_id=147129580190
branch=n001-bridge-live
head_commit_at_run_start=0742633f93461f056e8cb9b0ddbb3b372e67d80d
workflow_created_at=2026-12-08T01:29:00Z
workflow_started_at=2026-12-08T01:29:00Z
source_download_and_parse_log_window=2026-12-08T01:29:05Z..2026-12-08T01:29:08Z
generated_data_commit=e6f135d152f500c6ca02413c2fd807fe9a32f613
generated_data_commit_at=2026-12-08T01:29:09Z
artifact_id=16123288560
artifact_finalized_at=2026-12-08T01:29:12Z
workflow_completed_at=2026-12-08T01:29:15Z
artifact_sha256=3e151d130a74b287a4d298247e71631a360de689c838d2245e933d5f5993635f

All eight public GEO download entries were marked DOWNLOADED and their byte sizes and SHA-256 values were written to the manifest. The workflow committed the generated coordinate and gene-link TSV/JSON reports to reports/cardiac_genomics/ on n001-bridge-live. The run and artifact are receipts for this data refresh, not biological validation.


## Coordinate reconciliation refresh receipt

workflow_run_id=47963409494
job_id=147131253170
workflow_started_at=2026-12-08T01:32:27Z
source_download_and_parse_log=2026-12-08T01:32:38Z
generated_data_commit=9a06d423f10e63852a7d10aca10a869a54012e2f
generated_data_commit_at=2026-12-08T01:32:38Z
artifact_id=16122924732
artifact_finalized_at=2026-12-08T01:32:41Z
workflow_completed_at=2026-12-08T01:32:44Z
artifact_sha256=4d5433892abc2f8808a51a0ad5572a75992c235636a95f15486d9481ae959977

This run additionally exports MACS XLS per-peak coordinates and an exact per-peak reconciliation against PeakAnalyzer BED. The observed conversion is BED_start=MACS_start-1, BED_end=MACS_end. Day-7 ISL1 matches 2,499/2,499; JMJD3 matches 12,135/13,139 with 1,004 MACS-only intervals.
