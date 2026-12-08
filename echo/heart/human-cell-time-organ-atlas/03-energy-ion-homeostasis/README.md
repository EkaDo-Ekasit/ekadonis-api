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


## N001 Time Gate — software-only reference

This scalar is not energy, ATP, redox potential, ion concentration, proton motive force or a thermodynamic time measurement. No conversion to physical units is defined.

- Canonical interval: `11.60 <= t <= 11.70` (inclusive); default `t=11.67`.
- Unit: `UNKNOWN`; all fixtures are synthetic software tests, not biological or physical measurements.
- [Synthetic test matrix](../../../../research/time/N001_TIME_GATE_TEST_MATRIX.json)
- [Time Gate specification](../../../../research/time/README.md)
- Room routing record: [N001_TIME_GATE_SIX_ROOM_ROUTING.json](../../../../research/time/N001_TIME_GATE_SIX_ROOM_ROUTING.json)

This is an additive documentation pointer only. It creates no biological cross-link, causal claim, clinical inference or runtime room installation.

## HIPPOCAMPUS shared memory reference — 2026-12-09

This room is connected to the NEBULA HIPPOCAMPUS conceptual memory layer for source discovery, context, association, provenance, conflict handling and human-reviewed consolidation.

Store values with units, compartments, species, method and timepoint. Separate measured values, published estimates, derived calculations and synthetic fixtures; do not infer ATP or ion flux from indirect markers alone.

Canonical design and connector contract are maintained in [Draft PR #85](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/85) and [Draft PR #86](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/86). These links are review references until merged. Routing is metadata-only; no automatic fanout, clinical validation, biological simulation or private-data export is implied.

Governance: ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; USER_PROVIDED != VERIFIED; UNKNOWN_SOURCE = HOLD.
