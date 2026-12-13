# N001 — Liver Knowledge Atlas

EVENT = LIVER_ATLAS_ADDITION
MODE = SIMULATION_ONLY
VERSION = NO_VERSION
RULE = ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION = TRUE

## Purpose
A source-traceable, human-liver research atlas connecting gross anatomy, hepatic microcirculation, lobular zonation, bile transport, cell populations, metabolism, immune niches, injury responses and regeneration. It is an evidence-organizing specification, not a physiological digital twin, diagnostic tool, treatment protocol, clinical workflow or wet-lab execution record.

## Scope
1. Gross anatomy and vascular inflow/outflow.
2. Classic hepatic lobule, portal lobule and Rappaport acinus as complementary structural views.
3. Portal-to-central blood flow and counter-directional bile flow.
4. Hepatocytes, cholangiocytes, liver sinusoidal endothelial cells (LSECs), Kupffer cells, hepatic stellate cells (HSCs), portal fibroblasts, vascular cells and recruited/resident immune populations.
5. Metabolic functions: carbohydrate, lipid, amino-acid/urea, plasma-protein/coagulation, bile-acid/bilirubin and xenobiotic biotransformation.
6. Spatial zonation, cell-cell signalling, injury, repair, regeneration and fibrosis as distinct states with context-specific evidence.
7. Cross-room references to the six existing Human Cell Time Organ Atlas rooms.

## Files
- `liver-cell-atlas.json`: cell classes and function annotations.
- `liver-zonation-flow-model.json`: structural compartments, flow directions and zone context.
- `liver-crosslinks.json`: typed, directional, non-causal cross-room hypotheses.
- `evidence-ledger.md`: source register, evidence scope and limitations.
- `external-research-synthesis.md`: external research synthesis.
- `unknown-hold.md`: unresolved claims and required verification.
- `../../../../schemas/liver-atlas-record.schema.json`: shared record contract.
- `../../../../tools/audit_liver_atlas.py`: offline structural audit.
- `../../../../tests/test_liver_atlas.py`: synthetic audit tests.

## Core structural model
- Portal tract: portal venule + hepatic arteriole + bile duct(ule), with connective tissue and variable accompanying lymphatic/nerve structures.
- Sinusoid: mixed portal-venous and arterial blood travels toward the central vein; LSECs line the sinusoid; Kupffer cells are resident macrophages; HSCs occupy the perisinusoidal space of Disse.
- Hepatocyte plates are polarized; canaliculi collect bile between adjacent hepatocytes.
- Blood flow is portal-to-central; bile flow is toward the portal duct system (opposite direction at the lobular scale).

## Zonation caution
Zone 1 is periportal and receives relatively oxygen/nutrient-rich inflow; zone 3 is pericentral and receives relatively lower oxygen; zone 2 is intermediate. Functional gradients vary by species, donor, disease, time, assay and spatial resolution. The 2026 live-donor human spatial atlas reports human-specific zonation patterns and warns against directly transferring mouse zonation maps to humans. Treat any gene/pathway-to-zone assignment as source-scoped, not universal.

## Evidence and safety gates
SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD

- USER_PROVIDED != VERIFIED
- ASSOCIATION != CAUSATION
- PRECLINICAL != CLINICAL
- BIOMARKER != ORGAN_FUNCTION
- SIMULATION != BIOLOGICAL_EXECUTION
- UNKNOWN_SOURCE = HOLD
- A liver enzyme result, imaging finding or biomarker is not a complete measure of liver function.
- No patient-specific data, credentials, private provider payloads or health records are copied into public GitHub.
- No diagnostic, therapeutic, prognostic, supplement, dosing or clinical decision rules are produced here.
- Regeneration is not equivalent to guaranteed recovery; chronic injury, fibrosis, vascular and biliary contexts matter.

## HIPPOCAMPUS integration
HIPPOCAMPUS provides source discovery, context, duplicate-candidate separation, association, conflict tracking, provenance and human-reviewed consolidation. It does not establish biological causality. Pattern completion may retrieve a candidate relation but must label missing fields and inferred content.

## Preservation
No existing room or source record is overwritten. This is an additive seventh organ-domain module alongside the existing six shared rooms; the six-room architecture remains historically named and preserved.
