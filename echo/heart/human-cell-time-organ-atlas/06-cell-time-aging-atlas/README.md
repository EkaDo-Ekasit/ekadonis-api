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


## N001 Time Gate — software-only reference

Do not equate this unitless application gate with circadian, developmental, metabolic, immune, repair or aging clocks. Biological timing requires its own source clock, timezone/phase metadata, sample context and unit.

- Canonical interval: `11.60 <= t <= 11.70` (inclusive); default `t=11.67`.
- Unit: `UNKNOWN`; all fixtures are synthetic software tests, not biological or physical measurements.
- [Synthetic test matrix](../../../../research/time/N001_TIME_GATE_TEST_MATRIX.json)
- [Time Gate specification](../../../../research/time/README.md)
- Room routing record: [N001_TIME_GATE_SIX_ROOM_ROUTING.json](../../../../research/time/N001_TIME_GATE_SIX_ROOM_ROUTING.json)

This is an additive documentation pointer only. It creates no biological cross-link, causal claim, clinical inference or runtime room installation.

## HIPPOCAMPUS shared memory reference — 2026-12-09

This room is connected to the NEBULA HIPPOCAMPUS conceptual memory layer for source discovery, context, association, provenance, conflict handling and human-reviewed consolidation.

Preserve time units, sampling interval, developmental stage, circadian context and age definition. Unitless application parameters must not be reinterpreted as biological or physical clock time.

Canonical design and connector contract are maintained in [Draft PR #85](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/85) and [Draft PR #86](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/86). These links are review references until merged. Routing is metadata-only; no automatic fanout, clinical validation, biological simulation or private-data export is implied.

Governance: ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; USER_PROVIDED != VERIFIED; UNKNOWN_SOURCE = HOLD.
