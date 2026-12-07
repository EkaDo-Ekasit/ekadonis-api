# ISL1 GEO Integration & Temporal Test — RUN021

- PROJECT: NEBULA N-001 / ARAYA_TIMECELL_WORKSTATION
- TIME_CELL_EVENT: G01-TC-021
- TIME_CELL_SEQUENCE: RUN021
- CELL_ID: ARAYA-TC-000021
- PARENT_CELL: ARAYA-TC-000020
- SPEC_VERSION: NO_VERSION
- DATE: 2026-12-08
- BRANCH: n001-bridge-live
- MODE: PUBLIC_RESEARCH_REVIEW; GEO_METADATA_AUDIT; DATA_SYMPHONY; SIMULATION_ONLY
- STATUS: DATASET_MAP_RECONCILED; PUBLISHED_RESULTS_SYNTHESIZED; TEMPORAL_LIMIT_IDENTIFIED
- GOVERNANCE: ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; USER_PROVIDED != VERIFIED

## 1. Main finding

Public datasets support a cross-study integration of ISL1 occupancy (ChIP-seq), chromatin accessibility (ATAC-seq), and transcriptional response (RNA-seq). Published perturbation results support reduced accessibility at ISL1-associated regions after Isl1 or Brg1 loss. RNA-seq at a similar embryonic stage shows transcriptional consequences of Isl1 loss.

However, the accessible public records are not a longitudinal, same-cell time course. The datasets are separate experiments, and the ChIP, ATAC and RNA samples are not all the same biological specimens. Therefore, these data do not establish that accessibility changes occur before transcriptional changes. They support a mechanistic model in which ISL1-associated accessibility is required/permissive for cardiac gene programmes, but temporal precedence remains unproven.

## 2. Dataset map and compatibility audit

### A. E8.75 embryo perturbation layer — strongest cross-assay comparison

**ATAC-seq: GSE110436**
- Model: Mus musculus, E8.75 (6 somites), dissected pharyngeal mesoderm and hearts.
- WT: GSM2991263, GSM2991264, GSM2991265 (n=3).
- Isl1 knockout: GSM2991266, GSM2991267, GSM2991268 (n=3).
- Brg1 conditional knockout: GSM2991260, GSM2991261, GSM2991262 (n=3).
- Genome build: mm9.
- Processed signal: bigWig tracks; raw reads in SRA.
- BioProject: PRJNA433713.
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110436
- Representative GSM: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM2991268

**RNA-seq: GSE126406**
- Model: E8.75 embryo, Isl1-KO versus WT.
- Isl1-KO: GSM3597834–GSM3597837 (n=4).
- WT: GSM3597838–GSM3597841 (n=4).
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126406
- BioProject: PRJNA521785.
- Processed tracks and differential transcript table are listed on GEO.

**Compatibility verdict:** Same organism, same developmental window and related dissected embryonic tissue context, but separate assay series and sample sets. Suitable for a cross-study, gene/locus-level integration after reprocessing on a common reference; not a matched-sample or longitudinal design. Stage and tissue composition must be modelled as limitations.

### B. ISL1 occupancy layer

**Embryonic ChIP-seq: GSE126398**
- GSM3597759: E8.25–E9.0 Isl1 IP.
- GSM3597760: input.
- Overall design: anterior embryo; one IP and one input sample listed.
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126398
- Caution: limited biological replication in the listed ChIP series.

**ESC-derived cardiac progenitor ChIP-seq: GSE126400**
- GSM3597783: Day-5 CPC input.
- GSM3597784 and GSM3597785: Isl1 IP replicates (n=2).
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- Model differs from E8.75 embryo; use as a separate model layer, not as a direct replicate of embryo ChIP.

### C. CPC ATAC and RNA layer — metadata caveat

**CPC ATAC-seq: GSE81815**
- GSM2176273 and GSM2176274: Day-5 CPC ATAC replicates.
- The listed processed track is named GSE81815_Day5_CPC_Isl1_control_ATAC_Seq_merge.bw.
- Series-level overall design says control and Isl1 knockdown, but the currently visible sample listing contains two generic Day-5 CPC ATAC samples and the named processed track is explicitly control.
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
- Audit status: CONTROL_BASELINE_ONLY_UNTIL_SAMPLE_METADATA_RESOLVED. Do not silently label these two samples as Isl1 knockdown.

**CPC RNA-seq: GSE126401**
- Control: GSM3597786, GSM3597787 (n=2).
- Isl1 knockdown: GSM3597788, GSM3597789 (n=2).
- GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126401
- Can test transcriptional response in the Day-5 CPC model, but should not be directly paired to GSE81815 perturbation ATAC until missing/ambiguous ATAC group metadata are resolved.

## 3. Published perturbation findings that can be stated now

### Cordero et al. 2019
DOI: https://doi.org/10.1038/s41422-019-0168-1
Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC6796926/

- ATAC-seq at E8.75 (6 somites) compared WT, Isl1−/− and Isl1-Cre/Brg1 conditional mutant embryos.
- The authors report significant reduction of accessibility at Isl1-associated ATAC peaks after loss of Isl1 and after Brg1 loss.
- ATAC-only regions not bound by Isl1 were not similarly affected.
- The reported effect was present at Isl1-associated regions with and without GATA4 co-binding.
- The study reports 569 differentially expressed genes in E8.75 Isl1 knockout embryos using its stated fold-change and p-value criteria.
- This is published-result synthesis, not an independent re-computation of the deposited raw reads.

### Jia et al. 2018
DOI: https://doi.org/10.1038/s41467-018-07307-6
Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC6242939/
Public project: https://www.ebi.ac.uk/ena/browser/view/PRJEB23303
Code and supplementary analysis repository: https://github.com/loosolab/cardiac-progenitors

- Native mouse CPCs were profiled across E7.5–E9.5 using scRNA-seq and ATAC-seq, with bulk and single-cell chromatin accessibility datasets and Isl1 perturbation comparisons.
- The study reports 126 elements more accessible after Isl1 inactivation and 636 elements more accessible in the Isl1+/CD31+ CPC endothelial-trajectory population, paired with corresponding gene expression.
- Promoters gaining accessibility showed average upregulation, while loci losing accessibility showed average downregulation; the reported comparison had p<0.001.
- This supports an association between accessibility and nearby transcription during lineage transition. It is not proof that accessibility preceded transcription in time.
- The study reports separate RNA and ATAC profiling across developmental stages; do not describe it as a longitudinal measurement of the same cell.

## 4. Integration logic and answer to the temporal question

The appropriate cross-assay integration is:

1. Use ISL1 ChIP peaks to define ISL1-bound candidate regulatory regions.
2. Intersect those regions with ATAC peaks or differential-accessibility regions from WT versus Isl1-KO and WT versus Brg1-KO E8.75 embryos.
3. Link promoter-proximal peaks to genes directly; link distal peaks using enhancer-to-gene evidence rather than nearest-gene assignment alone.
4. Intersect candidate target genes with E8.75 RNA-seq differential expression and separately with Day-5 CPC RNA-seq.
5. Stratify loci by ISL1-only, ISL1+GATA4, and ISL1+BRG1/SWI-SNF context where matched occupancy data permit.
6. Control for genome build, peak-calling thresholds, developmental stage, tissue mixture, replicate structure, library depth, and genotype.

**Current answer:**
- Does Isl1 loss associate with lower accessibility at ISL1-bound regions? YES, supported by the published E8.75 ATAC perturbation results.
- Does Isl1 loss associate with RNA changes in cardiac-development genes? YES, supported by the published E8.75 RNA-seq and CPC RNA-seq results.
- Do the public datasets establish that accessibility changes precede gene-expression changes? NO. They are cross-sectional snapshots and are not a time-resolved same-sample assay.
- Is the mechanistic ordering plausible? YES: ISL1-associated chromatin remodelling can be permissive/upstream, but the current datasets do not identify the time lag or prove strict temporal precedence.

## 5. What is required to test precedence

A decisive experiment would use acute, inducible ISL1 depletion (or a rapid degron) in a defined cardiac-progenitor population, with matched aliquots collected at baseline and several early/late intervals (for example 0, 2, 6, 12 and 24 hours). At each interval, collect ATAC-seq and RNA-seq from the same culture/biological replicate; ideally use single-cell multiome or paired aliquots with cell-state composition tracked. Include rescue and BRG1 perturbation controls.

Pre-specified temporal test:
- First significant change in accessibility at ISL1-bound cardiac enhancers.
- First significant change in nascent RNA / transcription at linked target genes.
- Compare onset intervals with replicate-aware uncertainty.
- Require accessibility onset to precede transcription onset consistently across independent replicates and loci before claiming temporal precedence.

Even this would establish ordering only for tested loci and model conditions, not all ISL1 targets or permanent memory.

## 6. Quality and reproducibility limits

- GSE110436 and GSE126406 are same developmental window, not same specimens; bulk tissue cell composition can confound both assays.
- GSE126398 has one listed Isl1 IP and one input; interpret binding map with replication caution.
- GSE126400 has two CPC IP replicates but is an ESC-derived model.
- GSE81815 sample-level perturbation labels need resolution before claiming a matched control-versus-knockdown ATAC contrast.
- mm9 is the published alignment build for the E8.75 ATAC data. Any integration with modern mm10/mm39 annotations requires a documented liftOver and coordinate validation.
- Peak overlap alone does not establish enhancer-to-gene regulation.
- No raw reads, bigWig tracks, peak tables or transcript count tables were downloaded and computationally reanalysed in this RUN021 operation. This report is a public metadata audit and synthesis of published analysis.

## 7. Data Symphony / Time-Cell log

T0 GEO_SAMPLE_AUDIT
T1 ASSAY_AND_STAGE_MATCH
T2 ISL1_CHIP_TO_ATAC_CONCEPTUAL_OVERLAP
T3 ATAC_TO_RNA_PUBLISHED_RESULT_RECONCILIATION
T4 TEMPORAL_IDENTIFIABILITY_LATCH
T5 GITHUB_APPEND_AND_READBACK

This is a static research provenance log, not an autonomous biological signal, live data stream, or executed computational pipeline.

## 8. Sources

- Cordero et al. 2019, Cell Research: https://doi.org/10.1038/s41422-019-0168-1
- GSE110436: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110436
- GSE126406: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126406
- GSE126398: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126398
- GSE126400: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- GSE81815: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
- Jia et al. 2018, Nature Communications: https://doi.org/10.1038/s41467-018-07307-6
- PRJEB23303: https://www.ebi.ac.uk/ena/browser/view/PRJEB23303
- Original analysis repository: https://github.com/loosolab/cardiac-progenitors

## 9. Execution boundary

No raw-data download, read alignment, peak calling, differential accessibility re-analysis, differential expression re-analysis, enhancer-to-gene inference, or GitHub Actions run was performed. No wet-lab or clinical validation was performed. The files in RUN021 preserve the dataset audit, published-result synthesis, and reproducible next-step design only.
