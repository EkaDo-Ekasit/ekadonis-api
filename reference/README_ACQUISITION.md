# N001 Reference Acquisition — RHNumtS.2 + GRCh38.p14

## Purpose
Acquire and preserve the **original RHNumtS.2 supplementary workbook** and the **complete NCBI GRCh38.p14 reference assembly**, then prepare a reproducible, auditable input set for the Humanin / MOTS-c / SHLP1–6 NUMT comparison.

## Canonical sources
- RHNumtS.2 original article and supplementary workbook: https://doi.org/10.1186/1471-2164-12-517
- Supplementary workbook filename: `12864_2011_3668_MOESM1_ESM.XLS`
- RHNumtS.2 coordinate build: **hg18** (not hg19 or GRCh38)
- GRCh38.p14: NCBI assembly **GCF_000001405.40**
- NCBI Datasets package documentation: https://www.ncbi.nlm.nih.gov/datasets/docs/v2/reference-docs/data-packages/genome/

## Acquisition
Run the manual GitHub Actions workflow:
`.github/workflows/n001-reference-acquisition.yml`

It attempts the publisher's supplementary XLS URL and a BMC fallback; validates the XLS signature; downloads the exact NCBI assembly package with genomic FASTA and sequence report; computes SHA-256; and uploads a time-limited artifact. It does not silently convert the original workbook or rewrite historical coordinates.

## Data layout after successful workflow
- `original/12864_2011_3668_MOESM1_ESM.XLS` — byte-preserved original workbook
- `grch38_p14/GCF_000001405.40_GRCh38.p14_genomic.fna` — complete genomic FASTA
- `grch38_p14/sequence_report.jsonl`
- `grch38_p14/assembly_data_report.jsonl`
- `checksums/SHA256SUMS.txt`
- `checksums/md5sum.txt` — NCBI-provided checksums
- `ACQUISITION_MANIFEST.json`

The artifact is the large-data transport layer; Git stores the workflow, source metadata, validation logic and evidence records. Do not commit a multi-gigabyte FASTA into ordinary Git history.

## Interpretation / safety gates
1. Original RHNumtS.2 workbook remains hg18. Preserve all original worksheet names, columns, rows, coordinate systems and cell values.
2. Any hg18→GRCh38.p14 liftover is a **separate derived file**. Record chain file/version, unmapped, split, multi-mapped and ambiguous intervals. Never overwrite hg18 coordinates.
3. Compare RHNumtS.2 rCRS coordinates with NC_012920.1 using strand-aware and circular-D-loop-aware logic.
4. Align all eight peptide candidate sequences to the full GRCh38.p14 nuclear assembly, RHNumtS.2 original intervals, and MTRNR2L1–13 paralog loci. Retain all hits and raw outputs.
5. No-hit in a reference assembly/catalogue does not exclude private or individual-specific NUMTs.
6. Reference acquisition is not alignment; alignment is not proof of expression or translation; genomic origin stays `U/HOLD` until sample-specific evidence supports promotion.

## Current state
`ACQUISITION_PIPELINE_AUTHORED; SOURCE_BINARY_DOWNLOAD_NOT_YET_VERIFIED`.
The source article reports 766 HSP fragments and 585 assembled loci. Full workbook and full genome download are **pending workflow execution**.
