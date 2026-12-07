# RUN027 — ISL1 Echo Symphony: coordinate and cross-omic integration gate

**Project:** NEBULA N-001 / ARAYA AUTO ECHO / TIME CELL  
**Repository:** EkaDo-Ekasit/ekadonis-api  
**Branch:** n001-bridge-live (never main)  
**Mode:** RESEARCH / DATA AUDIT; no biological execution  
**Lineage:** RUN021–RUN026 preserved; this note is additive  
**Recorded:** 2026-12-08

## 1. RUN026 execution independently verified

GitHub Actions run `47938161761` completed with conclusion `success` on branch `n001-bridge-live`, head SHA `5413e8ae7949cb77132c7888335aac1c7710a7c9`. Job `import-and-audit` completed all steps, including published GEO downloads and artifact upload.

Artifact:
- Name: `isl1-cross-context-run026`
- Artifact ID: `16112537555`
- SHA-256 digest: `eede9026cb9751f66c0b94de3cbcdc4977614402c49c3be0d5a62389971d7127`
- Created: 2026-12-07T22:49:52Z
- Expires: 2027-03-07T22:49:43Z

Downloaded artifact contents were inspected. Counts:
- GSE126400 Day-5 mouse CPC ISL1 ChIP: 14,165 rows
- GSE79699 Day-7 mESC-derived cardiac EB ISL1 ChIP BED: 2,499 rows
- GSE81815 Day-5 CPC control ATAC: 26,429 rows
- GSE126401 Day-5 CPC RNA differential-expression table: 31,507 rows
- GSE79699 companion MACS `.xls.gz`: 0 rows parsed; binary Excel workbook detected, therefore SCHEMA_HOLD
- Combined ChIP rows in normalized table: 16,664

## 2. Coordinate audit outcome — do not overstate validation

### GSE79699
The published BED-like file passed the BED schema and mm9 chromosome-bound checks in RUN026. Coordinates are treated as 0-based, half-open because the source is BED. Summit was not supplied as a narrowPeak summit offset in the parsed file; midpoint values are explicitly `MIDPOINT_PROXY`, not measured summits.

### GSE126400
The published TXT header is:
`#chr, start, end, distance_to_TSS, Refseq, SYMBOL`.

RUN026 tested its coordinate convention against UCSC mm9 RefSeq TSS and the reported signed TSS distances. Only 13,656 records had usable RefSeq/TSS comparison candidates; the best convention hypothesis matched approximately 19.8%, below the 80% acceptance gate. Therefore all 14,165 GSE126400 peaks remain:
- `coordinate_convention=PENDING_TSS_DISTANCE_CROSSCHECK`
- `coordinate_valid=false`
- ATAC overlap: `NOT_TESTED_UNVALIDATED_COORDINATES`
- nearest-gene/RNA join: `NOT_TESTED_UNVALIDATED_COORDINATES`

Do not force a 0-based or 1-based conversion from this weak match. Inspect the exact GEO supplementary file schema and HOMER/annotatePeaks coordinate semantics, validate against an independent annotation/known locus, and only then release the HOLD.

### GSE79699 XLS
GEO describes this companion as a MACS-generated Excel `.xls` file. The downloaded gzip payload expands to a binary Excel workbook, not tab-separated text. RUN026 correctly preserved it as `SCHEMA_HOLD`; do not parse it as UTF-8 text. Use an actual XLS reader in a later workflow if the file is needed. The published BED remains the coordinate source used in the 2,499-row table.

## 3. Cross-omic integration gate

No peak-to-ATAC or peak-to-RNA biological link is currently promoted to VERIFIED:
- GSE126400 ChIP coordinates are unvalidated, so overlap with GSE81815 ATAC and nearest-TSS/RNA matching are blocked.
- GSE81815 is Day-5 CPC control ATAC and GSE126401 is Day-5 CPC control-versus-Isl1-KO RNA. They are context-matched at the study/model level, but this does not mean the ChIP peak coordinate convention is valid or that specimens are paired one-to-one.
- GSE79699 is Day-7 mESC-derived cardiac EB. Do not join its peaks to Day-5 CPC ATAC/RNA as if they were matched samples. A separate Day-7 RNA integration would require an explicitly verified GSE79701 sample/contrast and matching gene identifiers.
- GSE126398 is E8.25–E9.0 anterior embryo ISL1 ChIP with one IP and one input. It remains exploratory and cannot support replicate reproducibility.
- GSE110436 E8.75 embryo ATAC and GSE126406 E8.75 embryo RNA are a separate embryonic context. Keep these comparisons separate from Day-5 CPC and Day-7 EB.

Required peak-to-omic evidence fields for any later released link:
1. same genome build and verified coordinate convention;
2. overlap fraction and base-pair overlap with an explicitly named ATAC peak set;
3. gene-link method (promoter overlap, enhancer-to-gene evidence, or nearest-TSS candidate);
4. RNA contrast, direction, log2FC and adjusted p-value;
5. cell context, developmental stage, genotype, biological replicate structure;
6. evidence grade and limitations.

Nearest TSS plus RNA differential expression is a candidate association only. It does not prove that the peak regulates the gene. No gene is designated causally controlled.

## 4. Published research context

- Cordero et al., *Cell Research* (2019), DOI 10.1038/s41422-019-0168-1, PMID 31024170: ISL1 pioneer-like function with BRG1/BAF60C machinery; the study reports context-specific accessibility changes after Isl1 or Brg1 loss. Its published CPC overlap benchmark is not a substitute for recomputing this artifact's overlaps.
- Wang et al., *Nucleic Acids Research* (2016), DOI 10.1093/nar/gkw301, PMID 27105846: Day-7 mESC-derived cardiac EB ISL1/JMJD3 ChIP; 2,499 ISL1 peaks and 472 potential direct targets from combined ChIP/RNA evidence. "Potential direct target" is not universal causal proof.
- Jia et al., *Nature Communications* (2018), DOI 10.1038/s41467-018-07307-6, PMID 30451828: E7.5–E9.5 CPC single-cell RNA/ATAC lineage context; accessibility-expression correlation is not proof of temporal precedence.
- *Stem Cell Reports* (2023), DOI 10.1016/j.stemcr.2023.09.014, PMID 37863045: human iPSC-derived CP vs MNP ISL1 binding is lineage-specific; human results are not merged into the mouse mm9 atlas.
- MACS documentation distinguishes XLS 1-based coordinates from BED-style 0-based coordinates. This applies to the format, not as permission to reinterpret an unrelated GEO table without checking its own producer/schema.

## 5. Source register

- GSE126400: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- GSM3597783 processing metadata: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM3597783
- GSE79699: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79699
- GSM2101276: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM2101276
- GSE126398: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126398
- GSE110436 series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110436
- GSE126406: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126406
- GSE80383 super-series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE80383
- MACS output coordinate documentation: https://macs3-project.github.io/MACS/docs/callpeakxls.html
- HOMER annotatePeaks documentation: http://homer.ucsd.edu/homer/ngs/annotation.html

## 6. Echo / Time-Cell event ledger

Each source and output is an immutable event in the data lineage:
- `SOURCE_FETCHED`: URL, accession, timestamp, byte count, SHA-256
- `SCHEMA_INSPECTED`: observed header/format and parser version
- `COORDINATE_AUDITED`: genome build, coordinate convention, bounds, cross-check method
- `INTEGRATION_BLOCKED`: reason and held record count
- `ARTIFACT_UPLOADED`: Actions run ID, artifact ID, digest, expiry
- `HUMAN_REVIEW_PENDING`: unresolved scientific interpretation

Timestamps record when an event was logged; they do not imply autonomous background activity or biological time. Preserve raw source, parsed outputs, and normalized derivatives as separate provenance layers.

## 7. Current disposition

`RUN026_ACTIONS=SUCCESS_VERIFIED`  
`RUN026_ARTIFACT=DOWNLOADED_AND_INSPECTED`  
`GSE126400_COORDINATES=HOLD`  
`GSE79699_BED_COORDINATES=SCHEMA_AND_BOUNDS_PASS`  
`GSE79699_XLS=SCHEMA_HOLD_BINARY_XLS`  
`DAY5_CHIP_ATAC_RNA_LINKS=BLOCKED_PENDING_COORDINATE_VALIDATION`  
`DAY7_CHIP_DAY5_OMICS_JOIN=PROHIBITED_CONTEXT_MISMATCH`  
`GSE126398_REPLICATE_STATUS=ONE_IP_EXPLORATORY`  
`RAW_READ_RECOMPUTATION=NOT_PERFORMED`  
`CAUSAL_PEAK_TO_GENE=NOT_ESTABLISHED`

Governance: `ADD_MORE_NEVER_ERASE`; `VERIFY_BEFORE_INTEGRATION`; `USER_PROVIDED != VERIFIED`; `UNKNOWN_SOURCE = HOLD`; `SIMULATION_ONLY`.
