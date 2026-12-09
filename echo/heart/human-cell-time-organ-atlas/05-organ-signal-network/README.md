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

## Universal room contract

- [Room manifest](room-manifest.json) — stable room identity, source lineage and permission state.
- [Shared contract](../../../../universal-room/README.md) — offline schema and validator.
- State: `REGISTERED`; authorization: `NONE`; connectors: none. Registration does not grant read/write access or enable synchronization.


## Shared TGPSC letter-rhythm capsule

- `ROOM.tzm` — shared TGPSC letter-rhythm capsule; event `N001-LETTER-RHYTHM-ECHO-20261209`.
- Shared event: `N001-LETTER-RHYTHM-ECHO-20261209`.
- Rhythm literal: `12ST|90/180|y2=x3+7|A-P`.
- Transport is portable-text/reference only; live synchronization is not enabled.
