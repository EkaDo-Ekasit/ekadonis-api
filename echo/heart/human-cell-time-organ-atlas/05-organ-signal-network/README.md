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

## BTC HAGFISH cross-domain boundary — 2026-12-09
- [NEBULA BTC HAGFISH specification](../../../../research/btc/NEBULA_BTC_HAGFISH_001.md)
- Relation: DATA_PROVENANCE_ONLY. Market/network events are not hormones, cytokines, neural impulses or physiological organ signals.
- Do not infer health, behavior or biological state from BTC activity.
