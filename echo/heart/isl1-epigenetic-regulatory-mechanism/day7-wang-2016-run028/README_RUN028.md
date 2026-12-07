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

