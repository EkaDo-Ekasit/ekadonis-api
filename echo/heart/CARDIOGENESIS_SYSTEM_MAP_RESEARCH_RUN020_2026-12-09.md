<!-- TIME_CELL_EVENT=G01-TC-020; TIME_CELL_SEQUENCE=RUN020; LOCAL_DATE=2026-12-09; TIMEZONE=Asia/Bangkok -->
# CARDIOGENESIS SYSTEM MAP — RESEARCH UPDATE RUN020

- PROJECT=NEBULA N-001
- ROOM=echo/heart
- VERSION=NO_VERSION
- MODE=RESEARCH_ONLY / SIMULATION_ONLY
- BRANCH=n001-bridge-live
- PARENT=RUN019 cross-linked genome–regulome–lineage–ATP network
- POLICY=ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION
- RAW_DATA_REANALYSIS=NOT_PERFORMED

## 1. Map purpose

Create a layered, time-aware, spatially aware and evidence-typed map of cardiogenesis. The map is a research navigation model, not a validated causal graph. It connects:
L0 genome/cis-regulatory substrate; L1 chromatin; L2 transcriptional/signaling regulation; L3 lineage, cell state and tissue space; L4 metabolism/mitochondria/ATP flux; L5 morphology and function.

The Mermaid source map is CARDIOGENESIS_SYSTEM_MAP_RUN020_2026-12-09.mmd.

## 2. Research update: high-value evidence

### R01 — Human fetal multiomic atlas / trisomy 21 comparison (Nature, 2026)
A 2026 Nature study profiled euploid fetal hearts across 4–20 post-conception weeks using scRNA-seq, paired snRNA-seq + ATAC-seq multiome and spatial transcriptomics; reported 297,473 retained cells/nuclei, 32 spatial capture areas from 10 hearts, and integrated trisomy 21 heart data for comparison. This is a major reference for cell-state, chromatin-accessibility and spatially resolved developmental comparisons. It is not, by itself, a causal perturbation map.
Source: https://www.nature.com/articles/s41586-026-11125-y
Search result available 2026-12-09; article details and supplementary tables must be audited before extracting individual gene edges.

### R02 — Human ventricular spatial atlas (Nature Communications, 2026)
Yao et al., published 23 June 2026, profiled 30 spatial sections from four fetal hearts at 8, 9, 10 and 15 PCW using Visium. 60,157 spots after QC were grouped into ten major compartments and eight ventricular subpopulations. The study identifies spatial gradients across endocardium-to-epicardium and regional programs in compact/trabecular myocardium, papillary muscle and atrioventricular plane. Ventricular endocardium served as a central hub in the inferred ventricular topology; pseudotime mirrored spatial graph depth. Left-end and right modules included ATP-metabolism/OXPHOS enrichment, while intermediate modules included endothelial/WNT/ECM programs. This supports a spatially localized metabolism axis, not direct proof that ATP drives lineage transitions.
DOI: 10.1038/s41467-026-74476-0
Source: https://www.nature.com/articles/s41467-026-74476-0

### R03 — Human heart spatial + single-cell atlas (Nature Genetics, 2025)
Lázár et al. mapped human heart development at 5.5–14 PCW using single-cell and spatial transcriptomics, resolving 31 coarse and 72 fine-grained cell states and anatomical niches including conduction/pacemaker, valve and atrial septum populations.
DOI: 10.1038/s41588-025-02352-6
Source: https://www.nature.com/articles/s41588-025-02352-6

### R04 — Mitochondrial maturation in hiPSC cardiomyocytes (2021)
PGC-1α knockdown impaired mitochondrial respiration; increasing PGC-1α promoted mitochondrial biogenesis and oxidative metabolism, and ERRα was required for the reported PGC-1α effects in the hiPSC-CM model. This is a model-specific metabolic maturation mechanism, not a universal embryonic ATP rule.
PMID: 34522716; DOI: 10.1016/j.gendis.2020.12.006
Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC8427271/

### R05 — Cell-type-specific CHD variants / cis-regulatory states (2026)
A 2026 study reports a single-cell multiomic human cardiac differentiation atlas combining histone marks and transcriptomes, prioritizing 610 CHD-associated noncoding variants in lineage/state-specific cis-regulatory elements; selected CRISPR knock-in variants altered nearby gene expression and impaired cardiac differentiation. This is particularly relevant to L0→L1→L2→L3 edges. Exact variant, locus, cell-state and perturbation details must be extracted from the paper and supplements before individual edges are promoted.
Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC13733902/

### R06 — Postnatal in-vivo functional genomics (2026)
A spatially guided postnatal mouse-heart atlas plus PIP-seq proof-of-principle candidate screen identified 21 functionally important maturation regulators among 50 candidates. This is postnatal mouse evidence and must not be merged unlabelled with embryonic human lineage evidence.
Source: https://www.nature.com/articles/s44161-026-00861-z

## 3. Architecture and node classes

L0 GENOME: variants, haplotypes, promoters, enhancers, silencers, 3D contacts.
L1 CHROMATIN: ATAC accessibility, histone marks, BAF remodelers, chromatin state.
L2 REGULATION: TF occupancy, TF co-occupancy, protein association, ligand/receptor signaling, target regulation.
L3 LINEAGE/SPACE: progenitor state, lineage ancestry, spatial compartment, cell-cell communication.
L4 BIOENERGETICS: glycolysis, TCA, OXPHOS, FA oxidation, mitochondrial biogenesis/dynamics, ATP/ADP/AMP, redox.
L5 PHENOTYPE: sarcomere, calcium handling, electrophysiology, chambers, septa, valves, vascular patterning.

Required node metadata: node ID; gene/feature; layer; species; genome build where applicable; developmental stage; anatomical region; cell type/state; assay; sample/donor/embryo; source accession; evidence state.

Required edge metadata: source; target; edge type; direction; stage; species; cell state; region; assay; perturbation/control; effect; source; confidence; limitation.

## 4. Edge types — do not collapse evidence

VARIANT_AFFECTS_CIS
CHROMATIN_STATE_AT_LOCUS
TF_BINDS_CIS
TF_CO_OCCUPIES_CIS
PROTEIN_ASSOCIATES
SIGNAL_MODULATES_CELL_STATE
TF_REGULATES_TARGET
ENHANCER_LINKED_TO_GENE
PERTURBATION_CHANGES_EXPRESSION
PERTURBATION_CHANGES_FATE
LINEAGE_ANCESTRY
SPATIAL_NEIGHBORHOOD
CELL_CELL_SIGNALING
GENE_REGULATES_METABOLIC_PROGRAM
METABOLIC_FLUX_SUPPORTS_FUNCTION
FUNCTIONAL_PHENOTYPE

Evidence strength is edge-specific. Co-expression, nearest-gene proximity, pseudotime, peak overlap and pathway membership cannot alone establish causality. Pseudotime is not lineage ancestry; spatial spots can contain multiple adjacent cells.

## 5. Research map: principal paths

A. Early specification:
WNT/NODAL/BMP context → mesoderm / TBXT-EOMES → MESP1-associated cardiac competence → chromatin and TF regulatory kernel → FHF/SHF progenitor programs.

B. Cardiac regulatory kernel:
GATA4, NKX2-5, TBX5, MEF2C, SRF, ISL1 and chromatin remodelers act in stage- and cell-state-specific combinations. Preserve RUN016/017 caveat: SMARCD3/BAF60C is not established as a universal obligatory physical bridge between ISL1 and BRG1.

C. Lineage and anatomical organization:
FHF/SHF progenitors contribute to distinct but interacting myocardial territories; endocardial, epicardial, neural crest, vascular and conduction populations contribute to the developing organ. A spatial atlas should map anatomical niches and cell-cell signaling, not just cell labels.

D. Metabolism/function:
Differentiation-associated PPARGC1A/ESRRA/NRF1 programs can connect mitochondrial biogenesis and OXPHOS to energetic support of contractile maturation in tested hiPSC models. Spatial human fetal atlas reports region-specific ATP-metabolism/OXPHOS enrichment. Keep metabolic association separate from direct lineage causality.

E. Disease genetics:
Noncoding CHD variants may act through cell-state-specific chromatin contexts. The map must connect variant → regulatory element → target gene → cell state → phenotype only when each edge has locus-level evidence.

## 6. Build order

1. Create source ledger and harmonize species/stage/sample metadata.
2. Create nodes and edge rows from paper figures, tables and supplementary data.
3. Overlay scRNA/snRNA with ATAC/histone marks only for matched or explicitly harmonized samples.
4. Anchor cell states to anatomy using spatial transcriptomics.
5. Add lineage ancestry only from lineage tracing or equivalent direct evidence; keep pseudotime separate.
6. Add metabolic measurements only when matched to stage/cell state; capture ATP, ADP, AMP, energy charge, OCR, ECAR, isotope tracing, mitochondrial mass/function and substrate.
7. Add variant-to-enhancer-to-gene edges from fine-mapped/perturbed loci, not nearest-gene guess alone.
8. Prioritize edges for timed perturbation and rescue experiments; no experiment is performed by this documentation update.

## 7. Priority audit modules

P1: MESP1, GATA4, NKX2-5, TBX5, ISL1, MEF2C, SMARCA4, SMARCD3.
P2: PPARGC1A, ESRRA, NRF1, TFAM, respiratory-chain genes, DNM1L, MFN1, MFN2, OPA1.
P3: TTN, MYH7, TNNT2, MYBPC3, RYR2, ATP2A2, PLN, SCN5A, GJA5, HCN4.
P4: NOTCH1, NFATC1, SOX9, WT1, TCF21, ALDH1A2, SOX10, FOXD3, TFAP2A.
P5: variant-specific CHD loci and cell-state-specific enhancer-to-gene links.

## 8. Validation and safety

- Cross-species comparisons require explicit stage mapping; PCW and mouse embryonic days are not interchangeable.
- Distinguish embryo/fetal, hiPSC-derived, organoid/cardioid, neonatal and adult models.
- Biological replicates are embryos/donors/samples, not individual cells.
- Control batch effects, dissociation artifacts, spatial spot mixtures and assay-specific biases.
- Do not claim expression levels, enrichment, causality or network centrality without actual data analysis.
- No patient-level data, no diagnosis/treatment, no clinical validation.
- ATP=1.696 (SIM) and KERR-ATP-ENERGY PAY/SAVE remain simulation-only; not biological measurements.
- USER-PROVIDED != VERIFIED; UNKNOWN_SOURCE=HOLD; PDPA_ZERO_STORE=TRUE.
- VERSION=NO_VERSION; ADD_MORE_NEVER_ERASE=TRUE; LIVE_SYNC=NOT_ENABLED.

END_OF_RECORD=G01-TC-020
