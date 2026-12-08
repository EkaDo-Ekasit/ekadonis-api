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
