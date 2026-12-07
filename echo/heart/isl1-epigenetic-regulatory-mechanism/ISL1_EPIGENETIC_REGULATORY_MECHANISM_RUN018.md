<!-- TIME_CELL_EVENT=G01-TC-018; TIME_CELL_SEQUENCE=RUN018; CELL_ID=ARAYA-TC-000018; PARENT_RESEARCH=RUN016_ISL1_CHROMATIN_EVIDENCE_RECONCILIATION; RELATED_PORTABLE_CAPSULE=RUN017_NPC-NEBULA-TIME-CELL-ECHO-VESICLE; DATE=2026-12-08; SPEC_VERSION=NO_VERSION; MODE=RESEARCH_ONLY; SIMULATION_ONLY; MANUAL_REVIEW; STATUS=EVIDENCE_MAPPED; NO_BIOLOGICAL_EXECUTION; SOURCE_POLICY=USER_PROVIDED!=VERIFIED; UNKNOWN_SOURCE=HOLD; GOVERNANCE=ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION;  -->
# ISL1 Epigenetic Regulatory Mechanism — RUN018

## Research question
Which properties of Islet1 (ISL1/Isl1) support its classification as a pioneer transcription factor in cardiomyocyte-lineage commitment?

## Main conclusion
The strongest evidence is the combination of (1) Isl1 occupancy at compacted/inaccessible chromatin, including an in-vitro nucleosome-binding assay; (2) cooperation with the BRG1/SMARCA4-containing SWI/SNF chromatin-remodelling machinery, with BAF60C/SMARCD3 participating in the cardiac programme; (3) reduced chromatin accessibility at Isl1-associated regulatory regions after Isl1 or Brg1 perturbation; and (4) early Isl1 binding at cardiac structural/function genes before their later high expression in differentiating cardiomyocytes. Together these findings support pioneer-like chromatin priming and a mechanism consistent with epigenetic memory.

## Evidence chain
1. **DNA recognition in nucleosomal context.** Cordero et al. (2019) used EMSA with a selected Ttn promoter DNA probe. Recombinant Isl1 bound both free DNA and the same probe assembled into nucleosomes. This is direct biochemical support that Isl1 can recognize a motif in nucleosomal DNA. It is an in-vitro, locus-selected assay—not proof of universal in-vivo binding to all closed chromatin.
2. **Genome occupancy before terminal differentiation.** Isl1 ChIP-seq in cardiac progenitors and embryonic tissue identified Isl1-bound loci, including genes involved in progenitor function and cardiomyocyte structure/function before those structural genes become highly expressed later.
3. **Chromatin remodelling partnership.** Isl1 associates/co-occupies with BRG1 (SMARCA4), the ATPase component of SWI/SNF. BRG1 uses ATP hydrolysis to reposition or remodel nucleosomes. BAF60C (SMARCD3) contributes to cardiac SWI/SNF programme specificity and subsets of Isl1-associated cardiac gene activation.
4. **Perturbation-linked accessibility.** Isl1 depletion and Brg1 deficiency reduce ATAC-seq accessibility at subsets of Isl1-associated/cardiovascular loci; loss of Isl1, Brg1 or Baf60c also affects cardiac gene programmes in the tested models.
5. **Temporal priming / epigenetic memory.** Early Isl1 occupancy and permissive chromatin changes at structural genes provide a plausible molecular basis for later expression after Isl1 levels decline. Interpret as evidence consistent with priming/memory, not proof of permanent inheritance at every locus.
6. **Lineage outcome.** Mouse developmental perturbation models connect the Isl1–chromatin-remodelling programme with cardiogenesis and cardiomyocyte differentiation. Phenotypes support biological relevance but do not establish a single pathway as the cause of every human congenital heart condition.

## Mechanism map
ISL1 motif recognition on nucleosomal/compacted DNA
  -> Isl1 occupancy at CPC/SHF regulatory loci
  -> association/cooperation with BRG1-SWI/SNF machinery
  -> ATP-dependent nucleosome remodelling and increased local accessibility
  -> permissive enhancer/promoter state and transcription-factor access
  -> early CPC programme plus priming of later cardiomyocyte structural genes
  -> subsequent cardiac gene activation and cardiomyocyte-lineage progression
  -> chromatin-state persistence consistent with epigenetic memory

This is a conceptual synthesis of experimental findings; individual arrows require locus- and stage-specific validation.

## Important mechanistic correction
Do not state that BAF60C is proven to be the obligatory physical bridge between Isl1 and BRG1. Cordero et al. report Isl1–BRG1 association/cooperation; BAF60C depletion did not abolish the reported Isl1–BRG1 co-immunoprecipitation. Use: “Isl1 cooperates with BRG1-based SWI/SNF; BAF60C participates in the cardiac chromatin-remodelling programme.”

## Evidence grades
- **Strong, direct biochemical support:** Isl1 binds a selected nucleosomal Ttn promoter probe in vitro.
- **Strong study-level support:** Isl1 occupancy, chromatin accessibility profiling, and perturbation evidence in the 2019 mouse/ESC-derived CPC study.
- **Supported but context-bounded:** BRG1/SWI-SNF cooperation and BAF60C contribution to cardiac target programmes.
- **Interpretive synthesis:** persistent permissive chromatin as epigenetic memory; should not be generalized to all loci or cell states.
- **Not established here:** Isl1 alone is sufficient to open every closed enhancer; universal pioneer activity across all tissues; clinical treatment efficacy; a complete locus-by-locus causal enhancer-to-phenotype chain.

## Assay / dataset map
- GSE126398 — Isl1 ChIP-seq, E8.25–E9.0 anterior embryo.
- GSE126400 — Isl1 ChIP-seq, day-5 ESC-derived cardiac progenitors.
- GSE81815 — cardiac progenitor ATAC-seq.
- GSE110436 — E8.75 embryo ATAC-seq.
- GSE126403 — E10.5 hypomorphic/control right ventricle and outflow tract RNA-seq.
- GSE126406 — E8.75 embryo RNA-seq.
- GSE80383 — study SuperSeries.

Use each GEO Series' own “Overall design”, samples and assay metadata. Do not infer assay type from a shared abstract.

## Core references
1. Cordero J, et al. (2019). Pioneering function of Isl1 in the epigenetic control of cardiomyocyte cell fate. Cell Research 29:486–501. https://doi.org/10.1038/s41422-019-0168-1
2. PubMed PMID: 31024170 — https://pubmed.ncbi.nlm.nih.gov/31024170/
3. GEO GSE126398 — https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126398
4. GEO GSE126400 — https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
5. GEO GSE81815 — https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
6. GEO GSE110436 — https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110436

## Scope and limitations
Research synthesis only. No raw sequencing data were downloaded or reanalysed in this run; no wet-lab assay, molecular docking, model training, clinical validation, workflow execution, or autonomous system activation was performed. No claim is made that all repository files or all external sources were exhaustively reviewed.

## Lineage / governance
TIME_CELL_EVENT=G01-TC-018
TIME_CELL_SEQUENCE=RUN018
CELL_ID=ARAYA-TC-000018
PARENT_RESEARCH=RUN016_ISL1_CHROMATIN_EVIDENCE_RECONCILIATION
RELATED_PORTABLE_CAPSULE=RUN017_NPC-NEBULA-TIME-CELL-ECHO-VESICLE
DATE=2026-12-08
SPEC_VERSION=NO_VERSION
MODE=RESEARCH_ONLY; SIMULATION_ONLY; MANUAL_REVIEW
STATUS=EVIDENCE_MAPPED; NO_BIOLOGICAL_EXECUTION
SOURCE_POLICY=USER_PROVIDED!=VERIFIED; UNKNOWN_SOURCE=HOLD
GOVERNANCE=ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION

Preserve RUN015 and RUN016 unchanged. This RUN018 record is an append-only mechanism map. Link it from relevant heart-room indexes after review; do not mass-rewrite unrelated files or the main branch.
