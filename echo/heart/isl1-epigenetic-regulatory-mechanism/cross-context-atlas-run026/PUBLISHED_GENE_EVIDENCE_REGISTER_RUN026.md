# Published evidence and candidate gene register — RUN026

The gene list below is a literature-evidence register, not itself a coordinate-level atlas. RUN026 Actions has executed and produced a downloadable artifact; exact per-peak conclusions remain provisional until the smaller, final artifact is inspected and schema/coordinate HOLD flags are reviewed. Only validated mm9 coordinates may be joined to Day-5 CPC ATAC/RNA.

Key publications:
- Wang et al. 2016, NAR 44:6741–6755, PMID 27105846, DOI 10.1093/nar/gkw301. ISL1/JMJD3 enhancer occupancy at MYOCD and MEF2C with ChIP/re-ChIP validation in day-7 mESC-derived EBs; 2,499 ISL1 peaks and 472 potential direct targets were reported.
- Cordero et al. 2019, Cell Research 29:486–501, PMID 31024170, DOI 10.1038/s41422-019-0168-1. Embryonic and Day-5 CPC datasets; ISL1 pioneer-like chromatin role with BRG1/BAF60C context.
- 2023 Stem Cell Reports, PMID 37863045, DOI 10.1016/j.stemcr.2023.09.014. Human CP vs MNP lineage-specific ISL1 binding; MYL4 example; distinct species/model.
- TBX5 is HOLD as a context-specific finding because occupancy changes after NKX2.5 loss.

No gene is marked as causally controlled by a peak. Nearest-TSS association alone is insufficient.


## Context-matched public companion datasets
- GSE81815: Day-5 CPC ATAC-seq. GEO describes a merged control ATAC peak BED and BigWig; use only as a baseline accessibility overlap comparator for validated GSE126400 Day-5 CPC ISL1 peaks.
- GSE126401: Day-5 CPC RNA-seq, control versus Isl1-KO, n=2 per group; DESeq2 differential-expression table. Join by gene symbol only after mm9 nearest-TSS annotation, label as candidate association, and do not claim the peak caused the RNA change.
- GSE110436 (E8.75 embryo ATAC) and GSE126406 (E8.75 embryo RNA) are a separate embryonic context. Keep separate from Day-5 CPC; use for cross-context comparison only.
- GSE79699 remains Day-7 mESC-derived cardiac EB, a separate in-vitro differentiation model.

## Integration guardrails
- coordinate_valid=false or unknown coordinate convention => no ATAC overlap and no nearest-TSS/RNA join.
- ATAC overlap means interval overlap with a published accessibility peak, not chromatin remodeling causality.
- Nearest-TSS + differential expression is a candidate association, not enhancer-to-gene assignment.
- No raw SRA/FASTQ reprocessing or new peak calling has been performed by this published-coordinate import.


## RUN028 Day-7 mESC cardiac EB evidence
Wang et al. 2016 Day-7 evidence is separately archived under `day7-wang-2016-run028/`. GSE79699 ISL1/JMJD3 BED peaks: 2,499 and 12,135; 24 interval overlaps after mm9 bounds validation. GSE79700 RNA-seq SRA runs are registered but not yet quantified. No matched ATAC or genome-wide H3K27me3 ChIP-seq is available in this study. MYOCD/MEF2C enhancer ChIP-qPCR evidence is retained in a locus-level literature register and is not inferred from nearest TSS.
