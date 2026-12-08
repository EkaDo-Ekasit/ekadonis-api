# Mitochondrial Peptide Atlas

Atlas: N001-HUMAN-CELL-TIME-ORGAN-ATLAS
Mode: SIMULATION_ONLY
Version: NO_VERSION
Rule: ADD_MORE_NEVER_ERASE

## Scope
Mitochondrial-derived peptides (MDPs), short ORFs, peptide sequence provenance, mtDNA translation code, tissue distribution, assay and evidence grade.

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
- Relation: NO_DIRECT_BIOLOGICAL_LINK. BTC is not a mitochondrial-derived peptide, peptide sequence, mtDNA product, or mitochondrial metabolite.
- Keep all BTC observations outside the biological peptide dataset. Analogy is not equivalence.
