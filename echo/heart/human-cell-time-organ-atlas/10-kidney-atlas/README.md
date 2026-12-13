# N001 — Human Kidney Tissue Knowledge Atlas

EVENT = KIDNEY_TISSUE_ATLAS_ADDITION
MODE = SIMULATION_ONLY
VERSION = NO_VERSION
RULE = ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION = TRUE

## Purpose
A source-traceable research atlas of human kidney tissue: regional anatomy, nephron segments, glomerular filtration barrier, tubular epithelial populations, renal vasculature, interstitium, immune and neural niches, collecting system and integrated renal physiology. It is a knowledge architecture, not a validated physiological digital twin, diagnostic instrument, treatment protocol, transplant decision tool or biological execution record.

## Anatomical scope
Paired retroperitoneal kidneys; fibrous capsule; cortex; outer and inner medulla; renal pyramids and papillae; renal columns; renal sinus; minor/major calyces; renal pelvis; ureter; hilum. Cortex contains renal corpuscles and convoluted tubules; medulla contains loops of Henle and collecting ducts. Regional and individual variation must remain explicit.

## Nephron and vascular topology
Afferent arteriole → glomerular capillary tuft → efferent arteriole → peritubular capillaries (cortical nephrons) or vasa recta (juxtamedullary nephrons). Filtrate: Bowman's space → proximal tubule → thin/thick limbs of loop of Henle → distal convoluted tubule → connecting tubule/collecting duct → papillary ducts → calyces → pelvis → ureter. Vascular and tubular paths are linked but not conflated.

## Tissue architecture
- Renal corpuscle: fenestrated glomerular endothelium, glomerular basement membrane (GBM), podocyte foot processes/slit diaphragm, mesangial cells and Bowman's capsule.
- Tubular epithelium: segment-specific polarity, transporters, mitochondria and apical specializations.
- Interstitium: extracellular matrix, fibroblast/pericyte-like stromal cells, capillaries, resident and recruited immune cells, nerves.
- Collecting system: collecting ducts and papillary ducts transition to urothelial-lined calyces/pelvis/ureter; do not treat these as nephron tubules.

## Cell populations (human reference; context matters)
Podocytes; glomerular endothelial cells; mesangial cells; parietal epithelial cells; proximal tubule S1/S2/S3 cells; thin-limb epithelial cells; thick ascending limb cells; macula densa; distal convoluted tubule cells; connecting-tubule and collecting-duct principal cells; intercalated cells (A/B and non-A/non-B states); loop/collecting duct stromal and vascular cells; pericytes; fibroblasts; resident/recruited macrophages and other leukocytes; endothelial cells; smooth muscle; renal nerves and glia. Single-cell clusters and marker expression do not by themselves prove lineage or stable function.

## Core physiology represented
Glomerular ultrafiltration; selective tubular reabsorption and secretion; water, sodium, potassium, chloride, bicarbonate, calcium, phosphate and magnesium handling; urinary acidification; countercurrent multiplication/exchange and urine concentration; renin release/RAAS; erythropoietin production; activation of vitamin D to calcitriol; renal gluconeogenesis and metabolic roles. Rates and thresholds require a defined population, assay, segment and physiological state.

## Evidence and safety gates
SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD
- USER_PROVIDED != VERIFIED
- ASSOCIATION != CAUSATION
- PRECLINICAL != CLINICAL
- SIMULATION != BIOLOGICAL_EXECUTION
- UNKNOWN_SOURCE = HOLD
- Human, mouse and other species remain separate evidence strata.
- Healthy, injured, fibrotic, diabetic, transplant and developmental samples remain separate states.
- No patient data, private provider payloads, credentials or inferred diagnoses.
- No claim of tissue regeneration, organ printing, transplantation readiness or clinical validation.

## Files
- kidney-cell-atlas.json
- kidney-regional-anatomy.json
- glomerular-barrier-nephron-physiology.json
- renal-vascular-interstitium-immune.json
- kidney-crosslinks.json
- evidence-ledger.md
- external-research-synthesis.md
- unknown-hold.md
- ../../../../schemas/kidney-tissue-atlas-record.schema.json
- ../../../../tools/audit_kidney_tissue_atlas.py
- ../../../../tests/test_kidney_tissue_atlas.py

## HIPPOCAMPUS relationship
Use provenance, source discovery, duplicate-candidate separation, conflict tracking and human-reviewed consolidation. Pattern completion is retrieval support only; inferred fields remain labelled and never auto-promote to verified.

## Preservation
This is an additive tenth organ-domain module after Liver, Esophagus and Large Intestine. Six shared rooms and all earlier organ modules remain intact. No numbered version is assigned; additions are append-only.
