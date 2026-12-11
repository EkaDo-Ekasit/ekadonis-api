# Genome & Epigenome Atlas

Atlas: N001-HUMAN-CELL-TIME-ORGAN-ATLAS
Mode: SIMULATION_ONLY
Version: NO_VERSION
Rule: ADD_MORE_NEVER_ERASE

## Scope
Nuclear and mitochondrial reference genomes, genome annotation, regulatory elements, DNA methylation, histone modifications, chromatin accessibility and noncoding RNA.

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
- Genome and epigenome: retain reference assembly, nuclear/mtDNA, cis-regulatory, chromatin, species and NUMT evidence. Only source-graded molecular links may connect to cardiac cell state.
- Do not infer causality from association; unresolved or source-less edges remain PENDING/HOLD.


## RUN023 — Whole-organism Symphony

- [Audit and map](../../ORGAN_SYSTEM_SYMPHONY_AUDIT_RUN023_2026-12-09.md)
- Genome/epigenome role: retain reference assembly, nuclear/mtDNA, cis-regulatory, chromatin, species and NUMT evidence. Molecular links to cardiac cell state require source-specific context.
- Unresolved or source-less edges remain PENDING/HOLD.
