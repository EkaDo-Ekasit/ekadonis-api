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


## RUN022 — Living Heart Organism Cross-Link

- [Organism-first living heart synthesis](../../LIVING_HEART_ORGANISM_INTEGRATION_RUN022_2026-12-09.md)
- Room role in the living-heart model: mitochondrial genome and peptide-origin evidence; unresolved ORFs remain HOLD.
- References do not establish causality by themselves; attach source, species, tissue, stage, assay and evidence grade.
