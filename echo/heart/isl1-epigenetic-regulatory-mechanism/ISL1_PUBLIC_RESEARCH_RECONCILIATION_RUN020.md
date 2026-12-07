# ISL1 Public Research Reconciliation — RUN020

- PROJECT: NEBULA N-001 / ARAYA_TIMECELL_WORKSTATION
- TIME_CELL_EVENT: G01-TC-020
- TIME_CELL_SEQUENCE: RUN020
- CELL_ID: ARAYA-TC-000020
- PARENT_CELL: ARAYA-TC-000019
- SPEC_VERSION: NO_VERSION
- DATE: 2026-12-08
- BRANCH: n001-bridge-live
- MODE: PUBLIC_RESEARCH_REVIEW; DATA_SYMPHONY; SIMULATION_ONLY; MANUAL_REVIEW
- STATUS: SOURCE_RECHECKED; EVIDENCE_RECONCILED; APPEND_ONLY
- GOVERNANCE: ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; USER_PROVIDED != VERIFIED

## 1. Executive synthesis

The supplied synthesis remains broadly consistent with the published evidence: ISL1 has pioneer-like activity in defined cardiac-progenitor contexts. The strongest direct evidence is the 2019 Cordero et al. study, which reports ISL1 binding to nucleosome-assembled DNA in vitro and ISL1-associated chromatin accessibility changes in cardiac progenitor models, with BRG1/BAF60C-based SWI/SNF participation. Separate work links ISL1 to JMJD3/KDM6B and H3K27me3 regulation, while human iPSC-derived progenitor work shows that NKX2.5 and GATA4 help determine lineage-specific ISL1 occupancy.

This does NOT establish that ISL1 opens every genomic locus, is sufficient without context-specific partners, or creates permanent epigenetic memory at every bound locus. The 2019 paper uses the term epigenetic memory for a developmental priming model; persistence, inheritance, and locus-by-locus durability require more direct longitudinal tests.

## 2. Evidence map

### E1 — Nucleosomal DNA recognition and SWI/SNF cooperation
Cordero et al., Cell Research (2019), “Pioneering function of Isl1 in the epigenetic control of cardiomyocyte cell fate.”
DOI: https://doi.org/10.1038/s41422-019-0168-1
PubMed: https://pubmed.ncbi.nlm.nih.gov/31024170/
Full text: https://www.nature.com/articles/s41422-019-0168-1

Reported:
- ISL1 binds compacted chromatin and recognizes a tested DNA motif in nucleosome-assembled DNA in vitro.
- ISL1 works with a BRG1/SMARCA4–BAF60C/SMARCD3-containing SWI/SNF remodelling context.
- Isl1 loss and Brg1 loss reduce accessibility at subsets of ISL1-associated cardiac-progenitor regulatory regions in the tested models.
- The study combines binding, RNA-seq and ATAC-seq evidence in mouse embryos and ESC-derived cardiac progenitors.

Interpretation boundary:
- EMSA nucleosome binding is direct biochemical evidence at tested probe(s), not genome-wide proof of access to every nucleosome.
- ATAC-seq perturbation supports locus/context-dependent accessibility effects, not universal chromatin opening.
- BAF60C is part of the described remodelling context; avoid asserting it is a proven obligatory physical bridge for every ISL1–BRG1 interaction.

### E2 — H3K27me3 and JMJD3/KDM6B
Wang et al., Nucleic Acids Research (2016), “ISL1 and JMJD3 synergistically control cardiac differentiation of embryonic stem cells.”
DOI: https://doi.org/10.1093/nar/gkw301
PubMed: https://pubmed.ncbi.nlm.nih.gov/27105846/
Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC5001586/

Reported:
- ISL1 interacts with JMJD3/KDM6B.
- ISL1 promotes JMJD3 recruitment to selected downstream regulatory loci and modulates demethylase activity.
- ISL1 depletion is associated with increased H3K27me3 at tested enhancers, including Myocd and Mef2c, and impaired cardiac differentiation.

Interpretation boundary:
- This is a selected-locus histone-mark mechanism in ESC-derived cardiac differentiation models.
- It complements the pioneer-factor model; H3K27me3 demethylation is not equivalent to direct nucleosomal DNA recognition.

### E3 — Cardiac lineage-specific occupancy with NKX2.5/GATA4
Maven et al., Stem Cell Reports (2023), “The multi-lineage transcription factor ISL1 controls cardiomyocyte cell fate through interaction with NKX2.5.”
DOI: https://doi.org/10.1016/j.stemcr.2023.09.014
PubMed: https://pubmed.ncbi.nlm.nih.gov/37863045/
Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC10679653/

Reported:
- Human iPSC-derived cardiac progenitors and motor-neuron progenitors were compared.
- Nearly two-thirds of ISL1-bound loci in cardiac progenitors were co-occupied by NKX2.5 and/or GATA4.
- NKX2.5 removal caused widespread ISL1 redistribution in cardiac progenitors; ectopic NKX2.5 expression redirected ISL1 occupancy toward cardiac-progenitor loci in motor-neuron progenitors.

Interpretation boundary:
- Supports combinatorial, lineage-context-dependent genomic targeting.
- Does not independently demonstrate that ISL1 opens nucleosomes in human progenitors; the direct nucleosome evidence is principally from the 2019 study.

### E4 — Cardiovascular pioneer-factor review
“The regulatory role of pioneer factors during cardiovascular lineage specification: A mini review” (2022).
Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC9445115/

Use:
- Contextual synthesis of ISL1, GATA4 and ETV2 in cardiovascular lineage specification.
- The review notes unresolved mechanisms, including how GATA4 contributes to ISL1 pioneer activity at selected regulatory regions.

### E5 — Later single-cell/iPSC differentiation context
“Single-cell RNA sequencing reveals key regulators and differentiation trajectory of iPSC-derived cardiomyocytes” (2024; indexed full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC11589621/).

Use:
- Contextual support for tracking ISL1-positive precursor states and downstream cardiomyocyte differentiation trajectories.
- The retrieved record cites the established ISL1 pioneer-factor study; it does not, from the inspected evidence, add a new direct ISL1 nucleosome-remodelling mechanism.
- Treat as contextual/transcriptomic evidence, not independent validation of permanent epigenetic memory.

## 3. Evidence status

| Claim | Status | Reason |
|---|---|---|
| ISL1 can bind tested nucleosome-assembled DNA | SUPPORTED_IN_DEFINED_ASSAY | 2019 in-vitro nucleosome EMSA |
| ISL1 cooperates with BRG1/SWI-SNF in cardiac progenitor chromatin regulation | SUPPORTED_IN_TESTED_MODELS | Binding/perturbation/accessibility evidence |
| ISL1–JMJD3 regulates H3K27me3 at selected cardiac enhancers | SUPPORTED_IN_TESTED_MODELS | 2016 interaction and histone-mark experiments |
| NKX2.5/GATA4 shape cardiac ISL1 occupancy | SUPPORTED_IN_HUMAN_IPSC_MODEL | 2023 occupancy and perturbation experiments |
| ISL1 opens all genomic loci | NOT_SUPPORTED | No universal-locus evidence |
| ISL1 alone is sufficient for cardiac identity in all cell contexts | NOT_SUPPORTED | Context-specific partners and cell state matter |
| Permanent epigenetic memory at every ISL1 locus | NOT_ESTABLISHED | Requires locus-resolved longitudinal/persistence tests |
| Clinical efficacy or regenerative therapy established | NOT_ESTABLISHED | Developmental mechanism is not clinical validation |

## 4. Public datasets to preserve for future reanalysis

Previously mapped in RUN019; retain as source pointers, not as evidence of reanalysis:
- GSE126398 — embryo Isl1 ChIP-seq.
- GSE126400 — Isl1 ChIP-seq in ESC-derived cardiac progenitors.
- GSE81815 — cardiac progenitor ATAC-seq.
- GSE110436 — E8.75 embryo ATAC-seq.
- GSE126401, GSE126403, GSE126406 — RNA-seq series relevant to Isl1 perturbation/development.
- GSE80382 — Baf60c RNA-seq.
- GSE80383 — SuperSeries; do not count it as an independent experiment in addition to component subseries.

GEO accessions are pointers only. No raw FASTQ/BAM/peak files were downloaded or reanalysed in RUN020.

## 5. Data Symphony / Time-Cell event log

T0 SOURCE_RECHECK: re-queried public scholarly records and full-text/abstract records.
T1 EVIDENCE_CLASSIFY: separated direct nucleosome evidence, chromatin-remodeller cooperation, histone-mark regulation, and lineage-partner occupancy.
T2 LIMITS_LATCH: blocked universal-opening and permanent-memory overclaims.
T3 DATASET_POINTERS: retained GEO accession map from RUN019 for future controlled reanalysis.
T4 GITHUB_APPEND: add RUN020 documents/static artifacts to n001-bridge-live; do not overwrite RUN018/RUN019.

This event log is a research-record metaphor. It does not represent a biological signal, autonomous process, real-time data stream, or execution inside the repository.

## 6. Not performed

- No raw sequencing data download, alignment, peak calling, differential accessibility analysis, motif analysis, or independent statistical reanalysis.
- No wet-lab assay, nucleosome-binding experiment, CRISPR perturbation, cell differentiation, or clinical validation.
- No GitHub Actions workflow was triggered.
- No external database was modified.
- No runtime agent, biological vesicle, or automated cross-system synchronization was activated.

## 7. Next evidence gates

1. Obtain the exact GEO/SRA sample metadata and confirm biological replicate, species, developmental stage, and assay for each accession.
2. Reanalyse matched ISL1 ChIP-seq/ATAC-seq perturbation data with consistent genome build and peak definitions.
3. Test whether accessibility changes precede transcriptional changes at matched loci.
4. Separate ISL1-only, ISL1+BRG1/BAF60C, and ISL1+NKX2.5/GATA4 co-occupied loci.
5. For “memory”, require time-course after ISL1 withdrawal, cell-state progression, and locus-resolved accessibility/histone-mark persistence; distinguish persistence from inheritance across cell divisions.

## 8. Source policy

Published primary papers and public repositories are source evidence. Search snippets, reviews and secondary summaries are contextual. Any new data supplied by the user remains USER_PROVIDED until independently verified. Preserve original lineage; append, never erase.
