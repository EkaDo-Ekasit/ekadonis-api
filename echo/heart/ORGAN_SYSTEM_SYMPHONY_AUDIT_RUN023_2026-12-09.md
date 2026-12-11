# NEBULA N-001 — Heart / Mitochondria / Energy / Whole-Organism Symphony Audit
Run: RUN023 / G01-TC-023
Date: 2026-12-09 (Asia/Bangkok)
Repository: EkaDo-Ekasit/ekadonis-api
Branch: n001-organ-system-symphony-audit-20261209
Base: n001-bridge-live
Mode: RESEARCH_ONLY / SIMULATION_ONLY
Version: NO_VERSION
Policy: ADD_MORE_NEVER_ERASE / VERIFY_BEFORE_INTEGRATION

## 1. Purpose
Audit the mutual relationships among the Heart room, the six Human Cell-Time-Organ Atlas rooms, mitochondria, cellular energy/ions, organelle networks, and whole-body organ systems. This is a read-only audit of existing room artifacts plus a source-backed synthesis. It does not assume that a conceptual edge is causal or that every room is already synchronized at runtime.

## 2. Inspected internal scope
Read back on `n001-bridge-live`:
- `echo/heart/README.md`, `HEART-RESEARCH-UPDATE-001.md`
- Atlas root README and six child-room READMEs
- Six `nodes.json` files and six `crosslinks.json` files
- `GLOBAL_CROSS_ROOM_REGISTRY.json`, `GLOBAL_RELATIONSHIP_AUDIT.json`, `GLOBAL_REGISTRY_SCHEMA.md`, `PRIMARY_EVIDENCE_AUDIT.json`
- Discussion boards: GitHub issues #3, #4, #9 and their comments
- Related open PR records #101, #102, #103 and #112

The current six-room architecture is:
01 Genome & Epigenome; 02 Mitochondrial Peptide; 03 Energy & Ion Homeostasis; 04 Organelle & Vesicle; 05 Organ–Signal; 06 Cell Time & Aging.

## 3. Structural audit results
Current read-back counts:
- Global registry: 263 nodes, 175 relationships, 135 sources.
- Six local room node files: 113 entries (14, 16, 21, 19, 26, 17); all 113 local IDs are present in the registry.
- Six local room crosslink files: 263 edge records.
- Registry node IDs: 263 unique; duplicate node IDs = 0.
- Registry relationship IDs: 175 unique; duplicate relationship IDs = 0.
- All 175 global registry relationships resolve their from/to endpoints against the global node registry.
- All registry source IDs referenced by those 175 relationships resolve; 14 registry relationships have no source_id assigned.
- Exact normalized signature comparison (from_node_id + to_node_ids + relation type) found 49 shared relationships between the local crosslink files and the global registry. There are 136 unique local signatures not represented in the global registry and 126 global registry signatures not represented in the six local crosslink files. The six local files contain repeated signatures across rooms; keep room-local copies and provenance rather than deduplicating destructively.
- The older `GLOBAL_RELATIONSHIP_AUDIT.json` still describes its earlier 113-node / 49-relationship scope and 12 audited relationships. It is stale relative to the current 263-node / 175-relationship registry and must not be used as a full current audit receipt.
- Local crosslink endpoint check found 8 distinct unresolved endpoint identifiers (including one absent from_node_id and several non-registered IDs) across 69 edge records. These include non-core carbon/photosynthesis, noble-gas, erbium and synthetic software-QC references. Do not auto-create biological nodes for these; route each to the correct domain namespace or HOLD.
- Local crosslink source coverage: 92 of 263 edge records have no source_id; one repeated synthetic source ID (`SYNTH-N001-NOBLE-GAS-ROBUSTNESS-2026-12-08`) is not present in the registry source list. Do not upgrade such links to source-verified.

## 4. Key scientific and semantic findings
### 4.1 Heart as a living organ
The heart is a living organ composed of living cells. Cardiomyocytes, endothelial/endocardial cells, fibroblasts, vascular/mural cells, immune cells, conduction cells and stromal niches have different roles. Organ function emerges from their coordinated activity and whole-body support. The heart is not a separate taxonomic organism.

### 4.2 Mitochondria ↔ energy ↔ contraction and ion balance
Mitochondria support ATP production, redox and calcium signaling, lipid/haem/iron-sulfur metabolism, and stress responses. Cardiac ATP demand includes myosin ATPase, SERCA, Na+/K+-ATPase and other transport/maintenance costs. Phosphocreatine/creatine kinase provides rapid energy buffering. Glycolysis and oxidative phosphorylation are complementary and stage-/state-dependent; do not encode a universal fixed substrate ratio.
Mitochondrial quality control includes protein chaperones/proteases, dynamics and mitophagy. Damaged mitochondria can alter ROS, inflammation, cell death and tissue remodeling. MAM is an ER–mitochondria contact domain, not a separate organelle.

### 4.3 Whole-body organ symphony (bidirectional, context-dependent)
- Lung ↔ heart: pulmonary gas exchange supplies oxygen and removes CO2; pulmonary vascular pressure/afterload and ventilation-perfusion state feed back on right-heart workload.
- Kidney ↔ heart: perfusion, sodium/water balance, electrolytes, RAAS/SNS/ADH and natriuretic peptides couple circulation and renal handling. Bone-derived FGF23 acts on renal FGFR/α-Klotho to regulate phosphate and active vitamin D; preserve the original KIDNEY→FGF23 edge as HOLD and retain the better-supported BONE_OSTEOCYTE→FGF23 and FGF23→KIDNEY directions.
- Brain ↔ heart: autonomic sympathetic/parasympathetic tone, baroreflexes and cerebral perfusion regulate rate, vascular tone and cardiac output; cardiac output and circulating signals reciprocally affect brain perfusion and function.
- Liver ↔ heart: liver provides and processes glucose, fatty acids, ketones, lactate, lipoproteins and acute-phase proteins; congestion and perfusion changes can alter hepatic function. CRP is primarily a hepatic acute-phase protein, not a direct ATP or heart-function measurement.
- Gut ↔ liver ↔ heart: nutrient absorption, portal delivery, microbial metabolites and mucosal/immune signals can affect systemic metabolism and cardiovascular physiology. Distinguish host from microbial metabolism.
- Skeletal muscle/adipose ↔ heart: myokines/adipokines, insulin sensitivity, substrate availability and exercise state influence cardiometabolic demand; do not infer a particular mediator without source-specific evidence.
- Bone ↔ kidney ↔ heart: phosphate, FGF23, Klotho, PTH and vitamin D connect mineral metabolism with renal and cardiovascular physiology; do not turn association into direct cardiac causation.
- Immune/lymphatic ↔ heart: immune-cell metabolism, cytokines, endothelial/lymphatic function, fluid clearance and tissue repair influence cardiac homeostasis and remodeling. Lymphatic drainage is a clearance/transport system, not a substitute for blood perfusion.
- Adrenal/endocrine ↔ heart: catecholamines, cortisol, aldosterone and thyroid hormones influence chronotropy, vascular tone, volume and metabolic demand; retain hormone, receptor, tissue and timing distinctions.

### 4.4 Six-room responsibilities
01 Genome/Epigenome: reference assembly, nuclear/mtDNA, regulatory elements, transcription, species and NUMT boundaries.
02 Mitochondrial Peptide: MT-RNR1/MT-RNR2 MDP claims, translation, peptide assay, tissue distribution and NUMT/paralog evidence; genomic origin remains HOLD until exclusion/alignment gates pass.
03 Energy/Ion: substrate use, glycolysis/TCA/OXPHOS, ATP/ADP/AMP, phosphate, redox, O2, ROS, H+, Na+, K+, Ca2+ and compartment-specific gradients.
04 Organelle/Vesicle: mitochondria–ER/MAM, lysosome/autophagy/mitophagy, Golgi and EV trafficking. MVB→exosome remains HOLD without endosomal biogenesis evidence.
05 Organ–Signal: heart/lung/kidney/brain/liver/gut/bone/adipose/skeletal muscle/immune/lymphatic/adrenal axes; record source, target, mediator, direction, species, tissue, assay and state.
06 Cell Time/Aging: developmental, circadian, metabolic, immune, repair, injury and chronological/biological aging clocks remain distinct.

## 5. Domain firewalls
- Human-cell energy metabolism is not plant oxygenic photosynthesis. Calvin–Benson/Chloroplast/O2 evolution data may be retained as external comparative or methods references, not as human pathways.
- Gut microbial hydrogenase is microbial evidence, not host mitochondrial H2 production.
- Noble gases and erbium industrial/material datasets are not biological organelle contents or human metabolites. Keep them in separate material/element reference namespaces.
- Synthetic software fixtures and QC tests are not empirical biology.
- MDP candidate locus, peptide detection, translation, secretion, EV cargo and clinical effect are separate evidence gates.
- KERR-ATP-ENERGY `ATP=1.696 (SIM)` remains a conceptual simulation variable; it is not biological ATP concentration, flux or cellular energy charge.

## 6. Evidence anchors from external literature
- Che et al., Signal Transduction and Targeted Therapy (2026), organ cross-talk review: heart–kidney, heart–lung, heart–liver and brain/gut/liver axes. https://www.nature.com/articles/s41392-025-02329-1
- Heart-derived factors and organ cross-talk, Journal of Physiology (issue date 2026): cardiac endocrine signals including ANP/BNP and heart-to-kidney/adrenal/brain and metabolic tissues. https://pmc.ncbi.nlm.nih.gov/articles/PMC13481016/
- Steinbach et al., AJP Heart (2026), heart–kidney–brain cross-talk: hemodynamic, neurohormonal, inflammatory and oxidative-stress pathways. https://journals.physiology.org/doi/full/10.1152/ajpheart.90327.2026
- Ravindran & Gustafsson, Nature Reviews Cardiology (2025), cardiomyocyte mitochondrial quality control, proteostasis, mitophagy, ROS and aging. https://www.nature.com/articles/s41569-025-01142-1
- Cardiac intermediary metabolism in heart failure, Nature Reviews Cardiology (2025): substrate use, mitochondrial dysfunction and metabolic flexibility. https://www.nature.com/articles/s41569-025-01166-7
- ESC Heart Failure Association scientific statement (2025), immune activation ↔ metabolism in heart failure. https://academic.oup.com/eurjhf/article/27/9/1700/8468047
- Metabolic and immune crosstalk in cardiovascular disease, Circulation Research (2025): endothelial, lymphatic and immune contributions. https://pubmed.ncbi.nlm.nih.gov/40403115/

## 7. Symphony map semantics
The accompanying Mermaid map is a navigation model. Arrows mean a documented physiological interface or research relationship, not automatic direct causation. Feedback loops are intentionally bidirectional. Every promoted edge needs source_id, mediator, tissue/cell type, species, assay, temporal state and evidence grade. Use HOLD where any of these are unresolved.

## 8. Actionable audit priorities (no destructive edits)
P0: reconcile 263 local edge records against 175 registry relationships; update the stale relationship audit only after resolving the 136 local-only and 126 registry-only signatures.
P0: resolve the 8 endpoint identifier issues and the absent from_node_id; do not auto-register material/software fixtures as human biology.
P1: assign source IDs or explicit structural-only/HOLD status to 92 source-less local edge records; register or HOLD the repeated synthetic source identifier.
P1: expand heart–lung, heart–brain, heart–liver, gut–liver–heart, bone–kidney–heart, immune–lymphatic and muscle/adipose–heart edges with source-specific evidence.
P1: separate host, microbial, plant, material/industrial and synthetic-software namespaces.
P2: add temporal and physiological state metadata (species, developmental stage/age, tissue, cell type, feeding/exercise state, oxygenation, injury/challenge, circadian phase, assay) to the relevant edges.

## 9. Validation boundaries
This run performed GitHub file read-back and structural comparison of JSON artifacts. It did not download or reprocess raw omics data, run a biological flux analysis, execute wet-lab experiments, validate a causal graph, establish clinical validity, alter provider permissions, send private data, activate live synchronization, merge branches or deploy software. GitHub Actions for this new audit head were not checked at the time of authoring.

## 10. Preservation
`ADD_MORE_NEVER_ERASE`; `VERIFY_BEFORE_INTEGRATION`; `UNKNOWN_SOURCE=HOLD`; `SIMULATION_ONLY`; `NO_VERSION`; `PDPA_ZERO_STORE`. The original edges and unresolved records are preserved. This report does not authorize deletion or automatic promotion.
