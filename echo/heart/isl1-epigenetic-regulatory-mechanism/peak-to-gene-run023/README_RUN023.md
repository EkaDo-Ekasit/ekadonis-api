# ISL1 peak-to-cardiac-target candidate atlas — RUN023

**Project:** NEBULA N-001 / ARAYA Time-Cell  
**Branch:** `n001-bridge-live` (no writes to `main`)  
**Spec:** `NO_VERSION`  
**Mode:** literature synthesis + reproducible candidate mapping; research-only

## Purpose

Identify *candidate* ISL1-bound regulatory intervals and possible cardiac target genes without claiming that a peak controls a gene unless causal enhancer-to-gene evidence exists. The atlas keeps three evidence layers separate:

1. **Published locus/gene evidence** — gene names reported in peer-reviewed ISL1 ChIP/ChIP-seq or ISL1/JMJD3 studies.
2. **E8.25–E9 embryonic peak evidence** — coordinates called from the GSE126398 embryonic ISL1 IP (one IP and one input; descriptive occupancy only).
3. **E8.75 functional concordance** — overlap with FDR-significant GSE110436 ATAC intervals and independent GSE126406 RNA-seq DE results. ATAC and RNA are distinct specimen sets, not paired embryos.

## Publicly reported candidates

- **MYOCD, MEF2C:** ISL1/JMJD3-associated H3K27me3 regulation at enhancers; key cardiac differentiation targets.
- **FGF10, TBX3:** distal ISL1 ChIP-seq binding reported in differentiating mouse ESC embryoid bodies.
- **GATA6, SMARCD3, TBX20:** additional ISL1-bound candidate loci reported in the same study.
- **MYL4:** ISL1 occupancy at a cardiac-progenitor-specific locus in human iPSC-derived CPs.
- **TTN:** selected Ttn promoter probe used in in-vitro nucleosomal DNA binding assay; this is biochemical locus support, not a called embryonic ChIP peak.
- **TBX5:** ISL1 binding increases after NKX2.5 loss; perturbation-specific ectopic redistribution, not a WT target assertion.

The exact genomic coordinates for each E8.25–E9 embryonic ISL1 peak are intentionally **not invented**. GSE126398 lists one embryonic IP (GSM3597759) and one input (GSM3597760), raw SRA data and a supplementary TAR containing processed BW/TXT files. Cordero et al. mapped ChIP reads to mm9. The RUN022 pipeline independently calls peaks from raw reads against GRCm39; use those actual peak coordinates for this atlas after the run completes.

## RUN022 integration contract

After RUN022 has generated:
- `results/isl1_run022/ISL1_ChIP_x_ATAC_Isl1KO_FDR05.tsv`
- `results/isl1_run022/ISL1_ATAC_Isl1KO_nearest_TSS.tsv`
- `results/isl1_run022/results/RNA_Isl1KO_vs_WT.csv`

run:

```bash
python echo/heart/isl1-epigenetic-regulatory-mechanism/peak-to-gene-run023/build_peak_target_atlas.py results/isl1_run022
```

The builder emits `results/isl1_run022/results/ISL1_PEAK_TO_CARDIAC_TARGET_ATLAS_RUN023.tsv` with actual ChIP peak coordinates, overlapping differential ATAC interval, nearest-TSS assignment, independent RNA statistics, literature evidence and evidence tier.

## Ranking logic

- **Tier 1 candidate:** embryonic ISL1 ChIP peak overlaps an FDR<0.05 differential ATAC interval, is assigned to a cardiac-relevant gene, and that gene is FDR<0.05 in the independent E8.75 RNA contrast. Still not causal.
- **Tier 2 candidate:** ChIP/ATAC overlap plus a plausible cardiac gene assignment, but no significant independent RNA evidence.
- **Tier 3 literature-only:** published ISL1 gene/locus evidence but no matching RUN022 coordinate-level result.
- **HOLD:** context-specific or perturbation-only observation (e.g. TBX5 occupancy gained only after NKX2.5 loss).

A peak within 2 kb of a TSS is promoter-proximal. A distal nearest-TSS relationship is proximity-only. No nearest-TSS or distance threshold establishes enhancer-target regulation. To say “controls”, require enhancer perturbation/CRISPRi, reporter validation, chromatin contact or equivalent causal evidence.

## Key published sources

- Cordero et al. 2019, *Cell Research*, “Pioneering function of Isl1 in the epigenetic control of cardiomyocyte cell fate”, DOI: 10.1038/s41422-019-0168-1; GSE126398 (embryonic ChIP), GSE126400 (Day-5 CPC ChIP), GSE110436 (E8.75 ATAC), GSE126406 (E8.75 RNA).
- Wang et al. 2016, *Nucleic Acids Research*, “ISL1 and JMJD3 synergistically control cardiac differentiation of embryonic stem cells”, DOI: 10.1093/nar/gkw301; GSE79699 / GSE79701. Reports ISL1 binding at MYOCD, FGF10, TBX3 and candidate loci GATA6, SMARCD3, TBX20; reports 472 potential direct targets from ChIP/RNA intersection.
- 2023, *Stem Cell Reports*, “The multi-lineage transcription factor ISL1 controls cardiomyocyte cell fate through interaction with NKX2.5”, DOI: 10.1016/j.stemcr.2023.09.014. Reports lineage-specific ISL1 occupancy, CP-specific MYL4 locus and extensive NKX2.5/GATA co-occupancy.

## Limitations

- Embryonic GSE126398 has one IP and one input; no replicate-based ChIP differential statistics.
- E8.75 ATAC and RNA are independent cohorts; cross-study association only.
- Published ESC-derived CPC and human iPSC-derived CP peaks are not interchangeable with embryonic mouse peaks.
- The original Cordero ChIP coordinates are mm9; RUN022 uses GRCm39. Never compare coordinates without validated liftOver.
- Candidate peak-to-gene links are not proof of regulatory control.
- No wet-lab validation or clinical inference.

## Data Symphony / Time-Cell

`T0_PUBLIC_LITERATURE -> T1_GEO_SOURCE_AUDIT -> T2_EMBRYO_CHIP_PEAKS -> T3_GRCm39_COORDINATES -> T4_E8.75_ATAC_DA -> T5_E8.75_RNA_DE -> T6_PEAK_ATAC_RNA_JOIN -> T7_CANDIDATE_TIERING -> T8_CAUSAL_VALIDATION_HOLD`

This is a provenance workflow, not an autonomous live data stream.
