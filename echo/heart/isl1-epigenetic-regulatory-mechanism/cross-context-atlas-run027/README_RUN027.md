# RUN027 — ISL1 coordinate diagnostics and Day5 CPC evidence links

**Branch:** n001-bridge-live (append-only; main untouched)  
**Mode:** published processed-data integration; research only  
**Reference build:** mm9

## Public data sources
- GSE126400: Day-5 mouse CPC ISL1 ChIP-seq; GSM3597783 input and GSM3597784/785 IP replicates. Published peak TXT includes chromosome, start, end, distance_to_TSS, RefSeq and SYMBOL.
- GSE81815: Day-5 CPC control ATAC-seq published peak BED; mm9.
- GSE126401: Day-5 CPC control vs Isl1-KO RNA-seq differential-expression table; mm9.
- GSE79699: Day-7 mESC-derived cardiac EB ISL1 ChIP; published BED retained separately. Binary MACS XLS remains HOLD.
- GSE126398: E8.25–E9.0 anterior embryo ISL1 ChIP; one IP plus one input only; exploratory and not joined to Day-5 CPC.
- UCSC mm9 chromosome sizes and refGene used for bounds and RefSeq/TSS diagnostics.

## RUN027 execution result
- Final GitHub Actions run: 47939317510 — SUCCESS.
- Final artifact: isl1-cross-context-run027; artifact ID 16114425354; 1,154,030 bytes.
- Artifact SHA-256: b687f446ae1489105a48aec961035d7b19c4af8682c241359852498235fffcbb.
- A previous successful run was 47939165874 (artifact 16112523720); final run repeated the pipeline after narrowing workflow triggers.
- GSE126400 ISL1 ChIP: 14,165 peaks.
- GSE81815 Day-5 CPC ATAC: 26,429 peaks.
- GSE126401 RNA DE: 20,698 unique gene symbols.
- GSE79699 Day-7 EB BED: 2,499 peaks.
- GSE126400 coordinate convention remains HOLD: the best tested model (1-based inclusive + strand-oriented distance) matched only 2,698 / 13,635 RefSeq-linked records (19.79%), far below the 80% acceptance rule.
- All 14,165 ChIP intervals fit mm9 chromosome bounds under both tested coordinate hypotheses, but bounds validity does not establish coordinate convention.
- ATAC sensitivity: 5,904 of 14,165 ChIP peaks overlap at least one Day-5 CPC ATAC interval under each coordinate hypothesis; 6,011 interval-overlap pairs in total. Counts are identical under the two hypotheses, but remain PROVISIONAL because the ChIP coordinate convention is unresolved.
- RNA association: 12,317 peak rows match the source-annotated SYMBOL to the Day-5 CPC RNA table. Among these, 639 peak rows map to symbols with padj < 0.05 (373 unique symbols). This is a candidate association only; multiple peaks can map to one gene and no peak-to-gene causality is established.

## Coordinate and cross-assay policy
RUN027 evaluates BED 0-based half-open and 1-based inclusive hypotheses plus multiple distance-to-TSS sign/orientation models. The coordinate is accepted only with at least 500 RefSeq matches, at least 80% exact agreement, and a unique model margin. Otherwise it remains HOLD.
- ATAC overlap is a same-context interval-overlap observation, not proof of enhancer function.
- RNA association uses the original peak SYMBOL annotation; it is not enhancer-to-gene proof.
- GSE81815 is a control ATAC peak set, while GSE126401 contrasts control and Isl1-KO RNA; this is not a matched perturbation-level ATAC/RNA multiome.
- Day-7 EB and embryonic datasets are not joined to Day-5 CPC. These are distinct biological models, not a longitudinal series of the same cells.

## Artifact outputs
- DAY5_CPC_PEAK_ATAC_RNA_RUN027.tsv
- ATAC_PEAKS_GSE81815_RUN027.tsv
- RNA_DE_GSE126401_RUN027.tsv
- COORDINATE_MODEL_AUDIT_RUN027.json
- RUN027_STATUS.json and RUN027_STATUS.txt

## Limits
No SRA/FASTQ download, alignment, duplicate processing, or new peak calling is performed. No causal peak-to-gene claim, wet-lab validation, or clinical validation is made. Missing or ambiguous source metadata remains HOLD.

## Research references
- Cordero et al. 2019, Cell Research, DOI 10.1038/s41422-019-0168-1, PMID 31024170.
- Wang et al. 2016, Nucleic Acids Research, DOI 10.1093/nar/gkw301, PMID 27105846.
- Jia et al. 2018, Nature Communications, DOI 10.1038/s41467-018-07307-6, PMID 30451828.
- GEO: GSE126398, GSE126400, GSE79699, GSE81815, GSE126401, GSE110436, GSE126406, GSE80383.
