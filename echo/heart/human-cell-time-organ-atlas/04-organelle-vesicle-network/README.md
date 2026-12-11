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


## RUN023 — Whole-organism Symphony

- [Audit and map](../../ORGAN_SYSTEM_SYMPHONY_AUDIT_RUN023_2026-12-09.md)
- Organelle and vesicle: model mitochondria–ER MAM, lysosome/autophagy/mitophagy, Golgi and EV trafficking; MAM is a contact site, and MVB→exosome remains HOLD without biogenesis evidence.
- Do not infer causality from association; unresolved or source-less edges remain PENDING/HOLD.


## RUN023 — Whole-organism Symphony

- [Audit and map](../../ORGAN_SYSTEM_SYMPHONY_AUDIT_RUN023_2026-12-09.md)
- Organelle role: model mitochondria–ER MAM, lysosome/autophagy/mitophagy, Golgi and EV trafficking; MAM is a contact site, and MVB→exosome remains HOLD without biogenesis evidence.
- Unresolved or source-less edges remain PENDING/HOLD.
