# RUN027 — ISL1 coordinate diagnostics and Day5 CPC evidence links

**Branch:** n001-bridge-live (append-only; main untouched)  
**Mode:** published processed-data integration; research only  
**Reference build:** mm9

## Public data sources
- GSE126400: Day-5 mouse CPC ISL1 ChIP-seq; GSM3597783 input and GSM3597784/785 IP replicates. Published peak TXT includes chromosome, start, end, distance_to_TSS, RefSeq and SYMBOL fields.
- GSE81815: Day-5 CPC control ATAC-seq published peak BED; mm9. This is a control accessibility comparator, not an ISL1-KO differential ATAC cohort.
- GSE126401: Day-5 CPC control vs Isl1-KO RNA-seq differential-expression table; two biological replicates per group; mm9.
- GSE79699: Day-7 mESC-derived cardiac EB ISL1 ChIP; published BED retained as a separate biological context. Binary MACS XLS is explicitly held unless parsed with a suitable BIFF reader.
- GSE126398: E8.25–E9.0 anterior embryo ISL1 ChIP; one IP plus one input only. Exploratory context, not joined to Day-5 CPC.
- UCSC mm9 chromosome sizes and refGene are used for bounds and RefSeq/TSS coordinate diagnostics.

## Coordinate policy
RUN027 evaluates BED 0-based half-open and 1-based inclusive hypotheses, plus multiple plausible distance-to-TSS sign/orientation conventions. A convention is accepted only with at least 500 matched RefSeq records, at least 80% exact matches, and a unique margin over the competing convention and distance model. Otherwise the coordinate is HOLD. The output retains both coordinate-hypothesis ATAC overlap sensitivity counts; they are not definitive links while coordinate status is HOLD.

## Cross-assay interpretation
- ATAC overlap is an interval-overlap observation in the same Day-5 CPC context and mm9 build; it is not proof of enhancer function or direct regulation.
- RNA association uses the original published peak SYMBOL annotation matched to the Day-5 CPC differential RNA table. It is a source-annotated gene association, not enhancer-to-gene proof.
- GSE81815 is a control ATAC peak set, while GSE126401 contrasts control and Isl1-KO RNA. These are not a matched perturbation-level ATAC/RNA multiome.
- Day-7 EB and embryonic datasets are not joined to Day-5 CPC. These are distinct biological models, not a longitudinal series of the same cells.

## Expected Actions artifact
Artifact name: isl1-cross-context-run027

Outputs:
- DAY5_CPC_PEAK_ATAC_RNA_RUN027.tsv
- ATAC_PEAKS_GSE81815_RUN027.tsv
- RNA_DE_GSE126401_RUN027.tsv
- COORDINATE_MODEL_AUDIT_RUN027.json
- RUN027_STATUS.json
- RUN027_STATUS.txt

## Limits
No SRA/FASTQ download, alignment, duplicate processing, or new peak calling is performed. No causal peak-to-gene claim, wet-lab validation, or clinical validation is made. Missing/ambiguous source metadata remains HOLD.

## Research references
- Cordero et al. 2019, Cell Research, DOI 10.1038/s41422-019-0168-1, PMID 31024170.
- Wang et al. 2016, Nucleic Acids Research, DOI 10.1093/nar/gkw301, PMID 27105846.
- Jia et al. 2018, Nature Communications, DOI 10.1038/s41467-018-07307-6, PMID 30451828.
- GEO accessions: GSE126398, GSE126400, GSE79699, GSE81815, GSE126401, GSE110436, GSE126406, GSE80383.

