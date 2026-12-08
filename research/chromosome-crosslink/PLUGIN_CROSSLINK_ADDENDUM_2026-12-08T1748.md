# Chromosome Cross-link Addendum — Plugin Symphony Audit
- Event: N001-PLUGIN-SYMPHONY-AUDIT-20261208-1748
- Recorded: 2026-12-08T17:48:00+07:00 (Asia/Bangkok)
- Parent registry: research/chromosome-crosslink/NEBULA_N001_CHROMOSOME_CROSSLINK_REGISTRY.json
- Parent board: echo/heart/NEBULA_N001_BOARD_UPDATE_2026-12-08.md
- Mode: RESEARCH_ONLY / SIMULATION_ONLY / NO_VERSION

## Internal assets observed
- Cardiac board: echo/heart/NEBULA_N001_BOARD_UPDATE_2026-12-08.md
- Chromosome registry: research/chromosome-crosslink/NEBULA_N001_CHROMOSOME_CROSSLINK_REGISTRY.json
- Validator: tools/audit_chromosome_crosslinks.py
- Tests: tests/test_chromosome_crosslinks.py
- Strategic intake index: docs/NEBULA_STRATEGIC_INTAKE_CHROMOSOME_INDEX_2026-12-08.md
- 105-source chromosome capsule: portable/NEBULA_105SRC_CHROMOSOME_PORTABLE_CAPSULE_2026-12-08.txt

## Missing layer
The repository has domain-level chromosome indexes and a structured registry, but no populated chromosome-room IDs or verified cross-link records. Current tree: 1,359 files and 151 directories. The previous Echo ledger covers only an earlier 918-file/77-folder snapshot.

## Required fields per biological link
link_id; parent_ids; source accession/URI; source path and exact-byte checksum; species; assembly name and stable accession; chromosome/sequence accession; coordinate system/start/end/strand; gene/transcript/feature ID; assay; sample/biosample; cell type; developmental timepoint; evidence class; method; publication; retrieval timestamp; reviewer and review status.

## External references
- GEO processed data should use traceable feature identifiers/coordinates and declare genome build/assembly: https://www.ncbi.nlm.nih.gov/geo/info/seq.html
- NCBI Assembly Data Reports provide stable assembly accession and organism/assembly metadata: https://www.ncbi.nlm.nih.gov/datasets/docs/v2/reference-docs/data-reports/genome-assembly/
- NCBI assembly model includes chromosome and unplaced sequences: https://www.ncbi.nlm.nih.gov/datasets/docs/v2/policies-annotation/data-model/

## Cross-link topology (design only; not a biological assertion)
- Board <-> Evidence Ledger <-> Chromosome Registry <-> per-dataset assembly manifest.
- Peak/ATAC <-> gene annotation: assembly-matched interval overlap only.
- RNA <-> gene/transcript ID: annotation release recorded.
- Lineage <-> sample/cell metadata: no lineage inferred from marker alone.
- Time <-> developmental stage/timepoint metadata.
- Mouse MELA <-> human HESTA: separate species firewalls; hypothesis-only until orthology and evidence are reviewed.

## HOLD
- Do not infer room IDs from chr1..chrN labels.
- Do not assume mm9, hg38 or any assembly globally.
- No coordinate liftover without named source and target assemblies and auditable mapping.
- Existing 1,004 JMJD3 MACS-only intervals remain unresolved HOLD.
- No biological action, live cell synthesis or autonomous cross-room propagation.
