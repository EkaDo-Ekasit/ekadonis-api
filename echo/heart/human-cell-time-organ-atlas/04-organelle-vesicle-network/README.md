# Organelle & Vesicle Network

Atlas: N001-HUMAN-CELL-TIME-ORGAN-ATLAS
Mode: SIMULATION_ONLY
Version: NO_VERSION
Rule: ADD_MORE_NEVER_ERASE

## Scope
Mitochondria, ER, MAM/contact sites, Golgi, endosome, lysosome, extracellular vesicles and vesicle trafficking; distinguish vesicles from organelles and EV subtypes.

## Files
- nodes.json — room node inventory.
- crosslinks.json — typed relationships to this and other rooms.
- evidence-ledger.md — public source register and limitations.

## Integration contract
Use stable uppercase IDs. Each relationship must state its type, evidence reference and whether it is established physiology, review-level synthesis or a hypothesis. Attach species, tissue/cell type, assay and temporal context where available. Unknown terms stay HOLD. No causal inference from correlation.

## Parent index
[Six-room architecture](../SIX_ROOM_ARCHITECTURE.md)


## RUN022 — Living Heart Organism Cross-Link

- [Organism-first living heart synthesis](../../LIVING_HEART_ORGANISM_INTEGRATION_RUN022_2026-12-09.md)
- Room role in the living-heart model: organelle contacts, ER/MAM, vesicle trafficking and extracellular-vesicle evidence.
- References do not establish causality by themselves; attach source, species, tissue, stage, assay and evidence grade.
