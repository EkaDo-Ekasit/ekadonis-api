# MELA — Mouse Lineage and Epigenomic Evidence

Species: Mus musculus
Firewall: MELA is not HESTA. Cross-species joins are HYPOTHESIS_ONLY.

## Public dataset candidates
- GSE126398 — Gao et al. embryo Isl1 ChIP-seq, E8.25–E9.0 anterior embryo.
- GSE126400 — Gao et al. Day-5 CPC Isl1 ChIP-seq.
- GSE81815 — CPC ATAC-seq context in the existing project register; reconfirm sample map and assay/stage before retrieval.
- GSE110436 — embryo ATAC-seq context in the existing project register; reconfirm sample map and assay/stage before retrieval.
- GSE108879 — SHF lineage deployment single-cell RNA-seq.
- GSE59033 — early FHF/SHF lineage restriction study.
- GSE267719 — Wnt2-CreERT2 cardiopulmonary progenitor allocation single-cell RNA-seq; inspect per-sample processed-file availability before selecting files.

## Existing S2–S4 matrices
S2 = 142 rows × 12 columns and the 17 target subtype IDs are USER_REPORTED until exact original CSV bytes are supplied or located. S3/S4 are PENDING. ID88 exclusion from LPM remains a project-level hypothesis/curation decision requiring its original source annotation and lineage evidence to be retained.

## Intake and analysis gates
- Preserve original CSV unchanged; record encoding, delimiter, header, row count, column count, NA conventions and exact-byte SHA-256.
- Keep sample, embryo, stage, lineage tracer, assay, genome build and reference annotation in separate columns.
- Do not equate marker expression with lineage fate.
- Do not merge Day-5 CPC, Day-7 embryoid body, embryo tissue, and independent SHF lineage datasets as if they were the same biological stage.
- For ChIP/ATAC, preserve replicate identity, input controls, peak caller/version/parameters, genome build, blacklist release, coordinate convention and replicate-consensus rule.
- Cross-species orthology mapping must be versioned, many-to-many aware and explicitly marked HYPOTHESIS_ONLY.

Status: PUBLIC SOURCE REGISTER STARTED / ORIGINAL MATRIX BYTES NOT PRESENT.

## PEtracer whole-embryo atlas — 2026-12-08 source reconciliation
- Colgan et al., Cell 2026, DOI https://doi.org/10.1016/j.cell.2026.09.050; 16 mouse embryos, E7.5–E10.0, >1.4M cells and approximately 75% of divisions resolved.
- Public resource: https://mela.wi.mit.edu/ ; Zenodo release: https://zenodo.org/records/23088914 . Data package includes H5TD/TreeData structures; do not label these as H5AD or CSV without checking actual files.
- The project subtype IDs (72, 73b-c, 74, 75a-f, 79, 80a-e, 88) are still USER_REPORTED. Map them to the original annotation tables, cell IDs and lineage-tree branches before treating them as published MELA labels.
- “ID88 Paraxial Hold” remains a project curation/HOLD decision, not a source-verified MELA conclusion.
