# ISL1 Published Peak Coordinate Sources — RUN025

Status: PUBLIC_COORDINATE_SOURCES_CATALOGUED; coordinate files not mirrored here; no new raw-read peak calling executed in this commit.

## Scope
This capsule records public, published ISL1 ChIP-seq peak-coordinate sources and their correct biological/genome contexts. It deliberately does not fabricate coordinate rows or describe published coordinates as newly recalculated.

## Sources
- GSE126400: Day-5 mouse cardiac progenitor ChIP-seq. GEO lists input GSM3597783 and ISL1 IP replicates GSM3597784/785, and publishes GSE126400_Day5_CPC_Isl1_peaks.txt.gz. GEO sample processing reports mm9 mapping and MACS14 peak calling; replicate overlap was assessed with bedtools. Use this as a published processed peak set, not as RUN025 raw-read output.
- GSE126398: E8.25–E9.0 anterior embryo ChIP-seq, GSM3597759 IP and GSM3597760 input. GEO reports processed supplementary archive (BW/TXT) and raw SRA. Only one IP and one input are listed; do not claim biological-replicate statistics.
- GSE79699/GSM2101276: day-7 mESC-derived cardiac progenitor/embryoid body model. GEO provides BED and MACS XLS peak files; data processing states Bowtie2 alignment to mm9 and MACS 1.4.2 peak calling. This is a distinct in-vitro model.

## Coordinate rules
1. Keep the original assembly label mm9 with all published coordinates. Never silently relabel as mm10 or GRCm39.
2. Before comparing with RUN022/RUN024 ATAC or RNA annotations, liftOver or re-align/re-call onto one common assembly and record chain-file/version, unmapped fraction, and QC. Prefer re-calling from raw reads on the common reference for definitive comparisons.
3. Nearest TSS is proximity annotation only; it does not prove enhancer-to-gene regulation.
4. Peak-to-gene causal control remains NOT_ESTABLISHED until locus perturbation (e.g. CRISPRi/deletion), expression readout, and appropriate controls demonstrate it.
5. Separate embryonic E8.25–E9.0, Day-5 CPC, and Day-7 mESC-derived EB contexts.

## Next executable raw-read workflow
Resolve SRA run accessions from each GSM/SRA record; download FASTQ; record checksums; run read QC; align to pinned mm9 reference (or a single pinned modern assembly with documented conversion); mark/remove duplicates; MACS3 callpeak with matched input; assess replicate reproducibility where replicates exist; export BED/narrowPeak with assembly, software versions, parameters, and checksums. The embryo dataset's single IP remains descriptive regardless of computational reprocessing.

## Data integrity
RAW_READS_RECOMPUTED=NO; PEAK_COORDINATE_ROWS_COMMITTED=NO; PUBLISHED_COORDINATE_FILE_LINKS=YES; GENE_CONTROL=NOT_ESTABLISHED; WET_LAB_VALIDATION=NOT_PERFORMED.

## Primary GEO records
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126398
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM2101276
