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

## BTC HAGFISH cross-domain boundary — 2026-12-09
- [NEBULA BTC HAGFISH specification](../../../../research/btc/NEBULA_BTC_HAGFISH_001.md)
- Relation: TIMESTAMP_METADATA_ONLY. Exchange timestamps and block times are not circadian phase, developmental age, or biological-clock measurements.
- Preserve UTC and local timezone explicitly; do not infer physiological time from network timestamps.
