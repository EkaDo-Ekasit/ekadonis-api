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


## RUN023 — Whole-organism Symphony

- [Audit and map](../../ORGAN_SYSTEM_SYMPHONY_AUDIT_RUN023_2026-12-09.md)
- Cell-time role: keep developmental, circadian, metabolic, immune, repair, injury, chronological and biological aging clocks distinct; attach collection time, timezone and phase metadata.
- Unresolved or source-less edges remain PENDING/HOLD.
