# RUN032 — Gao et al. (2019) 42% claim reconciliation

## Purpose
Correct the prior RUN031 interpretation and create an auditable gate for an exact, replicate-aware reproduction of Gao et al. (2019), Fig. 6c. No data or biological evidence is fabricated.

## What the paper actually reports
Gao et al., Cell Research 29:486–501 (2019), Fig. 6c reports:
- High-confidence mESC-derived CPC peak sets, with two replicates per assay.
- ATAC peaks: 26,232.
- ISL1 ChIP peaks: 14,082.
- Shared peaks: 5,860.
- 5,860 / 14,082 = 41.6134%, which rounds to 42%.
- At TSS ±10 kb: 5,219 / 6,886 ISL1 peaks = 75.80%, reported as 76%.

The paper caption states that only high-confidence peaks found in both replicate sets were used. Methods describe Bowtie2 to mm9, Picard 1.136 duplicate removal, MACS14 peak calling, ENCODE blacklist removal, and Bedtools v2.15 intersect -wa for replicate intersections and cross-assay overlaps. ATAC uses MACS14 p=1e-5, --nomodel, --shiftsize 100; ISL1 ChIP uses p=1e-8, --nomodel, --shiftsize 80.

## Why RUN031's 41.7% is not proof
RUN031 used the deposited series-level peak tables:
- GSE126400: 14,165 ChIP intervals.
- GSE81815: 26,429 ATAC intervals.
- 5,904 unique ChIP intervals overlap ATAC under its interval model.
- 5,904 / 14,165 = 41.6802%.

Although this rounds to 42%, it is not the paper's exact input set or count. Relative to Fig. 6c it differs by 83 ChIP intervals, 197 ATAC intervals and 44 overlapping ChIP intervals. Thus the similar percentage is a numerical resemblance, not an exact reproduction. RUN031's 6,011 pair count is interval-pair count, not the paper's unique ChIP peak numerator.

## Replicate records required
- ISL1 ChIP replicate 1: GSM3597784
- ISL1 ChIP replicate 2: GSM3597785
- ATAC replicate 1: GSM2176273
- ATAC replicate 2: GSM2176274

RUN032 queries public SRA run metadata for these four GSM records and records returned run accessions/FASTQ links. It does not download or quantify raw reads in this stage. Exact reproduction remains HOLD until raw reads are reprocessed and replicate consensus intervals are independently regenerated.

## Exact reproduction protocol to implement
1. Resolve each GSM to its SRA run(s); archive run metadata and FASTQ checksums.
2. Retrieve raw FASTQ from public SRA/ENA; preserve original sample and replicate labels.
3. Align to mm9 with Bowtie2 using the publication's settings.
4. Remove duplicates with Picard 1.136 and apply the paper's mapping filters.
5. Call ISL1 ChIP peaks per replicate using MACS14 p=1e-8, --nomodel, --shiftsize 80; remove ENCODE blacklist intervals.
6. Call ATAC peaks per replicate using MACS14 p=1e-5, --nomodel, --shiftsize 100; remove ENCODE blacklist intervals.
7. Create each assay's high-confidence set by Bedtools v2.15 intersect -wa across its two replicate peak sets (>=1 bp overlap).
8. Intersect high-confidence ISL1 ChIP and ATAC sets with intersect -wa (>=1 bp).
9. Report exact counts, unique peaks, interval-pair counts, Jaccard/reciprocal overlap, and interval-level concordance separately. Compare to 14,082 / 26,232 / 5,860 and 5,219 / 6,886. Do not force the data to match.
10. If exact peak identities or counts differ, report a discrepancy with tool versions, genome/blacklist checksums and parameter manifest; do not adjust thresholds post hoc to obtain 42%.

## Evidence boundary
Peak overlap shows spatial co-occurrence only. It does not prove that ISL1 caused chromatin opening. Causal evidence in the Gao paper depends on perturbation comparisons (including Isl1/Brg1 loss) and signal changes at relevant sites. Wang et al. (2016) Day-7 EB ISL1–JMJD3/H3K27me3/MYOCD/MEF2C evidence remains a separate context and is not used to validate this Day-5 CPC 42% result.

## Primary sources
- Article: https://doi.org/10.1038/s41422-019-0168-1
- Fig. 6c and methods: https://www.nature.com/articles/s41422-019-0168-1
- GSE126400: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- GSE81815: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
- GSM3597784: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM3597784
- GSM3597785: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM3597785
- GSM2176273: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM2176273
- GSM2176274: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM2176274

## Status
EVIDENCE_RECONCILIATION_COMPLETE; EXACT_REPLICATE_REPRODUCTION_PENDING_RAW_READ_REPROCESSING. No fabricated data, no causal overclaim.
