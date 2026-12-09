<!-- TIME_CELL_EVENT=G01-TC-021; TIME_CELL_SEQUENCE=RUN021; LOCAL_DATE=2026-12-09; TIMEZONE=Asia/Bangkok -->
# CARDIOGENESIS EXPANDED RESEARCH ATLAS — RUN021

- PROJECT=NEBULA N-001
- ROOM=echo/heart
- VERSION=NO_VERSION
- MODE=RESEARCH_ONLY / SIMULATION_ONLY
- PARENT=RUN020 CARDIOGENESIS SYSTEM MAP
- POLICY=ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION
- RAW_DATA_REANALYSIS=NOT_PERFORMED

## 1. Correction: four gene groups were only an initial seed

The four previous gene groups were a starter shortlist, not the total architecture. This update expands the map into 14 research modules and adds developmental timing, spatial niches, cell-cell communication, conduction, valves, vascular/epicardial populations, and congenital-disease perturbation evidence.

## 2. High-value 2026 research added

### R01 — Early human embryo spatial multi-omics, Carnegie stage 12
Wang et al., Nature Cell Biology, published October 2026; PMID 42902015; DOI 10.1038/s41556-026-02086-5.
A human CS12 embryo spatial transcriptomic + spatial metabolomic atlas, co-registered with anatomy, integrated >150,000 spatial datapoints and identified 17 populations across organ primordia. In the heart region, 13 spatial clusters included LV/RV, outflow tract, atrial cells, caudal outflow-tract cardiac neural crest, epicardium/EPDCs and sinoatrial-node progenitor populations. It reports regional glycolytic/TCA intermediates and early fatty-acid-associated genes/metabolites; the early heart still relies mainly on glycolysis at this stage. ESRRG regulon activity was associated with mitochondrial energy metabolism. SHOX2/TBX18 marked SAN-related progenitors; TBX2/TBX3/SHOX2 were associated with conduction-system programs; ERG/ELK3/FLI1 with endothelial/vascular programs. This is a spatial association/resource, not perturbation proof for every inferred edge.
Sources:
https://pmc.ncbi.nlm.nih.gov/articles/PMC13751297/
https://pubmed.ncbi.nlm.nih.gov/42902015/

### R02 — Human fetal heart multiomic and niche atlas
Cranley et al., Nature, 7 October 2026; DOI 10.1038/s41586-026-11125-y.
Integrated single-cell, paired single-nucleus RNA/ATAC multiome and spatial transcriptomics across 4–20 post-conception weeks. Retained 297,473 cells/nuclei and profiled 32 spatial capture areas from 10 hearts; defined 21 tissue niches. High-resolution SAN profiling resolved three pacemaker subtypes along a spatial axis. Pacemaker populations showed neuroattractant programs and interactions with parasympathetic neurons involving Eph–ephrin and semaphorin–plexin signaling. Age-matched trisomy 21 comparison reported depletion of compact ventricular cardiomyocytes and increased apoptosis, supported by an isogenic iPSC model. This supports niche and disease-context mapping; avoid interpreting all cell-cell ligand predictions as proven direct signaling.
Source: https://www.nature.com/articles/s41586-026-11125-y

### R03 — Time-resolved human cardiogenesis perturbation screen
Time-resolved single-cell screening reveals the dynamic regulatory architecture of human cardiogenesis, published 10 November 2026; PMID 43059808.
Single-cell CRISPR perturbation of 400 disease-relevant genes in cardioids, sampled daily for seven days, approximately 975,000 cells, paired with multiome. Perturbation effects depended strongly on developmental stage; many CHD-associated effects acted during progenitor stages. Effects could persist after target expression declined; some perturbations converged on shared downstream programs, split into distinct programs or disappeared during differentiation. HOXB2 and HOXB3 were nominated as candidate regulators by integrated networks. These are cardioid model results and require in-vivo/human-tissue validation.
Sources:
https://pmc.ncbi.nlm.nih.gov/articles/PMC13778826/
https://pubmed.ncbi.nlm.nih.gov/43059808/

### R04 — Human ventricular spatial atlas
Yao et al., Nature Communications 17, 7883 (2026); DOI 10.1038/s41467-026-74476-0.
Thirty spatial sections from four fetal hearts at 8, 9, 10 and 15 PCW; 60,157 Visium spots. Ten anatomical compartments and eight ventricular subpopulations, including papillary muscle and atrioventricular plane. A continuous endocardium-to-epicardium transcriptional gradient accompanied changes in TF activity and signaling. Shared maturation programs included increasing contractile/metabolic signatures and declining proliferation. Important limitation: each stage represented by a single individual in this dataset; each Visium spot is multicellular, not a single cell.
Sources:
https://www.nature.com/articles/s41467-026-74476-0
https://pmc.ncbi.nlm.nih.gov/articles/PMC13444243/

### R05 — Whole-human embryo spatiotemporal atlas after gastrulation
Stereo-seq atlas of 13 embryos, Carnegie stages 12–23, 77 sagittal sections, integrated with snRNA-seq; mapped 50 organs and 198 substructures. Useful for anchoring cardiac expression to whole-embryo anatomy and neighboring tissues, not just isolated heart samples.
Source: https://www.nature.com/articles/s41586-026-10545-0

### R06 — Human embryo gastrulation-to-organogenesis atlas (HOSTA)
Human embryos CS7–CS13, single-cell and spatial transcriptomic atlas; cell lineage tree and regulome across early embryogenesis, plus comparisons with macaque, rabbit and mouse. Useful for upstream mesoderm and species comparison; not every general embryonic lineage edge is a cardiac-specific causal edge.
Source: https://www.nature.com/articles/s41556-026-02128-y

## 3. Expanded research modules (14)

M01 MESODERM AND CARDIAC COMPETENCE
TBXT, EOMES, MESP1, MIXL1, FOXH1; NODAL/WNT/BMP context. Track mesoderm formation, anterior/lateral plate mesoderm and cardiac competence. Distinguish broad mesoderm regulators from cardiac-specific selectors.

M02 FIRST AND SECOND HEART FIELDS
FHF-associated TBX5, HCN4, HAND1; SHF-associated ISL1, TBX1, FGF8, FGF10, HAND2, MEF2C. FHF/SHF markers are enriched and context-dependent, not mutually exclusive labels. Contributions vary by region and species.

M03 CHROMATIN AND EPIGENETIC CONTROL
SMARCA4/BRG1, SMARCD3/BAF60C, CHD7, EP300, KMT2D, histone modifiers and accessibility states. Preserve RUN016/017 caveat: do not describe SMARCD3 as a universal obligatory physical bridge between ISL1 and BRG1.

M04 CORE CARDIAC TRANSCRIPTIONAL NETWORK
GATA4, GATA6, NKX2-5, TBX5, MEF2C, SRF, HAND1/2, ISL1. Track binding, co-occupancy, protein association and perturbation as separate evidence types.

M05 LEFT/RIGHT VENTRICULAR AND ATRIAL IDENTITY
LV-associated IRX4, HAND1, MYH7 and other stage-specific markers; RV-associated CSRP3, MYL2 and regional signatures; atrial NPPA, MYH6 and chamber-specific programs. These are atlas-supported markers at particular stages, not universal exclusive determinants.

M06 TRABECULATION, COMPACTION AND MYOCARDIAL WALL
NRG1/NRG3–ERBB signaling, NOTCH, BMP, endocardial-to-myocardial signals, ECM/integrin interactions; include trabecular and compact myocardium as distinct spatial states. ETS1 is a candidate endocardial/trabecular regulatory node in human embryo atlas evidence; validate exact stage and edge.

M07 OUTFLOW TRACT AND SEPTATION
TBX1, ISL1, FGF8/FGF10, SHF derivatives, cardiac neural crest TFAP2A, SOX10, FOXD3, semaphorin/plexin and ECM remodeling. Map distal/proximal OFT, aorticopulmonary septation and arterial pole separately.

M08 ENDOCARDIUM AND ENDOTHELIAL–MESENCHYMAL TRANSITION
KDR, PECAM1, CDH5, ERG, FLI1, NOTCH1, TWIST1, SNAI1, SOX9, BMP/FGF and ECM. EMT evidence is stage/location-specific; valve cushion mesenchyme should not be equated with all endothelial cells.

M09 VALVE AND ENDOCARDIAL CUSHION DEVELOPMENT
NOTCH1, NFATC1, SOX9, TBX20, TWIST1, MSX1/2, SNAI1, BMP, FGF and WNT/β-catenin. Endocardial cushions form in AV canal and OFT; EMT, proliferation, migration and ECM remodeling contribute to leaflet formation. Evidence base includes vertebrate models; label species and stage.
Source: https://www.ncbi.nlm.nih.gov/books/NBK500307/

M10 EPICARDIUM AND EPICARDIUM-DERIVED CELLS
WT1, TBX18, TCF21, ALDH1A2, PDGFRA/PDGFRB, RALDH2/retinoic-acid signaling. Map epicardial EMT and contributions to fibroblast, smooth muscle and vascular-support lineages with lineage-tracing provenance.

M11 CORONARY VASCULARIZATION AND PERIVASCULAR CELLS
VEGFA/KDR, NOTCH, EFNB2/EPHB4 arterial/venous specification, EMCN, PECAM1, VWF, ACTA2, TAGLN, PDGFRB, CXCL12/CXCR4. Distinguish coronary endothelial, mural/pericyte, smooth muscle and lymphatic populations; distinguish vasculogenesis from angiogenic remodeling.

M12 CONDUCTION SYSTEM AND AUTONOMIC INNERVATION
SAN: SHOX2, TBX18, TBX3, HCN4, ISL1; AV node/His-Purkinje: TBX3, TBX2, NKX2-5, IRX3, GJA5, GJA1, SCN5A, HCN4 in context. New CS12 spatial evidence supports SAN progenitor populations; 2026 fetal atlas resolves three SAN pacemaker subtypes and neuro–pacemaker niche interactions. Do not treat every marker as specific to every conduction compartment.

M13 BIOENERGETICS, MITOCHONDRIA AND REDOX
Early cardiac glycolysis and TCA; PDHA1, PFKP, ENO3, MDH1; lipid handling FABP3, SLC27A6, ACSL1; ESRRG; later/maturation-associated PPARGC1A, ESRRA, NRF1, TFAM and OXPHOS. Separate developmental stage and model. Spatial metabolite association is not ATP flux; measure ATP/ADP/AMP, OCR/ECAR, isotope tracing, substrates and mitochondrial function.

M14 SARCOMERE, CALCIUM HANDLING AND MECHANICAL FUNCTION
TTN, MYH6/MYH7, MYL2, TNNT2, ACTC1, MYBPC3, RYR2, ATP2A2, PLN, CACNA1C, SCN5A, GJA5. Separate gene expression from protein assembly, calcium flux, electrophysiology and contractile function.

## 4. Cross-links to prioritize

X01 MESP1 → cardiac competence → FHF/SHF allocation. Require stage-matched lineage or timed perturbation evidence.
X02 GATA4/NKX2-5/TBX5/MEF2C/SRF → enhancer subsets → myocardial target programs. Co-occupancy is not proof of one stable complex.
X03 Endocardium → NRG/ERBB and ECM/integrin signals → trabecular/compact myocardium. Treat ligand-receptor inference as a candidate until functionally validated.
X04 SHF + cardiac neural crest → OFT elongation/remodeling/septation. Keep distinct cell ancestry and signaling edges.
X05 Endocardium → EMT → cushion/valve mesenchyme → ECM remodeling. Requires lineage tracing and timed perturbation to establish ancestry and causality.
X06 Epicardium → EPDC → fibroblast/vascular-support populations. Require lineage-tracing provenance.
X07 SHOX2/TBX18/TBX3 → SAN/nodal state; pacemaker cell ↔ parasympathetic neuron via Eph/ephrin and semaphorin/plexin candidate signaling.
X08 Cardiac differentiation → ESRRG/PGC-1α/ERRα/NRF1-associated mitochondrial programs → oxidative metabolism and maturation. Stage/model-specific; no universal ATP threshold.
X09 LV/RV spatial identity → region-specific sarcomere/metabolic programs. Spatial associations are not lineage ancestry.
X10 CHD gene perturbation → time-dependent cell-state/fate changes. Use the 2026 400-gene cardioid CRISPR screen as a candidate dependency resource, not direct in-vivo proof.

## 5. Evidence and data governance

Each edge must include:
source_node; target_node; edge_type; direction; species; developmental_stage; anatomical_region; cell_state; assay; perturbation; biological_replicates; effect_size; source_id; evidence_grade; limitation.

Evidence grades:
A_DIRECT_PERTURBATION_OR_LINEAGE
B_FUNCTIONAL_ENHANCER_OR_RESCUE
C_OCCUPANCY_OR_MULTIOME_SUPPORTED
D_SPATIAL_OR_TEMPORAL_ASSOCIATION
E_COMPUTATIONAL_PREDICTION
H_HYPOTHESIS
HOLD_UNKNOWN_OR_CONFLICTED

Do not promote D/E/H edges to causal edges. Visium spots are multicellular; pseudotime is not ancestry; cross-species developmental stages are not directly interchangeable; cells are not independent biological replicates.

## 6. Build roadmap

Phase 1: import paper metadata and supplementary tables, not just abstracts.
Phase 2: construct source-backed node/edge tables for M01–M14.
Phase 3: harmonize Carnegie stage, PCW, mouse embryonic day and model-specific time axes.
Phase 4: map spatial compartments and ligand/receptor candidates.
Phase 5: integrate perturbation effects by developmental day and cell state.
Phase 6: connect metabolic measurements only where matched samples and assay metadata exist.
Phase 7: create clickable graph views with edge provenance and confidence filters.

## 7. Integrity

This is an expanded literature synthesis and map specification. No raw sequencing/metabolomics dataset was downloaded, reprocessed or statistically reanalyzed in this run. No clinical validation, experiment, diagnosis, treatment, deployment or live sync.
KERR-ATP-ENERGY PAY/SAVE and ATP=1.696 (SIM) remain separate from biological measurements.
USER-PROVIDED!=VERIFIED; UNKNOWN_SOURCE=HOLD; PDPA_ZERO_STORE=TRUE; ADD_MORE_NEVER_ERASE=TRUE; VERIFY_BEFORE_INTEGRATION=TRUE; VERSION=NO_VERSION.

END_OF_RECORD=G01-TC-021
