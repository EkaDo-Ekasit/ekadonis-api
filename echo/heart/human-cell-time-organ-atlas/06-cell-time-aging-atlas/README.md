# Cell Time & Aging Atlas

Atlas: N001-HUMAN-CELL-TIME-ORGAN-ATLAS
Mode: SIMULATION_ONLY
Version: NO_VERSION
Rule: ADD_MORE_NEVER_ERASE

## Scope
Represent developmental, circadian, metabolic, immune, repair and aging clocks as distinct, interacting time dimensions with explicit sample timing and context.

## Files
- nodes.json — clock and temporal metadata inventory.
- crosslinks.json — typed temporal relationships.
- evidence-ledger.md — public sources and limitations.

Do not collapse six clocks into one age value. Record timezone, collection time, zeitgeber time or clock phase where available, feeding/fasting state, challenge/injury timing, tissue, cell type, species and assay. Chronological age is not biological age.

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
