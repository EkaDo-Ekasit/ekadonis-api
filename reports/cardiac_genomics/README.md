# Cardiac genomics data refresh — 2026-12-08

## Verified run

GitHub Actions: https://github.com/EkaDo-Ekasit/ekadonis-api/actions/runs/47963409494
Run ID: 47963409494
Job ID: 147131253170
Artifact ID: 16122924732
Artifact: n001-cardiac-geo-refresh-31
Artifact SHA-256: 4d5433892abc2f8808a51a0ad5572a75992c235636a95f15486d9481ae959977
Generated report commit: 9a06d423f10e63852a7d10aca10a869a54012e2f
Run started: 2026-12-08T01:32:27Z
Artifact finalized: 2026-12-08T01:32:41Z

All eight declared GEO downloads succeeded. The artifact retains original compressed source supplements, family SOFT metadata, file SHA-256 values, raw coordinate files, generated tables and JSON audit.

## Strata — never pool

### Wang et al. 2016 — Day-7 EB

- ChIP series: GSE79699; GSM2101275 input, GSM2101276 ISL1, GSM2101277 JMJD3.
- RNA series: GSE79700; GSM2101278 control shRNA, GSM2101279 Isl1 knockdown shRNA.
- GSE79701 is the umbrella/SuperSeries accession, not the RNA-seq subseries.
- Sample design and paper identify Day-7 embryoid bodies; the sample records' source-name text alone is not sufficient to redefine the stage.
- Day-7 RNA Cuffdiff table has 16,383 data rows, condition labels control and shIsl1, and columns for condition-level values and differential statistics. It is not a per-replicate raw-count matrix.

### Dobreva et al. 2019 — Day-5 CPC

- ATAC: GSE81815, GSM2176273 and GSM2176274. The supplied merged bigWig and annotated BED are explicitly named as control ATAC; this is not a paired control-vs-Isl1-KD ATAC peak contrast.
- RNA: GSE126401, GSM3597786/87 control and GSM3597788/89 Isl1-KO.
- Processed RNA table has 20,701 gene-symbol rows and separate raw count/RPKM columns for two control and two Isl1-KO replicates.
- ATAC and RNA are distinct assays/cohorts; the join is by annotated gene symbol and stage, not proof of same physical cells.

## Coordinate and gene-link results

| Source | Valid raw intervals | Unique annotated genes |
|---|---:|---:|
| Day-5 CPC ATAC BED | 26,429 | 15,351 |
| Day-7 EB ISL1 ChIP BED | 2,499 | 2,049 |
| Day-7 EB JMJD3 ChIP BED | 12,135 | 4,524 |
| **Total BED-like rows** | **41,063** | — |

MACS XLS tables: ISL1 2,499 rows; JMJD3 13,139 rows. The JMJD3 PeakAnalyzer BED has 12,135 rows. These different processed representations must both be retained; do not assume one-to-one equivalence.

Gene-level associations:
- Day-5 CPC ATAC to RNA: 13,712 matched gene symbols.
- Day-7 EB ISL1/JMJD3 peak annotations to Cuffdiff table: 3,321 matched genes.

These are candidate peak-to-gene/expression associations, not causal proof. The Day-5 CPC join uses control ATAC peaks against expression values for control and Isl1-KO RNA samples; it does not establish a condition-matched ATAC differential effect.

## Coordinate semantics and limitations

- GEO metadata reports mm9 for these studies.
- peak_coordinates.tsv preserves original chromosome/start/end values and original BED annotation fields.
- Coordinate convention is flagged UNCONFIRMED_BEDLIKE_RAW; no coordinate shifting, interval normalization or mm9-to-mm10 liftover was performed.
- No cross-stage join, pooled differential-expression model or merged replicate set was created.
- Day-7 EB sample-level per-replicate RNA counts are not available in the downloaded processed supplement. The Cuffdiff file is condition-level. Day-5 CPC has per-replicate columns in the supplied processed expression table.
- Results depend on GEO submitter-supplied peak annotations and gene symbols. Re-annotation against a pinned mm9 transcript release is a separate future step.

## Generated files

- peak_coordinates.tsv — 41,063 per-peak raw coordinate records from BED sources.
- macs_peak_coordinates.tsv — MACS XLS coordinate rows for Day-7 ISL1/JMJD3 peaks, preserved separately from PeakAnalyzer BED.
- macs_bed_reconciliation.tsv — per-peak comparison and observed coordinate conversion/match status.
- day5_cpc_atac_to_rna_gene_link.tsv — 13,712 matched genes with per-replicate Day-5 CPC raw counts and RPKM.
- day7_eb_chip_to_rna_gene_link.tsv — 3,321 matched genes with Day-7 control vs shIsl1 Cuffdiff fields.
- cardiac_geo_refresh_audit.json — downloads, checksums, sample metadata, coordinate counts and limitations.
- geo_download_manifest.tsv — source URLs, byte counts and SHA-256.

Sources:
- Wang et al. 2016: https://doi.org/10.1093/nar/gkw301
- GSE79699: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79699
- GSE79700: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79700
- GSE79701 umbrella: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79701
- Dobreva et al. 2019: https://pubmed.ncbi.nlm.nih.gov/31024170/
- GSE81815: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
- GSE126401: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126401

SIMULATION_ONLY=TRUE
ADD_MORE_NEVER_ERASE=TRUE
DAY5_CPC_NE_DAY7_EB=TRUE
NO_LIFTOVER=TRUE
NO_CAUSAL_CLAIM=TRUE


Coordinate cross-check: the next GEO refresh run exports MACS XLS intervals separately and compares exact (chrom,start,end) tuples against PeakAnalyzer BED intervals. Different file-generation pipelines are retained separately; no forced one-to-one mapping or coordinate normalization.


## MACS XLS ↔ PeakAnalyzer BED reconciliation

The raw exact tuple comparison initially returned zero because the two exported formats use different start-coordinate conventions. An explicit per-peak comparison showed a systematic transformation:

BED_start = MACS_XLS_start - 1
BED_end   = MACS_XLS_end

This is consistent with converting 1-based closed MACS coordinates to 0-based half-open BED coordinates. We preserve both original source coordinates and record this as an observed, evidence-backed conversion rather than silently shifting values.

- Day-7 EB ISL1: 2,499/2,499 MACS intervals match PeakAnalyzer BED after the start-minus-one conversion; no unmatched intervals.
- Day-7 EB JMJD3: 12,135/13,139 MACS intervals match BED after conversion; 1,004 MACS XLS intervals have no BED match; no BED-only intervals.
- The 1,004 unmatched JMJD3 intervals remain in the MACS coordinate export and are not discarded or imputed.
- macs_bed_reconciliation.tsv records each MACS interval and its match status.
- macs_peak_coordinates.tsv retains all MACS XLS coordinates unchanged.

This pattern is strongly consistent with the standard BED coordinate convention, but the source files remain preserved and the transform is explicitly logged. No coordinate liftOver was performed.
