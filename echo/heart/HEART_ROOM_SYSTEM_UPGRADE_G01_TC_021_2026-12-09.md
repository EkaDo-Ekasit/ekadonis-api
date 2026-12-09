# HEART ROOM SYSTEM UPGRADE — G01-TC-021

Date: 2026-12-09
Room: echo/heart
Branch: n001-bridge-live
Version: NO_VERSION
Mode: RESEARCH_ONLY / SIMULATION_ONLY
Policy: ADD_MORE_NEVER_ERASE

## Upgrade delivered

1. Expanded the initial four gene clusters into 14 research modules spanning mesoderm, heart fields, chromatin, TF networks, chamber identity, trabeculation, OFT, endocardium/valves, epicardium, coronary vasculature, conduction/innervation, bioenergetics and contractile machinery.
2. Added 2026 CS12 human spatial transcriptomic + metabolomic evidence, 2026 4–20 PCW human fetal multiomic/niche atlas, 2026 time-resolved 400-gene cardioid CRISPR screen, ventricular spatial atlas and whole-embryo spatial references.
3. Added spatial niche and cell-cell communication as separate map dimensions from cell lineage ancestry.
4. Added stage-specific perturbation dependency as a required edge attribute.
5. Added evidence grades and a strict no-causality-from-coexpression/pseudotime/ligand-receptor prediction gate.
6. Kept ATP simulation variables separate from measured biological ATP and flux.

## Validation boundary

Research synthesis and schema/map specification only. No raw data downloaded/reprocessed, no independent statistical reanalysis, no experiment, clinical validation, deployment, live sync or main-branch write.

## Next gate

Extract exact source supplement rows and construct the M01–M14 evidence edge table with species, stage, region, cell state, assay and replicate provenance.

END=G01-TC-021
