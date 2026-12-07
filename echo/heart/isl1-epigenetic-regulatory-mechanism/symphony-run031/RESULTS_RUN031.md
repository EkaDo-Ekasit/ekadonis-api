# RUN031 results — source-aware temporal integration

## Execution lineage
- Repository: `EkaDo-Ekasit/ekadonis-api`
- Branch: `n001-bridge-live` (no merge to `main`)
- Workflow: `ISL1 temporal data symphony RUN031`
- Latest verified execution at this note: RUN031 run #14 (GitHub Actions run ID `47945782933`), completed successfully. Artifact ID `16116861750`; SHA-256 `4dc3d005a88b27f9f8424674563254e63a0b149207a0724a5ea692729c1c9a21`.
- Data scope: public GEO, ENA/SRA and UCSC mm9 reference files; no raw reads quantified.

## Day-5 CPC coordinate audit
- GSE126400 annotated ChIP table: 14,165 rows; SHA-256 `ccb4608585325466f25a1b295fe82f8c71d34472c9c2a4e965754cbe9bfc4145`.
- GSE81815 ATAC BED: 26,429 rows; SHA-256 `62eaeae01a0870ed52d6179d3192b2abbcbb91c83539a50273cc6b5cfba6df3f`.
- mm9 bounds: all 14,165 ChIP rows valid under both candidate coordinate interpretations; all 26,429 ATAC BED rows valid as 0-based half-open.
- GSE126400's deposited six-column annotation table does not itself declare BED or MACS-XLS coordinate semantics. Therefore retain `COORDINATE_MODEL=UNRESOLVED`; do not silently convert it.
- Sensitivity: 6,011 ChIP–ATAC interval pairs overlap under both BED 0-based half-open and MACS 1-based closed interpretations; these involve 5,904 unique ChIP peaks and 5,849 unique ATAC peaks. The overlap-pair set is identical under both interpretations. This is robust interval co-occurrence, not causal proof.

## Day-5 CPC peak-to-gene integration
- UCSC mm9 RefSeq gene-body overlap: 9,846 peak–transcript/gene records robust under both coordinate models; 7,713 unique gene symbols.
- Intersecting robust gene-body-linked symbols with GSE126401 transcript-level RNA symbols yields 6,728 symbols.
- These are descriptive gene-body/identifier intersections; 7,713 unique gene symbols have at least one overlapping ChIP peak. No nearest-TSS-only gene assignment is used as causal evidence; no enhancer causality is inferred from gene-body overlap.
- GSE126401 rows remain transcript-level; repeated transcript rows are not independent biological replicates. The deposited contrast direction is not independently reinterpreted here.

## Day-7 GSE79700 SRA mapping
- PRJNA316736 RNA-seq runinfo resolves four runs to two GEO samples:
  - SRR3309944 and SRR3309945 → SRX1668832 / SAMN04589876 / GSM2101278, Control RNA-seq, control shRNA.
  - SRR3309946 and SRR3309947 → SRX1668833 / SAMN04589877 / GSM2101279, shISL1 RNA-seq, Isl1 knockdown shRNA.
- GEO SOFT and SRA run metadata were joined by SRX experiment accession. The group mapping is recorded; no raw FASTQ quantification was run in this workflow.
- This Day-7 EB dataset remains separate from Day-5 CPC datasets.

## Wang et al. (2016) evidence boundary
Wang et al., Nucleic Acids Research 44(14):6741–6755, DOI 10.1093/nar/gkw301, supports Day-7 EB ISL1/JMJD3 cooperation, occupancy/re-ChIP at MYOCD and MEF2C enhancers, and locus-specific H3K27me3 changes following ISL1/JMJD3 perturbation. It does not provide a genome-wide H3K27me3 peak-call dataset or a matched ATAC-seq dataset. The Day-7 literature evidence is not used to relabel Day-5 CPC observations.

## Primary sources
- GSE126400: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- GSE81815: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
- GSE126401: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126401
- GSE79700: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79700
- PRJNA316736: https://www.ncbi.nlm.nih.gov/bioproject/316736
- Wang et al. (2016): https://doi.org/10.1093/nar/gkw301
- Gao et al. (2019): https://doi.org/10.1038/s41422-019-0168-1
- MACS output coordinate documentation: https://macs3-project.github.io/MACS/docs/callpeak
- UCSC BED format specification: https://genome.ucsc.edu/FAQ/FAQformat.html
- UCSC mm9 RefSeq genePred: https://hgdownload.soe.ucsc.edu/goldenPath/mm9/database/refGene.txt.gz

## Status
`COMPLETED_WITH_EXPLICIT_HOLDS`: overlap and identifier intersections computed; GSE126400 coordinate model remains unresolved despite identical overlap results under both hypotheses. Day-7 raw RNA quantification remains outside this run. All biological contexts remain separated.


## Addendum — correction to the 41.7% comparison (RUN032)
The previous statement that RUN031's 41.7% was close to Gao et al.'s 42% must not be interpreted as a reproduction. Gao et al. Fig. 6c reports high-confidence replicate-supported peak sets: 14,082 ISL1 ChIP peaks, 26,232 ATAC peaks and 5,860 shared peaks. Thus 5,860 / 14,082 = 41.6134%, rounding to 42%. At TSS ±10 kb the published values are 5,219 / 6,886 = 75.80%, rounding to 76%.

RUN031 used the deposited series-level tables (14,165 ChIP and 26,429 ATAC) and found 5,904 unique ChIP peaks overlapping ATAC (41.6802%). The count differences are +83 ChIP, +197 ATAC and +44 overlapping ChIP peaks relative to Fig. 6c. The similar percentage is a numerical resemblance only. RUN031's 6,011 interval-pair count is not the same metric as the paper's 5,860 unique overlapping ChIP peaks.

Exact replication requires the two individual ChIP replicates (GSM3597784, GSM3597785) and two individual ATAC replicates (GSM2176273, GSM2176274), per-replicate peak calling, ENCODE blacklist filtering and replicate intersections using the published parameters. This raw-read reprocessing remains HOLD until completed. No causal claim follows from overlap alone.


## RUN033 continuation status — 2026-12-08

The replicate-level raw-read reproduction has been staged in RUN033. At the latest GitHub Actions check, Run #1 (`47948043764`) had passed runner setup and was processing `chip_rep1`; the other replicates were queued. Run #8 (`47948336448`) was pending and had no artifact yet. See the RUN033 workflow and live status in the repository root README. RUN031's 41.68% deposited-series overlap remains a numerical resemblance, not an independent raw-read reproduction.
