# RUN028 — Wang et al. 2016 Day-7 mESC cardiac embryoid-body module

## Scope boundary
Separate Day-7 mESC-derived cardiac embryoid-body context. NOT Day-5 CPC and NOT E8.25–E9.0 embryo. Never merge as one longitudinal cell series.

## Public sources
- GSE79699 / PRJNA316737: ChIP-seq, GSM2101276 ISL1, GSM2101277 JMJD3, GSM2101275 input. mm9. Processed PeakAnalyzer BED files.
- GSE79700 / PRJNA316736: RNA-seq; SRA runs SRR3309944–SRR3309947 registered, sample/contrast mapping pending GEO metadata verification.
- GSE79701: SuperSeries connecting GSE79699 ChIP-seq and GSE79700 RNA-seq.
- Wang et al., Nucleic Acids Research 2016;44(14):6741–6755. DOI 10.1093/nar/gkw301; PMID 27105846.

## Mechanistic evidence
The paper reports ISL1 interaction with JMJD3 and a role in H3K27me3 demethylation at enhancers of Myocd, Mef2c and additional targets. Day-3 to Day-7 ChIP-qPCR shows H3K27me3 reduction with ISL1 occupancy and active enhancer marks at Myocd/Mef2c. ISL1 or JMJD3 depletion increases H3K27me3 at tested target enhancers and impairs cardiac differentiation.
This is locus-specific ChIP-qPCR/perturbation evidence, not a genome-wide H3K27me3 peak dataset. GSE79699 provides ISL1/JMJD3 ChIP-seq; no matched ATAC-seq series is listed in this study.

## RUN028 execution
Downloads published ISL1 and JMJD3 BED files; validates mm9 BED 0-based half-open coordinates against UCSC chromosome bounds; calculates ISL1/JMJD3 interval overlaps; annotates nearest mm9 RefSeq gene/TSS; creates gene-level evidence and RNA run register. It does not recompute raw RNA-seq, infer differential expression from unverified sample groups, or assert causality from nearest-TSS assignment.

## Integration rules
- Day-7 ISL1 and JMJD3 ChIP intervals may be compared within GSE79699 because same model, build and study context.
- Day-7 RNA-seq GSE79700 is registered but not joined to peaks until GSM/SRR sample group and contrast are verified and counts are reprocessed.
- ATAC status is NOT AVAILABLE IN THIS STUDY. Do not borrow GSE81815 Day-5 CPC ATAC peaks.
- H3K27me3 genome-wide ChIP-seq status is NOT AVAILABLE. Retain published ChIP-qPCR enhancer findings as locus-level literature evidence.
- Nearest TSS is annotation, not proof of enhancer-to-gene regulation.
- Original RUN016–RUN027 history remains intact. Append-only; never write to main.



## RUN028 executed result (2026-12-08)
- GitHub Actions run `47940222089` completed successfully on `n001-bridge-live`; artifact `16114675135`, 334,514 bytes, SHA-256 `8785763d1a5ba97cc44e77231a4c95112d127f566e67ec4aef0c677f4ab2bccd`.
- Imported 2,499 ISL1 BED intervals (GSM2101276) and 12,135 JMJD3 BED intervals (GSM2101277); all 14,634 intervals passed mm9 chromosome-bound checks using BED 0-based half-open coordinates.
- 24 ISL1/JMJD3 interval intersections were calculated. This is interval overlap, not proof of co-occupancy at every enhancer or functional regulation.
- Nearest-TSS annotation did not assign MYOCD or MEF2C as nearest genes in this output. Their published enhancer-level ChIP-qPCR evidence is separately preserved in `PUBLISHED_TARGET_EVIDENCE_RUN028.tsv`; do not force a nearest-TSS link.
- GSE79700 RNA runs SRR3309944–SRR3309947 are registered but not quantified; GSM/SRR group mapping is still HOLD. No peak-to-RNA differential-expression join was made.
- ATAC is not available in the Wang GSE79699/GSE79700 study. Day-5 CPC GSE81815 ATAC remains excluded. Genome-wide H3K27me3 ChIP-seq is also unavailable; the paper supplies locus-specific ChIP-qPCR evidence.


## Corrected artifact rerun
- Final corrected Actions run `47940463080` completed successfully; artifact `16114346902`, 336,395 bytes, SHA-256 `7fcc64a4d32538910cabb975b02727efb875fdd5f470bc98ee84abedda934068`.
- The artifact now preserves BED column 5 as `bed_field5_raw` without assigning an unsupported score/summit meaning, and includes the separate `PUBLISHED_TARGET_EVIDENCE_RUN028.tsv` for eight literature-supported target genes.
- Earlier artifact `16114675135` remains in GitHub Actions history; use corrected artifact `16114346902` as the RUN028 reference artifact.


## RUN030 follow-up
RUN030 adds a separate cross-context audit. Day-5 CPC GSE126400/GSE81815/GSE126401 remains distinct from Day-7 EB GSE79699/GSE79700. It does not relabel CPC ATAC as Wang-study ATAC, and it retains GSE79700 sample-group mapping as HOLD until verified. See ../../symphony-run030/README_RUN030.md and the RUN030 Actions artifact.
