<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.577947+07:00; TIMEZONE=Asia/Bangkok -->
# HEART-RESEARCH-UPDATE-001

Status: public-source reconnaissance; no expression matrix has been downloaded or queried in this update.
Project: NEBULA_N-001
Room: echo/heart/
Branch: n001-bridge-live
Date: 2026-12-07

## Research question
Trace mesoderm -> LPM/sLPM -> FHF/aSHF/pSHF/JCF -> cardiac progenitors -> differentiated cardiac cells across lineage, transcriptome, developmental time, and tissue space.

## Verified source inventory

### MELA — Mouse Embryonic Lineage Atlas
Official MELA download page states:
- Per-embryo H5TD archives contain gene-expression counts, cell metadata, and lineage trees.
- Embryos cover E7.5 to E10.0, with H5TD files for E7.5 (R1-R3), E8.0 (R1-R3), E8.5 (R1-R3), E9.0 (R1-R3), E9.5 (R1-R3), and E10.0 (R1).
- Combined tables include per-cell metadata, lineage characters, per-cell spatial scores, UMAP, and scVI.
- Supplementary Table S2 = cell subtypes with markers and rationale.
- Supplementary Table S3 = E9.5 pairwise lineage-linkage values with annotation.
- Supplementary Table S4 = E9.5 fate-restricted clade statistics.
- Important interpretation correction: S2/S3/S4 are supplementary table labels, not three developmental timepoints. S3/S4 are specifically E9.5 analyses; do not treat them as a continuous E7.5-E10.0 time series.

Source: https://mela.wi.mit.edu/download/
Paper: Colgan et al., Cell (2026), doi:10.1016/j.cell.2026.09.050
Paper/data landing page: https://mela.wi.mit.edu/

### HESTA — human spatial transcriptomics
The HESTA atlas paper reports 77 sagittal sections from 13 human embryos, Carnegie stages CS12-CS23, with Stereo-seq spatial transcriptomics integrated with single-nucleus RNA-seq; 50 organs and 198 substructures are described.
Processed Stereo-seq data are deposited in GEO GSE326326 and CNGB/CNSA STT0000025. Processed snRNA-seq data are in GEO GSE325829.
Source: https://www.nature.com/articles/s41586-026-10545-0
GEO series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326
HESTA download portal: https://db.cngb.org/hesta/download/

GEO sample metadata independently inspected:
- GSM9629291: human male, CS12-13, Embryo1 Section2; HESTA.h5ad supplementary file listed as 199.0 MB.
- GSM9629318: human, CS14-15, Embryo3 Section3; HESTA.h5ad listed as 959.6 MB.
- GSM9629326: human male, CS17, Embryo1 Section6; HESTA.h5ad listed as 1.8 GB.
These are example stage-specific samples, not a complete cohort. GEO sample pages state HESTA.h5ad includes raw and normalized counts, and GEF includes raw counts. The GSE series page notes raw data are not provided there due to privacy; processed data are available.

Sample metadata sources:
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629291
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629318
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629326

## GATA6 analysis status
- No HESTA H5AD file was downloaded in this update.
- No GATA6 counts, normalized expression, spatial bins, or statistical summaries were queried.
- Therefore no claim about GATA6 enrichment, cell-type specificity, or stage dynamics is made.
- The first pilot remains CS12-13, followed by CS14-15 and CS17.
- Analyze GATA6 gene symbol separately from GATA6-AS1; do not conflate the coding transcription factor with the antisense lncRNA.
- Spatial expression/co-localization does not establish lineage ancestry.

## Evidence architecture
Keep species and evidence modalities separate:
1. Mouse MELA: heritable lineage marks + cell identity/transcriptome + fate restriction/linkage.
2. Human HESTA: spatially resolved transcriptome + sample/stage/tissue context.
3. Cross-species comparison: only after separate species-specific summaries; describe conserved expression patterns as correspondence, not direct lineage equivalence.

## Next executable analysis
1. Download MELA Table S2, S3, S4 and relevant per-cell metadata/lineage/spatial tables; identify exact heart, mesoderm, LPM/sLPM, and cardiac progenitor subtype labels before filtering.
2. Retrieve original S3/S4 files and document their E9.5 scope and limitations.
3. For HESTA, choose the CS12-13, CS14-15, and CS17 H5AD samples and verify the exact sample/section list and spatial-bin annotation.
4. Query GATA6 counts in cardiac, mesenchymal, splanchnic mesoderm, pharyngeal/arch, and neighboring tissues as supported by annotation; retain raw counts, normalized values, detection fraction, bin counts, and sample-level provenance.
5. Compare stages descriptively first; do not infer lineage or causal regulation from spatial expression alone.

## Integrity
- Append-only; prior records unchanged.
- Source metadata verified from public pages; actual matrices not yet analyzed.
- Missing payloads and unresolved mappings remain HOLD.


## Time-Cell research append — G01-TC-015 / RUN015

New append-only record: [ISL1_CHROMATIN_REMODELING_CARDIAC_FATE_RUN015_2026-12-08.md](https://github.com/EkaDo-Ekasit/ekadonis-api/blob/n001-bridge-live/echo/heart/ISL1_CHROMATIN_REMODELING_CARDIAC_FATE_RUN015_2026-12-08.md).

Scope: Isl1 pioneer-factor evidence, nucleosomal Ttn EMSA, Brg1/Smarca4–Baf60c/Smarcd3 SWI/SNF cooperation, temporal chromatin priming, Isl1–Nkx2-5/Fgf10 enhancer regulation, and translational evidence boundaries. The record distinguishes independently reviewed public sources from user-provided synthesis; it does not claim a 36-source bibliography was verified.


## Echo Symphony append — G01-TC-016 / RUN016

- Research reconciliation: [ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md](https://github.com/EkaDo-Ekasit/ekadonis-api/blob/n001-bridge-live/echo/heart/ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md)
- Scope: external primary literature/PubMed/PMC/NCBI GEO review plus internal repository tree and heart-room records.
- 18 source records/endpoints reviewed (not 18 independent papers); 36 remains user-reported and the full bibliography is still outstanding.
- Critical correction: GSE126398 = embryo Isl1 ChIP-seq; GSE126400 = CPC Isl1 ChIP-seq; CPC ATAC = GSE81815; embryo ATAC = GSE110436.
- Mechanism correction: Baf60c is not required for the Isl1–Brg1 association in the reported co-IP experiment.
- Evidence state: RESEARCH_ONLY; no raw data reanalysis, code execution, clinical validation, workflow activation, or live synchronization claimed.


## Echo Symphony append — G01-TC-016 / RUN016

- Research record: [ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md](https://github.com/EkaDo-Ekasit/ekadonis-api/blob/n001-bridge-live/echo/heart/ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md)
- External primary literature/PubMed/PMC/NCBI GEO review plus internal GitHub tree and heart-room review.
- 18 source records/endpoints reviewed (not 18 independent papers); 36 remains user-reported; full list pending.
- GEO correction: GSE126398=embryo Isl1 ChIP-seq; GSE126400=CPC Isl1 ChIP-seq; CPC ATAC=GSE81815; embryo ATAC=GSE110436.
- Baf60c is not required for Isl1–Brg1 association in the reported co-IP experiment.
- RESEARCH_ONLY; no raw-data reanalysis, execution, clinical validation, workflow activation, or live sync claimed.


## Echo Symphony append — G01-TC-017 / RUN017

- Research record: [CARDIAC_REGULATORY_NETWORK_ISL1_NKX2_5_GATA4_BAF_RUN017_2026-12-09.md](CARDIAC_REGULATORY_NETWORK_ISL1_NKX2_5_GATA4_BAF_RUN017_2026-12-09.md)
- System upgrade receipt: [HEART_ROOM_SYSTEM_UPGRADE_G01_TC_017_2026-12-09.md](HEART_ROOM_SYSTEM_UPGRADE_G01_TC_017_2026-12-09.md)
- External review: Cordero et al. 2019; Lickert et al. 2004; He et al. 2011; Watanabe et al. 2012; Maven et al. 2023.
- New evidence ontology distinguishes protein interaction, DNA occupancy, co-occupancy, accessibility, enhancer function, RNA expression, perturbation and lineage/fate.
- ISL1/NKX2.5/GATA4 co-occupancy is context-dependent; locus-specific motif competition at Fgf10 is retained as a separate finding.
- BAF60C is not labeled the obligatory physical bridge for ISL1–BRG1 association.
- No raw sequencing reanalysis, experiments, clinical validation, workflow activation or live synchronization claimed.


## Echo Symphony research append — G01-TC-018 / RUN018

- Research record: [CARDIOGENESIS_GENOME_TRACE_RUN018_2026-12-09.md](CARDIOGENESIS_GENOME_TRACE_RUN018_2026-12-09.md)
- System upgrade receipt: [HEART_ROOM_SYSTEM_UPGRADE_G01_TC_018_2026-12-09.md](HEART_ROOM_SYSTEM_UPGRADE_G01_TC_018_2026-12-09.md)
- Scope: staged gene-regulatory trace from gastrulation through differentiated cardiac lineages; lineage ancestry separated from cell state/pseudotime.
- New resources reconciled: MELA lineage atlas (mouse E7.5–E10.0) and Lázár et al. human spatial atlas (PCW5.5–14).
- No gene-expression matrix was downloaded or analyzed in this run; no expression trend or causal edge is asserted.


## Echo Symphony research append — G01-TC-019 / RUN019

- Research record: [CARDIAC_CROSSLINKED_GENOME_REGULOME_ATP_NETWORK_RUN019_2026-12-09.md](CARDIAC_CROSSLINKED_GENOME_REGULOME_ATP_NETWORK_RUN019_2026-12-09.md)
- System upgrade receipt: [HEART_ROOM_SYSTEM_UPGRADE_G01_TC_019_2026-12-09.md](HEART_ROOM_SYSTEM_UPGRADE_G01_TC_019_2026-12-09.md)
- New cross-links: cardiac TF kernel ↔ cis-regulatory enhancers ↔ structural/electrical genes; PPARGC1A/ESRRA/NRF1-associated mitochondrial programs ↔ oxidative metabolism/ATP supply ↔ sarcomere and excitation–contraction function.
- Stage/model boundaries retained; stem-cell metabolic maturation results are not assumed to be universal embryonic rules.
- ATP simulation variables remain separate from measured ATP concentration/flux.


## Echo Symphony research append — G01-TC-020 / RUN020

- System map: [CARDIOGENESIS_SYSTEM_MAP_RUN020_2026-12-09.mmd](CARDIOGENESIS_SYSTEM_MAP_RUN020_2026-12-09.mmd)
- Research ledger: [CARDIOGENESIS_SYSTEM_MAP_RESEARCH_RUN020_2026-12-09.md](CARDIOGENESIS_SYSTEM_MAP_RESEARCH_RUN020_2026-12-09.md)
- System upgrade: [HEART_ROOM_SYSTEM_UPGRADE_G01_TC_020_2026-12-09.md](HEART_ROOM_SYSTEM_UPGRADE_G01_TC_020_2026-12-09.md)
- Adds 2026 fetal multiomic, ventricular spatial, noncoding-variant and postnatal functional-genomics evidence with model/stage boundaries.
- Map is a research navigation model, not a validated causal graph; raw datasets were not downloaded or analyzed.


## Echo Symphony research append — G01-TC-021 / RUN021

- Expanded research atlas: [CARDIOGENESIS_EXPANDED_RESEARCH_ATLAS_RUN021_2026-12-09.md](CARDIOGENESIS_EXPANDED_RESEARCH_ATLAS_RUN021_2026-12-09.md)
- System upgrade: [HEART_ROOM_SYSTEM_UPGRADE_G01_TC_021_2026-12-09.md](HEART_ROOM_SYSTEM_UPGRADE_G01_TC_021_2026-12-09.md)
- Expanded from four starter gene clusters to 14 research modules; added 2026 CS12 spatial transcriptome/metabolome, human fetal multiomic niche atlas and time-resolved 400-gene CRISPR cardioid screen.
- Stage, species, spatial niche, lineage ancestry and perturbation evidence remain distinct.


## Whole-organism Symphony Audit — G01-TC-023 / RUN023

- Audit: [ORGAN_SYSTEM_SYMPHONY_AUDIT_RUN023_2026-12-09.md](ORGAN_SYSTEM_SYMPHONY_AUDIT_RUN023_2026-12-09.md)
- Map: [ORGAN_SYSTEM_SYMPHONY_MAP_RUN023_2026-12-09.mmd](ORGAN_SYSTEM_SYMPHONY_MAP_RUN023_2026-12-09.mmd)
- System upgrade: [HEART_ROOM_SYSTEM_UPGRADE_G01_TC_023_2026-12-09.md](HEART_ROOM_SYSTEM_UPGRADE_G01_TC_023_2026-12-09.md)
- Adds organ-level feedback loops, mitochondrial ATP/ion coupling and whole-body physiological context.
- Audit findings are reconciliation/HOLD items, not authorization to rewrite canonical edges.


## Whole-organism Symphony Audit — G01-TC-023 / RUN023

- Audit: [ORGAN_SYSTEM_SYMPHONY_AUDIT_RUN023_2026-12-09.md](ORGAN_SYSTEM_SYMPHONY_AUDIT_RUN023_2026-12-09.md)
- Map: [ORGAN_SYSTEM_SYMPHONY_MAP_RUN023_2026-12-09.mmd](ORGAN_SYSTEM_SYMPHONY_MAP_RUN023_2026-12-09.mmd)
- System upgrade: [HEART_ROOM_SYSTEM_UPGRADE_G01_TC_023_2026-12-09.md](HEART_ROOM_SYSTEM_UPGRADE_G01_TC_023_2026-12-09.md)
- Adds organ-level feedback loops, mitochondrial ATP/ion coupling and whole-body physiological context.
- Audit findings are reconciliation/HOLD items, not authorization to rewrite canonical edges.
