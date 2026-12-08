# NEBULA N-001 — Developmental lineage research

This folder contains source-backed documentary research and cross-link candidates
for the integrated axis:

`Glucose × O2 × Blood Flow × Cell Lineage × Time × Space`

## Files
- `NEBULA_N001_SLPM_CARDIAC_VASCULAR_TIME_SPACE_ECHO_2026-12-08.md`
  Research synthesis covering foregut/splanchnic mesoderm, WNT2+ CPP lineage,
  lateral-plate vasculogenesis, human cardiac spatial atlases and mitochondrial
  maturation. Includes existing species-specific nucleotide audit status.
- `NEBULA_N001_LINEAGE_TIME_SPACE_CROSSLINK_MAP_2026-12-08.tsv`
  Documentary graph edges and explicit HOLD rows. It is not a feature-coordinate
  table and does not assert new genomic positions.

## Cross-link rules
- Preserve species and assembly: mouse mm9 / GCF_000001635.18 is separate from
  human GRCh38.p12 / GCF_000001405.38.
- Require source accession, exact source file and SHA-256, coordinate convention,
  feature ID, exact reference sequence validation, sample/time/space metadata,
  and reviewer receipt before creating a feature-level biological edge.
- BED is 0-based half-open; GFF/GTF is 1-based closed.
- Spatial proximity, gene expression, peak overlap and candidate enhancer links
  are not proof of causality or lineage.
- Chromosome-room IDs remain NOT_INVENTORIED; do not infer from chromosome labels.
- Unknown, ambiguous, conflicting or failed records remain HOLD.

MODE=RESEARCH_ONLY / SIMULATION_ONLY
POLICY=ADD_MORE_NEVER_ERASE
VERSION=NO_VERSION
