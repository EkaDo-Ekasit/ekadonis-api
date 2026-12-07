# ISL1 E8.75 raw-read reanalysis — RUN022

**Project:** NEBULA N-001 / ARAYA Time-Cell  
**Branch:** `n001-bridge-live` (never writes to `main`)  
**Spec:** `NO_VERSION`  
**Mode:** reproducible computational research; no wet-lab or clinical claim  
**Reference:** GRCm39 / GENCODE mouse M36 for ATAC, ChIP and splice-aware RNA genomic alignment plus gene annotation.

## Scope

This workflow is designed to retrieve the public SRA raw reads for:
- E8.75 ATAC: GSE110436 (WT n=3, Isl1-KO n=3, Brg1 conditional KO n=3).
- E8.75 RNA: GSE126406 (WT n=4, Isl1-KO n=4).
- Embryonic ISL1 ChIP: GSE126398 (one IP, one input; descriptive peak discovery only).

It also attempts to retain GEO processed supplementary tracks/tables for comparison. It does not treat published differential tables as newly calculated results.

## Processing path

1. Resolve each GEO GSM to SRA SRR run accessions through NCBI Entrez; fail closed if no run can be resolved.
2. Download raw reads with SRA Toolkit, trim/QC with fastp.
3. Align ATAC and ChIP reads with Bowtie2 and splice-aware RNA reads with HISAT2, all against the same GRCm39 primary assembly; sort/filter with SAMtools.
4. Call ATAC peaks with MACS3, merge a common peak universe, and count paired fragments over the same intervals with featureCounts.
5. Count RNA exon fragments at gene level with featureCounts using the GENCODE M36 GRCm39 annotation.
6. Run DESeq2 separately for ATAC (WT vs Isl1-KO; WT vs Brg1-KO) and RNA (WT vs Isl1-KO).
7. Intersect embryonic ISL1 ChIP peaks with FDR-significant ATAC intervals, then assign nearest gene TSS as a *candidate* link and join the independent RNA result.
8. Preserve all outputs as a GitHub Actions artifact; do not commit large FASTQ/BAM/bigWig data to the repository.

## Critical interpretation limits

- GSE110436 and GSE126406 are distinct sample sets. Same developmental stage does not make them matched specimens; the integration is cross-study at genomic locus/gene level.
- GSE126398 lists one embryonic IP and one input. Its peak list is descriptive and lacks replicate-based occupancy statistics.
- A peak within 2 kb of a TSS is labelled promoter-proximal. A distal nearest-TSS link is labelled proximity-only; it is not proof of enhancer-to-gene regulation.
- ChIP/ATAC/RNA are cross-sectional. They cannot determine whether accessibility changes precede transcription.
- Genome build is intentionally changed from the historical mm9 alignment to GRCm39 for this reanalysis. Results must not be numerically equated to published mm9 peaks without a documented coordinate conversion.
- Tissue is bulk pharyngeal mesoderm + heart context; cell-composition changes can contribute to apparent differential signals.

## Run

The dedicated workflow runs on scoped changes to RUN022 pipeline files on `n001-bridge-live` and also defines a manual dispatch entry. It is resource-intensive; raw FASTQs are temporary runner inputs and are not committed to the repository.

The workflow writes to `results/isl1_run022/` and uploads an artifact named `isl1-e875-run022-results`. Check `run_manifest.json`, fastp reports, BAM/peak outputs, DESeq2 CSVs and candidate-link tables before interpreting any finding.

## Current execution status

Latest GitHub Actions run: `47926854046` (queued at the time of this update). No raw reads have yet been processed and no differential results are available at this point. Promote DA, DE or target-gene tables to findings only after a successful run and artifact inspection.

## Public sources

- GSE110436 ATAC: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110436
- GSE126406 RNA: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126406
- GSE126398 embryonic ISL1 ChIP: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126398
- Cordero et al. 2019: https://doi.org/10.1038/s41422-019-0168-1
- Jia et al. 2018: https://doi.org/10.1038/s41467-018-07307-6
- GENCODE mouse M36: https://www.gencodegenes.org/mouse/
- SRA download guide: https://www.ncbi.nlm.nih.gov/sra/docs/sradownload/

## Data Symphony / Time-Cell

`T0_SOURCE_RESOLUTION -> T1_RAW_READ_QC -> T2_GRCm39_ALIGNMENT -> T3_ATAC_PEAK_UNIVERSE -> T4_DESEQ2_DA -> T5_HISAT2_FEATURECOUNTS_DESEQ2_DE -> T6_ISL1_CHIP_OVERLAP -> T7_NEAREST_TSS_CANDIDATES -> T8_ARTIFACT_QA`

This is a static provenance sequence. It does not imply an autonomous live data stream or biological signalling.
