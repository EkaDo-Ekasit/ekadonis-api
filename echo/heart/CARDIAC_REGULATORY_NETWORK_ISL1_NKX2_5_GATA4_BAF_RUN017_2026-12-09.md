<!-- TIME_CELL_EVENT=G01-TC-017; TIME_CELL_SEQUENCE=RUN017; LOCAL_DATE=2026-12-09; TIMEZONE=Asia/Bangkok -->
# CARDIAC REGULATORY NETWORK — ISL1 / NKX2-5 / GATA4 / BAF EVIDENCE UPDATE

- ROOT=1co-TGPSC-Hold
- PROJECT=NEBULA N-001
- ROOM=echo/heart
- RECORD_ID=G01-TC-017-CARDIAC-REGULATORY-NETWORK
- TIME_CELL=ARAYA-TC-000017
- SEQUENCE=RUN017
- SPEC_VERSION=NO_VERSION
- MODE=RESEARCH_ONLY; SIMULATION_ONLY
- BRANCH=n001-bridge-live
- PARENT=G01-TC-016 / ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md
- METHOD=EXTERNAL_PRIMARY_LITERATURE_REVIEW + INTERNAL_HEART_ROOM_RECONCILIATION
- RAW_DATA_REANALYSIS=NOT_PERFORMED
- WET_LAB=NOT_PERFORMED
- CLINICAL_VALIDATION=NOT_ESTABLISHED
- POLICY=ADD_MORE_NEVER_ERASE

## 1. Research question

How should the cardiac transcription-factor network be represented without conflating (a) protein interaction, (b) genomic occupancy, (c) co-occupancy, (d) chromatin accessibility, (e) enhancer activity, and (f) downstream RNA expression?

## 2. Findings supported by reviewed public sources

### 2.1 ISL1 pioneer-like activity is context-bounded

Cordero et al. (2019) report Isl1 binding to compacted/nucleosomal DNA and a pioneer-like contribution to cardiac progenitor chromatin programming. The study combines biochemical binding assays with ChIP-seq, ATAC-seq, RNA-seq and perturbation evidence. The selected Ttn promoter nucleosome assay is an in-vitro result; it must not be generalized to every genomic locus or every cardiac cell state.

Evidence labels:
- ISL1 binds selected nucleosomal DNA in vitro: SUPPORTED_IN_REPORTED_ASSAY.
- ISL1 contributes to CPC chromatin landscape: SUPPORTED_IN_STUDIED_MOUSE_CONTEXT.
- ISL1 universally opens all cardiac enhancers: NOT_ESTABLISHED.

Source: Cordero et al. 2019, https://www.nature.com/articles/s41422-019-0168-1 ; PubMed PMID 31024170, https://pubmed.ncbi.nlm.nih.gov/31024170/

### 2.2 BAF60C and BRG1 belong to a remodeling program; BAF60C is not the proven obligatory bridge

Lickert et al. (2004) report that SMARCD3/BAF60C is important for mouse heart morphogenesis, anterior/secondary heart-field expansion, and outflow-tract remodeling; BAF60C can mediate interactions between cardiac TFs and BRG1 in cell-culture assays.

Cordero et al. (2019), as reconciled in RUN016, report ISL1–BRG1 association/co-occupancy in tested contexts and that BAF60C depletion did not abolish the reported ISL1–BRG1 co-immunoprecipitation. These findings support participation in a shared remodeling program, not the claim that BAF60C is the required physical bridge between ISL1 and BRG1.

Do not collapse:
- SMARCA4/BRG1 = ATPase catalytic subunit in relevant BAF complexes.
- SMARCD3/BAF60C = regulatory subunit with developmental/cardiac-context functions.
- SWI/SNF/BAF = multi-subunit chromatin remodeling complex family.

Sources:
https://www.nature.com/articles/nature03071
https://www.nature.com/articles/s41422-019-0168-1

### 2.3 Cardiac TF co-occupancy predicts candidate enhancers, but is not itself proof of enhancer function

He et al. (2011) examined GATA4, NKX2-5, TBX5, SRF, MEF2A and p300 occupancy. Of 13 candidate regions tested in transient transgenic embryos, seven drove cardiac gene expression. Many multi-TF-bound loci did not overlap p300-bound loci, showing that p300 alone does not capture all candidate cardiac enhancers.

Interpretation:
- ChIP co-occupancy = multiple factors detected at the same genomic region in the assayed material.
- Functional enhancer validation = a separate assay, e.g. reporter/transgenic test.
- Co-occupancy does not establish direct protein-protein contact, necessity of every factor, or activity in every developmental stage.

Source: He et al. 2011, https://pmc.ncbi.nlm.nih.gov/articles/PMC3078411/ ; PMID 21415370, https://pubmed.ncbi.nlm.nih.gov/21415370/

### 2.4 ISL1–NKX2.5 relationship is combinatorial and context-dependent

The 2023 human hiPSC-derived cardiac progenitor study reports extensive ISL1 co-occupancy with NKX2.5 and/or GATA4; loss of NKX2.5 redistributes ISL1 genomic occupancy. The same study supports lineage-specific combinatorial regulation rather than a single universal motif rule.

RUN016 separately records competition between ISL1 and NKX2-5 at overlapping sites in a tested Fgf10 enhancer (Watanabe et al. 2012). These findings are not contradictory: competition can occur at a particular overlapping motif, while co-occupancy/cooperation occurs at other loci or in different cellular contexts.

Sources:
https://pmc.ncbi.nlm.nih.gov/articles/PMC10679653/
https://pubmed.ncbi.nlm.nih.gov/37863045/
https://pmc.ncbi.nlm.nih.gov/articles/PMC3494960/

## 3. Cross-assay evidence ontology — system upgrade

Every gene/locus claim must now carry one or more distinct evidence classes:

1. PROTEIN_INTERACTION — e.g. co-IP; establishes association in tested conditions, not necessarily direct binding.
2. DNA_OCCUPANCY — ChIP-seq/ChIP-qPCR/ChIP-exo; indicates factor enrichment at a genomic region.
3. CO_OCCUPANCY — overlapping factor peaks in matched or comparable samples; does not alone prove simultaneous molecular complex.
4. CHROMATIN_ACCESSIBILITY — ATAC-seq/DNase-seq; reports accessible chromatin, not transcription-factor identity.
5. HISTONE_OR_ENHANCER_MARK — e.g. H3K27ac/p300; supportive regulatory-state evidence, not a universal enhancer definition.
6. ENHANCER_FUNCTION — reporter/transgenic/CRISPR perturbation evidence; retain assay, construct, species and cell context.
7. RNA_EXPRESSION — RNA-seq/scRNA-seq; expression association, not direct regulation.
8. PERTURBATION_RESPONSE — loss/gain-of-function; causal interpretation is bounded by design, controls, timing and cell state.
9. LINEAGE_OR_FATE — lineage tracing/fate restriction; cannot be inferred from spatial proximity or expression alone.

Minimum metadata per assertion:
GENE_OR_LOCUS; SPECIES; DEVELOPMENTAL_STAGE; CELL_MODEL; TISSUE; ASSAY; SAMPLE_ID; PERTURBATION; CONTROL; EFFECT_DIRECTION; SOURCE_ID; LIMITATION; EVIDENCE_STATUS.

Allowed statuses:
VERIFIED_SOURCE_METADATA; SUPPORTED_IN_REPORTED_ASSAY; CORROBORATED_ACROSS_STUDIES; INTERPRETATION; HYPOTHESIS; USER_REPORTED; SOURCE_HOLD.

## 4. Updated network model — descriptive, not a causal wiring diagram

Early cardiac progenitor context:
ISL1 + context-specific cardiac TF partners (including GATA4 and NKX2-5)
        ↓
locus-specific occupancy / co-occupancy
        ↓
BAF/SWI-SNF remodeling participation (BRG1/SMARCA4; context-specific subunits including BAF60C/SMARCD3)
        ↓
chromatin accessibility and enhancer-state changes
        ↓
gene-expression programs and cardiac lineage progression

This is a conceptual synthesis of several assay types and studies. It is not a single experimentally proven linear pathway. The ordering and dependencies must be tested locus-by-locus and stage-by-stage.

## 5. Internal reconciliation and open work

RUN016 corrections retained:
- GSE126398 = embryo ISL1 ChIP-seq.
- GSE126400 = cardiac-progenitor ISL1 ChIP-seq.
- GSE81815 = CPC ATAC-seq.
- GSE110436 = embryo ATAC-seq.
- BAF60C depletion did not abolish the reported ISL1–BRG1 co-IP association.

Next research tasks:
1. Build a gene-by-gene evidence matrix for ISL1, SMARCA4, SMARCD3, NKX2-5, GATA4, TBX5 and candidate structural genes.
2. For each locus, distinguish occupancy, accessibility, RNA response, enhancer function and perturbation evidence.
3. Separate mouse embryo, mouse ESC-derived CPC, human hiPSC-derived CPC, fetal heart and adult heart evidence.
4. Verify source sample metadata before joining datasets; do not infer assay type from a GEO parent abstract.
5. Preserve unverified candidate genes and the user-reported 36-source count as SOURCE_HOLD until exact citations are reconciled.

## 6. Evidence ledger — reviewed external sources

R01 Cordero et al. 2019, Isl1 pioneer-like cardiac progenitor chromatin regulation.
https://www.nature.com/articles/s41422-019-0168-1

R02 Lickert et al. 2004, Baf60c in BAF remodeling and heart development.
https://www.nature.com/articles/nature03071

R03 He et al. 2011, cardiac TF co-occupancy and enhancer testing.
https://pmc.ncbi.nlm.nih.gov/articles/PMC3078411/

R04 Maven et al. 2023, ISL1/NKX2.5 combinatorial occupancy in human hiPSC-derived cardiac progenitors.
https://pmc.ncbi.nlm.nih.gov/articles/PMC10679653/

R05 Watanabe et al. 2012, context-specific ISL1/NKX2-5 motif competition at Fgf10 enhancer.
https://pmc.ncbi.nlm.nih.gov/articles/PMC3494960/

These are five cited research articles in this addendum; database/PubMed mirrors are not counted as independent studies.

## 7. Integrity and authorization

- Original RUN015/RUN016 records remain unchanged.
- This record is an additive research synthesis and system specification update.
- No raw sequencing download, matrix computation, wet-lab experiment, clinical interpretation, or treatment recommendation was performed.
- No external provider synchronization or room-wide account fanout is enabled.
- Branch-scoped archival only; no main write, merge or deployment.
- VERSION=NO_VERSION
- MODE=RESEARCH_ONLY; SIMULATION_ONLY
- ADD_MORE_NEVER_ERASE=TRUE
- VERIFY_BEFORE_INTEGRATION=TRUE
- USER_PROVIDED!=VERIFIED
- UNKNOWN_SOURCE=HOLD
- PDPA_ZERO_STORE=TRUE
- CLINICAL_VALIDATION=NOT_ESTABLISHED

END_OF_RECORD=G01-TC-017
