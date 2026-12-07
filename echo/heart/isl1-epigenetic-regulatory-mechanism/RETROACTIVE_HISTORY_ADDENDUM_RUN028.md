# NEBULA N-001 ISL1 retrospective history addendum — RUN028

Date: 2026-12-08 (Asia/Bangkok)
Repository: EkaDo-Ekasit/ekadonis-api
Branch: n001-bridge-live
Rule: ADD_MORE_NEVER_ERASE; preserve all earlier runs and source lineage.

## Historical chain retained
RUN021 commit: 2e6415163825b71818b8d1d53d2b67bad7d68a0d.
RUN022: raw-read workflow/pipeline authored; no confirmed reprocessed outputs.
RUN023: peak-to-gene atlas builder authored; not executed at that stage.
RUN025: public processed-coordinate source catalog; no coordinates imported at that stage.
RUN026: published coordinate importer and schema audit. Successful artifact run 47938161761 / artifact 16112537555 / SHA-256 eede9026cb9751f66c0b94de3cbcdc4977614402c49c3be0d5a62389971d7127. Day-5 CPC coordinate convention for GSE126400 remains HOLD; no Day-5 CPC ChIP-to-ATAC/RNA join is valid from that run.
RUN027: follow-up Actions run 47938863137 / artifact 16112869546 / SHA-256 981dfabf828f38530e3ef53b4d3955f4145d98c41547c5cab06e928900bed907. Day-5 CPC and Day-7 EB datasets remained context-separated; no raw SRA/FASTQ recomputation.
RUN028: dedicated Wang et al. 2016 Day-7 mESC cardiac EB pipeline. Workflow run 47940222089 completed successfully; artifact 16114675135; 334,514 bytes; SHA-256 8785763d1a5ba97cc44e77231a4c95112d127f566e67ec4aef0c677f4ab2bccd.

## RUN028 measured outputs
- GSE79699 GSM2101276 ISL1 BED: 2,499 rows.
- GSE79699 GSM2101277 JMJD3 BED: 12,135 rows.
- Total coordinate-valid intervals against UCSC mm9 chromosome sizes: 14,634 / 14,634.
- ISL1/JMJD3 interval intersections: 24.
- Peak rows annotated to nearest UCSC mm9 RefSeq TSS; nearest TSS is descriptive only, not enhancer-to-gene proof.
- Important correction: MYOCD and MEF2C are validated in the Wang paper by locus-specific enhancer ChIP-qPCR/perturbation, but they do NOT appear as nearest-TSS labels in this peak annotation output. Keep their published locus-level evidence in a separate evidence register; do not force a nearest-gene match.
- GSE79700 RNA-seq SRA runs SRR3309944–SRR3309947 registered. Sample-to-condition mapping and quantification are pending; no peak-to-RNA differential-expression join was made.
- No matched ATAC-seq series is identified in GSE79699/GSE79700. Do not import Day-5 CPC GSE81815 ATAC as if it were Day-7 EB.
- No genome-wide H3K27me3 ChIP-seq track in this study's GSE79699 record. H3K27me3 evidence is locus-specific ChIP-qPCR in the publication.
- No raw RNA-seq reads were downloaded/reprocessed in RUN028.

## Biological separation
Day-7 mESC-derived cardiac embryoid bodies (GSE79699/GSE79700) are a distinct in-vitro model from Day-5 CPC (GSE126400/GSE81815/GSE126401) and embryonic E8.25–E9.0 samples (GSE126398/GSE110436/GSE126406). No cross-context pooling or implicit time-course inference.

## Literature
Wang Y et al. Nucleic Acids Research. 2016;44(14):6741–6755. DOI: 10.1093/nar/gkw301. PMID: 27105846.


## Corrected RUN028 artifact attempt
- Initial successful run: `47940222089`, artifact `16114675135`.
- Corrected rerun after preserving BED field 5 as uninterpreted and adding eight-row locus-level published evidence register: run `47940463080`, artifact `16114346902`, SHA-256 `7fcc64a4d32538910cabb975b02727efb875fdd5f470bc98ee84abedda934068`.
- Corrected artifact is authoritative for RUN028; initial artifact remains retained in Actions history.


## Final artifact verification after archive update
A further Actions run triggered by the final README update also completed successfully: run `47940587803`, artifact `16112888304`, 336,395 bytes, SHA-256 `1215801795d192becd96e77b674dd17fcca679a684b72f494e087234755bc0a5`. This is a content-equivalent final artifact rerun; corrected outputs include raw BED field-5 preservation and the separate eight-gene literature evidence table.
