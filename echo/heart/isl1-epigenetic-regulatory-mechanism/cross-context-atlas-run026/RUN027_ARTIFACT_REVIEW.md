# RUN027 — RUN026 artifact inspection and cross-context link audit

STATUS: GITHUB_OBSERVED
PROJECT: NEBULA N-001 / ISL1 cardiac progenitor research
BRANCH: n001-bridge-live
PARENT_RUN: 47938161761
PARENT_HEAD_SHA: 5413e8ae7949cb77132c7888335aac1c7710a7c9
PARENT_ARTIFACT_ID: 16112537555
PARENT_ARTIFACT_NAME: isl1-cross-context-run026
PARENT_ARTIFACT_SHA256: eede9026cb9751f66c0b94de3cbcdc4977614402c49c3be0d5a62389971d7127
PARENT_ARTIFACT_BYTES: 1263999
PARENT_RUN_CONCLUSION: success
PARENT_JOB: import-and-audit / success

## Artifact files inspected
- PUBLISHED_PEAKS_NORMALIZED_RUN026.tsv
- ATAC_PEAKS_GSE81815_RUN026.tsv
- RNA_DIFFERENTIAL_GSE126401_RUN026.tsv
- SCHEMA_AUDIT_RUN026.json
- RUN026_STATUS.txt

## Observed row counts
- GSE126400 Day-5 CPC ISL1 ChIP: 14,165 peaks
- GSE79699 Day-7 mESC-derived cardiac EB ISL1 ChIP BED: 2,499 peaks
- GSE79699 MACS XLS companion: 0 parsed rows; binary XLS was incorrectly attempted as text and is SCHEMA_HOLD
- GSE81815 Day-5 CPC ATAC: 26,429 peaks
- GSE126401 Day-5 CPC RNA differential table: 31,507 rows
- UCSC mm9 refGene: 46,881 transcript records

## Coordinate audit
- All datasets in this artifact are declared mm9; cross-context merging is prohibited.
- GSE126400 header: #chr, start, end, distance_to_TSS, Refseq, SYMBOL. The importer parsed 14,165 rows but did not establish the coordinate convention.
- The attempted RefSeq/TSS cross-check tested 13,656 rows. Exact signed-distance matches: 16 under BED 0-based half-open (0.117%) and 2,702 under the alternative 1-based-inclusive hypothesis (19.786%). Neither meets the configured acceptance threshold. Result: HOLD. Do not normalize or link these ChIP intervals to ATAC/RNA as validated coordinates.
- GSE79699 BED: 2,499 rows parsed as BED-like, 0-based half-open, and within mm9 chromosome bounds. Interval coordinates may be used within the Day-7 EB context. The current parser does not correctly establish the meaning of all extra BED columns: one numeric extra column was placed in the output score field despite looking like a coordinate-like value. Therefore score and summit are NOT VERIFIED; midpoint is only a proxy.
- GSE79699 MACS XLS is a binary legacy Excel workbook. It must be parsed with an XLS-aware reader (for example xlrd) in a future run, not decoded as plain text.
- No GSE126398 embryo peak coordinates were imported in this run. That study has one ISL1 IP and one input, so it remains descriptive/exploratory and cannot support replicate reproducibility statistics.

## ATAC / RNA linkage audit
- Day-5 CPC has a context-matched candidate set: GSE126400 ChIP, GSE81815 ATAC, and GSE126401 RNA, all mm9.
- Actual ChIP-to-ATAC and ChIP-to-RNA joins were blocked because GSE126400 coordinate validity remained HOLD. Artifact fields correctly show NOT_TESTED_UNVALIDATED_COORDINATES; no overlap count or gene association from this set is a validated result.
- GSE79699 is a separate Day-7 mESC-derived cardiac EB model. Its 2,499 BED intervals were not cross-joined to Day-5 CPC ATAC/RNA.
- E8.75 embryo ATAC (GSE110436) and RNA (GSE126406) are separate embryo context datasets and were not merged with Day-5 CPC or Day-7 EB.
- Nearest-TSS proximity is not enhancer-to-gene proof. No peak-to-gene causal relationship is established.

## Published research context
- Cordero/Gao et al., Cell Research 2019, DOI 10.1038/s41422-019-0168-1: ISL1 binding and accessibility are context-specific; the paper reports overlap between ISL1 ChIP and ATAC in CPCs, but this does not validate an individual coordinate row in this artifact.
- Wang et al., Nucleic Acids Research 2016, DOI 10.1093/nar/gkw301: ISL1/JMJD3 occupancy and enhancer evidence at MYOCD and MEF2C in Day-7 mESC-derived cardiac EB; published processed peaks and biological evidence must remain distinct.
- Jia et al., Nature Communications 2018, DOI 10.1038/s41467-018-07307-6: single-cell RNA/ATAC data cover E7.5–E9.5 CPC states; useful for independent developmental context, not a matched longitudinal sample series with the other accessions.
- 2023 Stem Cell Reports, DOI 10.1016/j.stemcr.2023.09.014: ISL1 binding is lineage-specific in human iPSC-derived CP vs MNP; human coordinates must not be merged with mouse mm9.

## Required next corrections
1. Add a strict source-schema parser for GSE79699 BED: preserve raw columns, map only confirmed fields, and do not label numeric coordinate-like fields as score.
2. Parse GSE79699 MACS XLS with an XLS-aware library and retain its original values and provenance.
3. Resolve GSE126400 coordinate semantics from the source-generation method or an independent coordinate/track validation. Until then keep all its peaks in HOLD and do not perform ATAC/RNA joins.
4. Add GSE126398 processed supplementary tracks only as a separate embryo context, preserving the single-IP limitation.
5. Only after coordinates pass, calculate interval overlaps and gene-level RNA matches within the same biological context and build, with separate fields for overlap, nearest-TSS, expression association, and causal status.
6. Raw SRA/FASTQ reprocessing has not been performed. No new peak calls, IDR/reproducibility analysis, or wet-lab validation are claimed.

RULES: ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; USER_PROVIDED != VERIFIED; UNKNOWN_SOURCE = HOLD; SPEC_VERSION=NO_VERSION.
