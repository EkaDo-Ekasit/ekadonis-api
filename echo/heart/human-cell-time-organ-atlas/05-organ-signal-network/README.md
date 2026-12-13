# Organ–Signal Network

Atlas: N001-HUMAN-CELL-TIME-ORGAN-ATLAS
Mode: SIMULATION_ONLY
Version: NO_VERSION
Rule: ADD_MORE_NEVER_ERASE

## Scope
Cross-organ endocrine, neural, immune and metabolic signaling linking gut, liver, kidney, heart and hippocampus; include receptor, hormone, cytokine and laboratory context.

## Files
- nodes.json — room node inventory.
- crosslinks.json — typed relationships to this and other rooms.
- evidence-ledger.md — public source register and limitations.

## Integration contract
Use stable uppercase IDs. Each relationship must state its type, evidence reference and whether it is established physiology, review-level synthesis or a hypothesis. Attach species, tissue/cell type, assay and temporal context where available. Unknown terms stay HOLD. No causal inference from correlation.

## Parent index
[Six-room architecture](../SIX_ROOM_ARCHITECTURE.md)


## RUN023 — Whole-organism Symphony

- [Audit and map](../../ORGAN_SYSTEM_SYMPHONY_AUDIT_RUN023_2026-12-09.md)
- Organ–signal role: coordinate heart↔lung/kidney/brain/liver/gut/bone/muscle/adipose and immune/lymphatic axes; record mediator, direction, tissue, species, assay and physiological state.
- Unresolved or source-less edges remain PENDING/HOLD.
