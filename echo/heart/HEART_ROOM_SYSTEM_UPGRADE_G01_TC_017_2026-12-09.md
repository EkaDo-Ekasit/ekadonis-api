# HEART ROOM SYSTEM UPGRADE RECEIPT — G01-TC-017

Date: 2026-12-09
Project: NEBULA N-001
Room: echo/heart
Branch: n001-bridge-live
Version: NO_VERSION
Mode: RESEARCH_ONLY / SIMULATION_ONLY
Policy: ADD_MORE_NEVER_ERASE

## Upgrade delivered in this research turn

1. Added evidence ontology separating protein interaction, DNA occupancy, co-occupancy, chromatin accessibility, histone/enhancer marks, enhancer function, RNA expression, perturbation response and lineage/fate.
2. Added minimum assertion metadata: gene/locus, species, stage, cell model, tissue, assay, sample, perturbation, control, effect, source, limitation and evidence status.
3. Added explicit context separation for mouse embryo, mouse ESC-derived CPC, human hiPSC-derived CPC, fetal heart and adult heart.
4. Added a gene-by-gene evidence matrix as the next research gate; no missing entries are inferred.
5. Reconciled the current external literature with RUN016 and preserved its GEO mapping corrections and ISL1–BRG1/BAF60C mechanism boundary.
6. Updated the heart research index and room layer to point to RUN017.

## Current evidence boundary

Public literature was reviewed and synthesized. No raw sequencing data were downloaded or reanalyzed. No experiments, clinical validation, workflow execution, live synchronization, or deployment occurred. This is a branch-scoped documentation/system-specification upgrade only.

## Next gate

Complete the locus-by-locus evidence matrix with assay/sample metadata, then separately validate any candidate causal edges. Keep unknown sources and unresolved gene-to-assay mappings on HOLD.

END=G01-TC-017-SYSTEM-UPGRADE
