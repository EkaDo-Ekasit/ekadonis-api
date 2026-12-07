# ISL1 raw-read peak recomputation — RUN024

**Project:** NEBULA N-001 / ARAYA Time-Cell  
**Branch:** `n001-bridge-live` only; never write to `main`  
**Spec:** `NO_VERSION`  
**Mode:** reproducible computational research only  
**Coordinate system:** GRCm39 primary assembly, GENCODE mouse M36  
**Causality:** `NOT_ESTABLISHED`

## Objective

Recompute ISL1 ChIP-seq peak coordinates from public raw SRA reads, retaining embryonic and in-vitro cardiac-progenitor datasets as separate biological contexts.

### Dataset groups
- Embryonic ISL1 ChIP: GSE126398 — GSM3597759 (IP) and GSM3597760 (input); E8.25–E9.0 anterior embryos. One IP + one input: descriptive peak discovery only.
- Day-5 cardiac progenitor ISL1 ChIP: GSE126400 — GSM3597784 and GSM3597785 (two IP replicates), GSM3597783 (input). Analyze each IP against the same input; create a replicate-supported overlap set. This is an in-vitro CPC context, not embryonic tissue.

## Recomputed outputs

The workflow downloads raw reads from SRA, resolves SRR accessions from GSM metadata, performs FASTQ QC, aligns against GRCm39, removes duplicate alignments, and calls peaks with MACS3. It emits:
- raw-read/SRR provenance and SHA-256 manifest
- per-sample FASTQ QC reports
- per-sample BAM alignment statistics
- MACS3 narrowPeak and summit files
- embryonic peak set (descriptive, n=1 IP)
- each Day-5 CPC replicate peak set and a replicate-overlap consensus
- GRCm39 nearest-TSS annotations labelled as proximity-only
- embryo-vs-CPC overlap table, without merging the two biological contexts

All coordinates are 0-based half-open BED/narrowPeak intervals on GRCm39. No mm9 coordinate is silently reused or converted.

## Published locus evidence registry\n\nSee `PUBLISHED_EVIDENCE_MATRIX_RUN024.tsv` for a source-separated evidence matrix covering MYOCD, MEF2C, HAND2, FGF10, TBX3, GATA6, SMARCD3, TBX20, MYL4, TTN and the context-specific TBX5 HOLD. Every row retains `NOT_ESTABLISHED` or `HOLD_CONTEXT_SPECIFIC`; published gene-level/locus-level evidence is not silently promoted to RUN024 peak coordinates or causal regulation.\n\n## Interpretation contract

1. A ChIP peak supports ISL1 occupancy in the assayed material; it does not prove that the interval regulates a nearby gene.
2. Nearest-TSS is a candidate annotation only. Distal enhancer-to-gene assignment requires independent enhancer-link evidence.
3. Embryonic GSE126398 has one IP and one input; do not report replicate statistics or call its peaks statistically replicated.
4. Day-5 CPC replicates are a separate cell model; a CPC consensus peak is not evidence that the same peak is occupied in E8.25 embryos.
5. No peak is labelled as controlling MYOCD, MEF2C, FGF10, TBX3, MYL4, or any other gene without causal perturbation evidence.
6. Causality remains `NOT_ESTABLISHED`; wet-lab validation is not performed by this workflow.

## Run

Push to `n001-bridge-live` with changes under this directory or manually dispatch `.github/workflows/isl1-raw-peak-run024.yml`. The workflow uploads artifact `isl1-raw-peak-run024-results`. Review `run_manifest.json`, SRR mapping, QC, alignment metrics, MACS3 logs and BED/narrowPeak outputs before interpreting coordinates.

## Published sources

- Cordero et al. 2019, *Cell Research*, “Pioneering function of Isl1 in the epigenetic control of cardiomyocyte cell fate”, DOI: 10.1038/s41422-019-0168-1; GEO GSE126398, GSE126400, GSE110436, GSE126406.
- Jia et al. 2018, *Nature Communications*, “Single cell RNA-seq and ATAC-seq analysis of cardiac progenitor cell transition states and lineage settlement”, DOI: 10.1038/s41467-018-07307-6; PRJEB23303.
- Wang et al. 2016, *Nucleic Acids Research*, “ISL1 and JMJD3 synergistically control cardiac differentiation of embryonic stem cells”, DOI: 10.1093/nar/gkw301; GSE79699/GSE79701.
- 2023, *Stem Cell Reports*, “The multi-lineage transcription factor ISL1 controls cardiomyocyte cell fate through interaction with NKX2.5”, DOI: 10.1016/j.stemcr.2023.09.014.

## Data Symphony / Time-Cell

`T0_SOURCE_AUDIT -> T1_GSM_TO_SRR -> T2_FASTQ_QC -> T3_GRCm39_ALIGNMENT -> T4_DUPLICATE_FILTER -> T5_MACS3_PEAK_CALL -> T6_REPLICATE_OVERLAP -> T7_TSS_PROXIMITY_ANNOTATION -> T8_ARTIFACT_QA -> T9_CAUSALITY_HOLD`

This is a reproducible provenance sequence, not a live autonomous biological signal or a claim of continuous data flow.
