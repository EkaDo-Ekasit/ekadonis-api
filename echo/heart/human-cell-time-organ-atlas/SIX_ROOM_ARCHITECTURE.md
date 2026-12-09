# N001 Human Cell Time Organ Atlas — Six-room research architecture

EVENT = SIX_ROOM_EXPANSION
MODE = SIMULATION_ONLY
VERSION = NO_VERSION
RULE = ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION = TRUE

## Rooms
1. [Genome & Epigenome Atlas](./01-genome-epigenome-atlas/README.md)
2. [Mitochondrial Peptide Atlas](./02-mitochondrial-peptide-atlas/README.md)
3. [Energy & Ion Homeostasis](./03-energy-ion-homeostasis/README.md)
4. [Organelle & Vesicle Network](./04-organelle-vesicle-network/README.md)
5. [Organ–Signal Network](./05-organ-signal-network/README.md)
6. [Cell Time & Aging Atlas](./06-cell-time-aging-atlas/README.md)

## Integration model
The six rooms share stable node IDs, typed cross-links, source provenance, evidence state, species/tissue/assay/time metadata and explicit uncertainty. Links express a documented relationship or research hypothesis; they do not imply causation.

## Evidence gates
SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD

## Global rules
- USER_PROVIDED != VERIFIED
- ASSOCIATION != CAUSATION
- PRECLINICAL != CLINICAL
- BIOMARKER != ORGAN_FUNCTION
- SIMULATION != BIOLOGICAL_EXECUTION
- UNKNOWN_SOURCE = HOLD
- No clinical, therapeutic, diagnostic, manufacturing or execution claims.
- Preserve original files and lineage. Append additions; do not overwrite.
- No numbered version assignment.

## Research quality
Every claim must record source URL/DOI, publication year, primary/secondary status, species, tissue/cell type, assay, time context, limitations and evidence status. Genome coordinates require accession.version, assembly, strand, feature definition and coordinate convention. No sequence-level verification is claimed unless an alignment/feature audit was actually performed.

## Global Cross-Room Registry
- [Global Registry](./GLOBAL_CROSS_ROOM_REGISTRY.json)
- [Relationship Audit](./GLOBAL_RELATIONSHIP_AUDIT.json)
- [Shared Metadata Contract](./GLOBAL_REGISTRY_SCHEMA.md)
- Canonical Node IDs: `N001:NODE:<NORMALIZED_LOCAL_ID>`; local IDs remain preserved as aliases.
- Shared metadata: `source_id`, `reference_genome`, `evidence_grade`, `tissue`, `cell_type`, `cell_time`.
- Structural endpoint resolution is not scientific proof; unresolved or directionally inconsistent relationships remain HOLD.

## Primary Evidence Audit
- [PRIMARY_EVIDENCE_AUDIT.json](./PRIMARY_EVIDENCE_AUDIT.json)
- Grades are scoped to specific nodes/relationships; unreviewed nodes remain `U`.
- MDP, FGF23–Klotho and EV audit performed; exosome/MVB biogenesis remains HOLD.

## MDP ORF / NUMT follow-up audit
- [MDP_ORF_NUMT_COORDINATE_AUDIT.json](./MDP_ORF_NUMT_COORDINATE_AUDIT.json)
- Candidate coordinates are literature-derived and conflicting; direct nucleotide extraction/alignment and NUMT exclusion remain pending. Genomic origin remains `U/HOLD`.


## Four-System 12 Reciprocal Crosstalk Addendum — 2026-12-09

- [12-direction literature-grounded matrix](../../research/mitochondria-vesicle-cell-time/N001_FOUR_SYSTEM_12_RECIPROCAL_CROSSTALK_MATRIX_NO_VERSION.md)
- [12-direction machine-readable matrix and review register](../../research/mitochondria-vesicle-cell-time/N001_FOUR_SYSTEM_12_RECIPROCAL_CROSSTALK_MATRIX.json)
- [Time-series event schema](../../research/mitochondria-vesicle-cell-time/N001_TIME_SERIES_DATA_SCHEMA.json)

The six rooms route cell identity, mitochondrial peptide evidence, energy/ion homeostasis, organelle/vesicle characterization, organ signalling and cell-time metadata. The four systems (HEART, BRAIN, KIDNEY, LYMPHATIC) have 12 directed biological crosstalk edges. A separate 12-entry review register tracks reciprocal data/timeline review; all review statuses begin PENDING. This is metadata routing and research synthesis, not automatic room activation, causal proof, experimental data, or clinical validation.

## MAM Dynamic Equilibrium / ATP Reserve Capacity — 2026-12-09

- [Research core](../../research/mitochondria-vesicle-cell-time/N001_MAM_DYNAMIC_EQUILIBRIUM_NO_VERSION.md)
- [Machine-readable model](../../research/mitochondria-vesicle-cell-time/N001_MAM_DYNAMIC_EQUILIBRIUM.json)
- [Record schema](../../research/mitochondria-vesicle-cell-time/N001_MAM_DYNAMIC_EQUILIBRIUM_SCHEMA.json)
- Discussion: https://github.com/EkaDo-Ekasit/ekadonis-api/issues/121

MDEI combines context-calibrated suitability scores for ER–mitochondria distance
distribution (D), contact area (A), mitochondrial calcium flux (C), and ATP
supply-demand adequacy (P): MDEI=(S_D*S_A*S_C*S_P)^(1/4). It is NOT_CALCULABLE
when any component is missing or uncalibrated. ATP Reserve Capacity is a
separate companion measure: maximal validated physiological-workload ATP
synthesis rate minus basal ATP synthesis rate. Do not substitute maximal OCR,
ATP pool, or spare respiratory capacity.

Six room-specific cross-link receipts route the module without implying room
activation, biological causality, or clinical validation. Cell-type and
condition-specific calibration is required; no universal MAM optimum is set.
