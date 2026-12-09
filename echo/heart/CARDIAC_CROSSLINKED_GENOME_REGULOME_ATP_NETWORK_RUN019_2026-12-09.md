<!-- TIME_CELL_EVENT=G01-TC-019; TIME_CELL_SEQUENCE=RUN019; LOCAL_DATE=2026-12-09; TIMEZONE=Asia/Bangkok -->
# CROSS-LINKED CARDIAC GENOME–REGULOME–LINEAGE–ATP NETWORK

- ROOT=1co-TGPSC-Hold
- PROJECT=NEBULA N-001
- ROOM=echo/heart
- RECORD_ID=G01-TC-019-CARDIAC-CROSS-LINKED-NETWORK
- VERSION=NO_VERSION
- MODE=RESEARCH_ONLY; SIMULATION_ONLY
- BRANCH=n001-bridge-live
- PARENT=G01-TC-018 / CARDIOGENESIS_GENOME_TRACE_RUN018_2026-12-09.md
- POLICY=ADD_MORE_NEVER_ERASE
- METHOD=EXTERNAL_LITERATURE_REVIEW + INTERNAL_HEART_ROOM_RECONCILIATION
- RAW_DATA_REANALYSIS=NOT_PERFORMED

## 1. Aim

Represent cardiogenesis as a typed, time-aware, multi-layer network linking:
(A) DNA variants/cis-regulatory elements, (B) chromatin and transcription factors, (C) cell lineage/state, (D) metabolic/mitochondrial programs and ATP flux, and (E) tissue morphology/electrophysiology.

Do not collapse these into one undirected "gene interaction" network. Every edge must carry direction (where known), evidence class, developmental context, species/model, assay, source and confidence.

## 2. Main synthesis

The cardiac regulatory network is combinatorial and partly reciprocal. GATA4, NKX2-5, TBX5, MEF2C, SRF, ISL1 and related factors form a context-dependent cardiac regulatory kernel. TFs can regulate one another and co-occupy enhancers; no one factor alone encodes the whole heart program. Co-occupancy is not automatically a stable protein complex or proof that every bound enhancer is functional.

A metabolic axis must be coupled to, but not conflated with, the lineage/TF axis. In stem-cell cardiac differentiation models, a shift from glycolytic reliance toward mitochondrial oxidative metabolism accompanies acquisition of functional cardiomyocyte features. PGC-1α/PPARGC1A, ERRα/ESRRA and NRF1-associated programs link nuclear transcriptional regulation to mitochondrial biogenesis, oxidative phosphorylation and substrate oxidation. These findings support a cross-link between differentiation and bioenergetics in the tested models; they do not establish a universal ATP threshold or an identical schedule in every embryonic species/cell lineage.

## 3. Typed network layers and edge vocabulary

L0 DNA/CIS: variant, promoter, enhancer, silencer, chromatin domain.
L1 CHROMATIN: accessibility, histone mark, nucleosome remodeling, 3D contact.
L2 TRANSCRIPTION: TF occupancy, enhancer-to-gene regulation, reciprocal feedback.
L3 CELL: lineage ancestry, cell-state transition, proliferation, migration, fate.
L4 METABOLISM: glycolysis, pyruvate entry, TCA, fatty-acid oxidation, OXPHOS, ATP/ADP/AMP, phosphotransfer, redox.
L5 ORGAN: sarcomere assembly, contraction, chamber identity, conduction, valve/endocardial morphogenesis.

Allowed edge types:
VARIANT_AFFECTS_CIS; TF_BINDS_CIS; CHROMATIN_REGULATES_ACCESS; TF_REGULATES_GENE; TF_CO_OCCUPIES_CIS; PROTEIN_ASSOCIATES; SIGNAL_MODULATES_TF; GENE_REQUIRED_FOR_LINEAGE; GENE_PERTURBATION_CHANGES_STATE; GENE_REGULATES_METABOLIC_PROGRAM; METABOLIC_STATE_SUPPORTS_FATE; ATP_FLUX_SUPPORTS_PROCESS; PROCESS_CONTRIBUTES_TO_MORPHOLOGY; CELL_COMMUNICATES_WITH_CELL.

Never infer direct edges solely from correlation, co-expression, nearest-gene annotation, pseudotime, pathway membership or peak overlap.

## 4. Evidence-supported cross-links

### A. Early cardiac entry and regulatory kernel
- TBXT/EOMES -> MESP1: early mesoderm regulatory relationship described in mouse and differentiation literature; tag species/stage and assay per source.
- MESP1 -> multiple anterior mesoderm/cardiac progenitor programs including GATA4, NKX2-5 and HAND factors: a selector/competence role, not a heart-exclusive fate determinant.
- SMARCD3/BAF60C and SMARCA4/BRG1-containing BAF complexes -> chromatin remodeling and cardiac TF access. Preserve RUN016/017 boundary: do not call SMARCD3 an obligatory physical bridge for every ISL1–BRG1 association.
- GATA4, NKX2-5, TBX5, MEF2C and SRF co-occupy subsets of cardiac regulatory regions; selected enhancer perturbation/mutation tests support function at particular loci. This is locus- and model-specific.
- GATA4/TBX5/NKX2-5/MEF2C/IRX3/IRX5 networks connect to electrical genes such as SCN5A in human iPSC-derived cardiomyocyte systems; do not extrapolate directly to every embryonic stage.

### B. Regulatory network to structural and functional genes
Candidate target modules with reported cardiac TF occupancy or regulatory evidence include:
- sarcomere/contractile: TTN, MYH7, MYBPC3, TNNT2, ACTC1;
- calcium handling: RYR2, ATP2A2;
- electrical coupling/conduction: SCN5A, GJA5, HCN4;
- regulatory feedback: GATA4, GATA6, NKX2-5, TBX5, MEF2C, SRF, SMARCD3.
Occupancy and nearest-gene assignments must be kept distinct from validated enhancer-to-gene causality. Some genes appear in co-occupancy maps; this does not prove the same TF combination controls them in every cell or stage.

### C. Regulatory network to bioenergetics
Working cross-link:
cardiac lineage commitment/differentiation
  -> PPARGC1A (PGC-1α) / ESRRA (ERRα) / NRF1-associated transcription
  -> mitochondrial biogenesis and respiratory gene programs
  -> TCA cycle + electron transport/OXPHOS + fatty-acid oxidation
  -> increased mitochondrial oxidative capacity and ATP supply
  -> supports sarcomere assembly, excitation–contraction coupling and contractile maturation.

Evidence boundary:
- Stem-cell differentiation studies report a glycolytic-to-mitochondrial oxidative metabolic transition and show respiratory-chain disruption compromises sarcomerogenesis/contractility in the studied models.
- hiPSC-cardiomyocyte work reports PGC-1α-associated induction of NRF1, ERRα and mitochondrial metabolic genes; ERRα depletion attenuated PGC-1α-induced respiratory/metabolic effects in that model.
- These are model-based mechanistic links, not proof that PPARGC1A/ESRRA is the unique upstream controller of embryonic cardiogenesis in vivo.
- Mitochondrial dynamics genes (DNM1L/DRP1, MFN1, MFN2, OPA1) are candidate nodes to audit for network morphology and energetic maturation; assign developmental edges only after stage-specific source evidence.

## 5. Working graph (conceptual; edges have different evidence grades)

TBXT + EOMES
  -> MESP1
  -> cardiac/anterior mesoderm competence
  -> [SMARCD3 / SMARCA4 chromatin context]
  -> [GATA4 <-> NKX2-5 <-> TBX5 <-> MEF2C <-> SRF; ISL1 in context]
  -> enhancer and target-gene programs
  -> FHF / SHF and other cardiac lineages
  -> myocardial, endocardial, epicardial, neural crest, conduction cell programs
  -> tissue structure and function.

In parallel and with feedback:
cardiac differentiation state
  -> PPARGC1A / ESRRA / NRF1-associated metabolic program
  -> mitochondrial biogenesis + TCA/OXPHOS + substrate oxidation
  -> ATP/ADP and phosphotransfer capacity
  -> supports sarcomere and excitation–contraction functions.

Feedback/cross-links:
- Mechanical/electrical activity and calcium cycling alter energetic demand and signaling.
- ATP availability supports ion pumps, actomyosin cycling and biosynthesis.
- Metabolic/redox state can affect chromatin and transcription; any specific gene-to-chromatin edge requires its own evidence.
- Intercellular signals (BMP, WNT, FGF, NOTCH, NODAL, SHH) act as context inputs, not merely downstream of TFs.

## 6. ATP accounting — distinguish biology from the user's simulation metaphor

Biological ATP pool/flux is dynamic: ATP is continually produced and consumed. "ATP saved" is not automatically a stable reserve or a conserved developmental allotment. A measured ATP concentration alone does not equal production rate or energetic reserve.

For real biological data, capture:
ATP, ADP, AMP; ATP/ADP ratio or energy charge; oxygen-consumption rate (OCR); extracellular acidification/glycolytic rate (ECAR); isotope tracing where available; mitochondrial mass and membrane potential; mtDNA copy number; respiratory-complex abundance/activity; phosphocreatine/creatine; lactate and substrate availability; cell viability and developmental stage.

KERR-ATP-ENERGY PAY/SAVE or ATP=1.696 (SIM) may be retained as a separate conceptual simulation field only. It must not be inserted as a measured biological constant, ATP concentration, efficiency or clinical threshold. Never equate "unused ATP" with a real stored-energy compartment without measurement.

## 7. Network data schema

Each node:
node_id; symbol_or_feature; node_type; genome_build; species; tissue; developmental_stage; anatomical_region; cell_lineage; assay; source_id; evidence_status.

Each edge:
edge_id; source_node; target_node; edge_type; direction; evidence_class; species; stage; cell_state; anatomical_region; assay; perturbation; effect_direction; effect_size; replicate_count; source_id; confidence; limitation.

Confidence vocabulary:
DIRECT_PERTURBATION_SUPPORTED; OCCUPANCY_SUPPORTED; SPATIAL_OR_TEMPORAL_ASSOCIATION; CORRELATIVE; COMPUTATIONAL_PREDICTION; HYPOTHESIS; HOLD.
Confidence must be assigned per edge, not per paper or gene.

## 8. Validation workflow

1. Build source ledger with DOI/PMID/accession and exact species/stage/model.
2. Extract nodes and edges from source-level figures/tables/supplementary datasets.
3. Keep TF binding, co-occupancy, protein association, enhancer function and perturbation as separate edge types.
4. Join scRNA-seq to ATAC/multiome only at matched sample/stage/cell state where possible.
5. Use pseudobulk by embryo/donor and biological replicate; cells are not independent biological replicates.
6. Link lineage tracing to transcriptomic state; pseudotime is not ancestry.
7. Link metabolic measurements to the same stage and lineage; do not combine fetal tissue with mature hiPSC-CM data without a model/stage label.
8. Prioritize validation of proposed cross-layer edges by timed perturbation, rescue and matched multiomic/metabolic readouts.

## 9. Literature ledger

R01 Genetic Networks Governing Heart Development (2014): https://pmc.ncbi.nlm.nih.gov/articles/PMC4208705/
R02 Co-occupancy by multiple cardiac transcription factors identifies transcriptional enhancers active in heart (2011): https://pmc.ncbi.nlm.nih.gov/articles/PMC3078411/
R03 A reference map of murine cardiac transcription factor chromatin occupancy identifies dynamic and conserved enhancers (2019): https://pmc.ncbi.nlm.nih.gov/articles/PMC6817842/
R04 Deciphering Transcriptional Networks during Human Cardiac Development (2022): https://pmc.ncbi.nlm.nih.gov/articles/PMC9739390/
R05 Mitochondrial oxidative metabolism is required for the cardiac differentiation of stem cells (2007): https://www.nature.com/articles/ncpcardio0766
R06 PGC-1α promotes mitochondrial respiration and biogenesis during differentiation of hiPSCs into cardiomyocytes (2021): https://pmc.ncbi.nlm.nih.gov/articles/PMC8427271/
R07 Comprehensive perturbation of transcription factors in human cardiomyocytes reveals the regulatory architecture of congenital heart disease: https://pmc.ncbi.nlm.nih.gov/articles/PMC12724611/
R08 Time-resolved single-cell screening reveals the dynamic regulatory architecture of human cardiogenesis (2026): https://pmc.ncbi.nlm.nih.gov/articles/PMC13778826/
R09 Functional architecture of cardiac TF regulatory landscapes in control of mammalian heart development: https://pmc.ncbi.nlm.nih.gov/articles/PMC12776112/

## 10. Next gates

A. Build an edge-level evidence table for MESP1/SMARCD3/SMARCA4/GATA4/NKX2-5/TBX5/ISL1/MEF2C.
B. Add PPARGC1A/ESRRA/NRF1 and mitochondrial metabolic modules with model/stage separation.
C. Add structural/electrical targets TTN, MYH7, MYBPC3, TNNT2, RYR2, ATP2A2, SCN5A, GJA5.
D. Prioritize stage-resolved perturbation data (2026 cardioid CRISPR screen) for time-specific dependency, but inspect exact supplementary metadata before making gene-specific claims.
E. Build a visual graph only after edge provenance and confidence fields are populated.

## 11. Integrity

- RUN015–RUN018 preserved; this record is additive.
- Literature synthesis only; no raw data downloaded/reanalyzed in this run.
- No experiment, clinical validation, diagnosis, treatment advice, live synchronization, deployment or provider-wide fanout.
- VERSION=NO_VERSION; ADD_MORE_NEVER_ERASE=TRUE; VERIFY_BEFORE_INTEGRATION=TRUE.
- USER_PROVIDED!=VERIFIED; UNKNOWN_SOURCE=HOLD; PDPA_ZERO_STORE=TRUE.
- Clinical validation is not established.

END_OF_RECORD=G01-TC-019
