# RUN026 — ISL1 cross-context published peak import and audit

This workflow imports the published coordinate files for GSE126400 and GSE79699 from GEO, downloads them in the runner, records SHA-256 checksums, inspects their schema, and writes normalized coordinates with explicit source context. It does not call these coordinates newly computed from raw reads.

## Biological time/context axis
- GSE126398: E8.25–E9.0 anterior mouse embryo, one ISL1 IP and one input (exploratory embryonic occupancy).
- GSE126400: Day-5 mouse cardiac progenitor cells, two ISL1 IP replicates plus one input.
- GSE79699: Day-7 mESC-derived cardiac embryoid bodies, a distinct in-vitro differentiation model; published processed BED/MACS peak files.

These are different sample systems, not a longitudinal series of the same cells. Day 5 and Day 7 refer to differentiation model stages, while E8.25–E9.0 is embryonic developmental age. Never infer a continuous trajectory or temporal causality by sorting these datasets.

## Coordinates
All three source records use mm9. Published coordinates remain mm9. The script downloads GSE126400 peak TXT and GSE79699 BED and MACS XLS, audits the schema and normalizes parsed rows to 0-based start / exclusive end. Summit is kept if available; otherwise midpoint is explicitly a derived proxy. Score is retained only if a recognized score-like column exists. Original files and SHA-256 hashes are kept in the run artifact.

## Gene links and causality
Nearest TSS is not enhancer-to-gene proof. This import does not assign gene targets. Gene links require common-build annotation plus evidence such as enhancer-promoter contact, perturbation, or validated regulatory maps. Peak control of any gene remains NOT_ESTABLISHED without locus perturbation and expression readout.

## Raw-read recomputation
This RUN026 import/audit step does not claim raw-read recalculation. The public GEO records expose raw SRA accessions, but sample-to-run resolution, FASTQ retrieval, alignment, duplicate handling, MACS3 peak calling, replicate reproducibility and checksummed output must be executed and inspected in a separate raw-read run. GSE126398 has a single IP and cannot support replicate reproducibility statistics. Do not compare peak calls across builds without explicit conversion or re-calling against a common pinned reference.

## Sources
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126398
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79699
- Cordero et al., Cell Research (2019), PMID 31024170, DOI 10.1038/s41422-019-0168-1
- Wang et al., Nucleic Acids Research (2016), PMID 27105846, DOI 10.1093/nar/gkw301
- 2023 Stem Cell Reports, PMID 37863045, DOI 10.1016/j.stemcr.2023.09.014

Status fields: PUBLISHED_COORDINATE_IMPORT=WORKFLOW_PENDING; RAW_READS_RECOMPUTED=NO; PEAK_TO_GENE_CAUSALITY=NOT_ESTABLISHED; WET_LAB_VALIDATION=NOT_PERFORMED.
