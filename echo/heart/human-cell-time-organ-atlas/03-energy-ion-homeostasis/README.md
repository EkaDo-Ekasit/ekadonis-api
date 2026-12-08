# Energy & Ion Homeostasis

Atlas: N001-HUMAN-CELL-TIME-ORGAN-ATLAS
Mode: SIMULATION_ONLY
Version: NO_VERSION
Rule: ADD_MORE_NEVER_ERASE

## Scope
Cellular substrate use, redox couples, oxidative phosphorylation, adenylate energy state, phosphate/proton balance and sodium, potassium and calcium gradients.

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
- Relation: ANALOGY_ONLY_HOLD. BTC is not ATP, cellular energy, an ion, a metabolite, a redox cofactor or a measure of bioenergetic state.
- Do not convert BTC prices, satoshis, hash rate or transaction counts into biological units.
