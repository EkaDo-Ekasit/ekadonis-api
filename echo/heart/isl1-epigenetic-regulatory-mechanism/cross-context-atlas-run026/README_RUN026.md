# RUN026 — ISL1 cross-context published peak import and audit

This workflow imports the published coordinate files for GSE126400 and GSE79699 from GEO, downloads them in the runner, records SHA-256 checksums, inspects their schema, and writes normalized coordinates with explicit source context. It does not call these coordinates newly computed from raw reads.

## Biological time/context axis
- GSE126398: E8.25–E9.0 anterior mouse embryo, one ISL1 IP and one input (exploratory embryonic occupancy).
- GSE126400: Day-5 mouse cardiac progenitor cells, two ISL1 IP replicates plus one input.
- GSE79699: Day-7 mESC-derived cardiac embryoid bodies, a distinct in-vitro differentiation model; published processed BED/MACS peak files.
- GSE81815: Day-5 mouse CPC ATAC-seq; GEO lists a merged control ATAC peak BED and BigWig. This is the context-matched accessibility comparator for GSE126400, not a perturbation-matched ISL1-KO ATAC series.
- GSE126401: Day-5 mouse CPC RNA-seq, control versus Isl1-KO, two biological replicates per group; published DESeq2 differential-expression table and BigWig tracks.
- GSE110436 and GSE126406: E8.75 embryo ATAC-seq and RNA-seq, respectively; comparison-only embryonic context, never merged into Day-5 CPC links.

These are different sample systems, not a longitudinal series of the same cells. Day 5 and Day 7 refer to differentiation model stages, while E8.25–E9.0 is embryonic developmental age. Never infer a continuous trajectory or temporal causality by sorting these datasets.

## Coordinates
All three source records use mm9. Published coordinates remain mm9. The script downloads GSE126400 peak TXT, GSE79699 BED and MACS XLS, GSE81815 Day-5 CPC ATAC peak BED from its own GEO supplementary file, and GSE126401 Day-5 CPC differential RNA table extracted from the same GSE80383 super-series archive. It also downloads UCSC mm9 chromosome sizes and refGene annotation. BED coordinates are interpreted as 0-based half-open; MACS XLS coordinates as 1-based inclusive; GSE126400 TXT remains HOLD until its coordinate convention is verified from its actual schema. Unknown conventions and missing chromosome-size validation are never marked valid. Summit is retained only when a source field can be recognized; otherwise midpoint is explicitly a derived proxy. Large raw downloads are kept outside the artifact; only normalized tables, audit JSON and status are uploaded with SHA-256 provenance.

## Gene links and causality
Day-5 CPC ISL1 peaks are intersected with the GSE81815 control ATAC peaks only when the ISL1 coordinates pass validation and both use mm9. Nearest-TSS links are joined to the GSE126401 differential RNA table by gene symbol only as candidate associations; distal nearest-TSS is not enhancer-to-gene proof, and a gene-expression change is not proof that a particular peak caused it. No cross-context join is allowed for Day-7 EB or E8.75 embryo data. Peak control of any gene remains NOT_ESTABLISHED without locus-specific perturbation and expression readout.

## Raw-read recomputation
This RUN026 import/audit step does not claim raw-read recalculation. The public GEO records expose raw SRA accessions, but sample-to-run resolution, FASTQ retrieval, alignment, duplicate handling, MACS3 peak calling, replicate reproducibility and checksummed output must be executed and inspected in a separate raw-read run. GSE126398 has a single IP and cannot support replicate reproducibility statistics. Do not compare peak calls across builds without explicit conversion or re-calling against a common pinned reference.

## Sources
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126398
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79699
- Cordero et al., Cell Research (2019), PMID 31024170, DOI 10.1038/s41422-019-0168-1
- Wang et al., Nucleic Acids Research (2016), PMID 27105846, DOI 10.1093/nar/gkw301
- 2023 Stem Cell Reports, PMID 37863045, DOI 10.1016/j.stemcr.2023.09.014

Status fields: PUBLISHED_COORDINATE_IMPORT=RUN026_ACTIONS_EXECUTED; PER_PEAK_COORDINATE_VALIDATION=SEE_ARTIFACT_SCHEMA_AUDIT; ATAC_RNA_LINKS=VALIDATED_COORDINATES_ONLY; RAW_READS_RECOMPUTED=NO; PEAK_TO_GENE_CAUSALITY=NOT_ESTABLISHED; WET_LAB_VALIDATION=NOT_PERFORMED.


## Published overlap benchmark (not a substitute for RUN026 output)
Gao et al. (Cell Research 2019; DOI 10.1038/s41422-019-0168-1) report approximately 42% overlap of ISL1 ChIP-seq with ATAC-seq peaks in mESC-derived CPCs and 76% overlap for ISL1 sites within TSS ±10 kb, using high-confidence peaks found in both replicates. Use this as a published sanity-check benchmark only; exact percentages can differ with peak definitions, filtering, coordinate conventions and genome-build normalization. The same study reports decreased accessibility at ISL1-ATAC sites after Isl1 or Brg1 loss, supporting a context-specific pioneer-like role rather than universal opening of all chromatin.


## RUN026 executed artifact findings
- Actions run `47938161761` completed successfully on branch `n001-bridge-live`; artifact ID `16112537555`, SHA-256 `eede9026cb9751f66c0b94de3cbcdc4977614402c49c3be0d5a62389971d7127`.
- Imported: GSE126400 ISL1 ChIP 14,165 peaks; GSE79699 BED 2,499 peaks; GSE81815 CPC ATAC 26,429 peaks; GSE126401 CPC differential RNA 31,507 rows.
- GSE126400 coordinate convention remains HOLD: 13,656 rows had RefSeq/TSS cross-check candidates; best exact match rate was 19.8% under the HOMER 1-based-inclusive hypothesis, below the 80% acceptance threshold. No Day-5 CPC ChIP-to-ATAC or ChIP-to-RNA join was performed.
- GSE79699 BED rows passed BED-schema and mm9 bounds checks. The companion `.xls.gz` is a binary Excel workbook, not plain text; parser records `SCHEMA_HOLD` rather than fabricating rows.
- `RAW_READS_RECOMPUTED=NO`; no new SRA/FASTQ alignment or peak calling was performed.
