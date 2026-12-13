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


## N001 Time Gate test matrix — software-only cross-room reference

- [Six-room routing register](../../../research/time/N001_TIME_GATE_SIX_ROOM_ROUTING.json)
- [42-case synthetic matrix and 121-point Decimal sweep](../../../research/time/N001_TIME_GATE_TEST_MATRIX.json)
- [Time Gate specification](../../../research/time/README.md)

Each room README contains a room-specific distinction note. These links are documentation-only: no biological cross-link, causal claim, clinical interpretation or runtime installation is created. The scalar `t` remains unitless/UNKNOWN.

## N001 Master Key — additive security reference

- [N001 Master Key specification](../../../research/keys/README.md)
- [Machine-readable key policy](../../../research/keys/N001_MASTER_KEY_SYSTEM.json)

All six rooms share a least-privilege key reference contract; no global master key, implicit wildcard, or cross-room bypass is permitted. The current module validates metadata only and always stops at `HOLD_CRYPTOGRAPHIC_VERIFICATION_REQUIRED`; production cryptographic verification and runtime room enforcement are not implemented.


## N001 Door Latch — additive PEP reference

- [N001 Door Latch specification](../../../research/access/README.md)
- [Machine-readable policy](../../../research/access/N001_DOOR_LATCH_SYSTEM.json)

All six rooms share a reference PEP contract, but no runtime route or repository permission is changed by this documentation. The current module is simulation-only and never actuates a real resource.


## N001 Door Direction — six-room routing reference

- [Machine-readable specification](../../../research/access/N001_DOOR_DIRECTION_SYSTEM.json)
- [Research and simulation note](../../../research/access/N001_DOOR_DIRECTION.md)

All six rooms may record declared direction metadata, but this is documentation only. No runtime routing, room permission or physical door behavior is changed. Unknown direction remains HOLD; physical orientation never grants digital access.


## N001 Door Surface — six-room routing reference

- [Machine-readable specification](../../../research/access/N001_DOOR_SURFACE_SYSTEM.json)
- [Research and screening note](../../../research/access/N001_DOOR_SURFACE.md)

This is a shared material/tactile metadata reference only. It does not change room permissions or runtime behavior. Do not infer biological/material performance from appearance; unknown evidence remains HOLD.


## N001 Door Ring — six-room routing reference

- [Machine-readable specification](../../../research/access/N001_DOOR_RING_SYSTEM.json)
- [Research and screening note](../../../research/access/N001_DOOR_RING.md)

All six rooms share this hardware-reference pointer only. It does not change room permissions, biological evidence, runtime routing or physical door behavior. A ring fitting is not an authentication or authorization mechanism; unknown hardware evidence remains HOLD.


## N001 Door Roof — six-room building-envelope reference

- [Machine-readable specification](../../../research/access/N001_DOOR_ROOF_SYSTEM.json)
- [Research and screening note](../../../research/access/N001_DOOR_ROOF.md)

All six rooms share this entrance-canopy documentation pointer only. It does not change room permissions, biological evidence, runtime routing or physical building state. Structural, drainage, egress, glazing and local approval evidence remain HOLD until independently verified.


## N001 Door Test Values — six-room engineering-data reference

- [Three-province test matrix](../../../research/access/N001_DOOR_TEST_VALUES.json)
- [Test-field guide](../../../research/access/N001_DOOR_TEST_VALUES.md)

All six rooms share a pointer to the Nonthaburi/Bangkok/Nakhon Pathom door-test register. This does not create biological cross-links or alter room permissions. Province is not a substitute for site-specific exposure or acceptance criteria; all unmeasured results remain HOLD.


## N001 Force Auto Door — six-room architecture reference
- [Safety research and workflow](../../../research/automatic-door/N001_FORCE_AUTO_DOOR.md)
- [Machine-readable specification](../../../research/automatic-door/N001_FORCE_AUTO_DOOR_SYSTEM.json)

Documentation-only pointer. This is a powered pedestrian door safety record system, not a biological subsystem or actuator integration.


## N001 Dental Care — six-room architecture reference
- [Dental care safety and quality architecture](../../../research/dental-care/N001_DENTAL_CARE_SYSTEM.md)
- [Machine-readable specification](../../../research/dental-care/N001_DENTAL_CARE_SYSTEM.json)

External healthcare workflow reference only; no biological data mutation or clinical integration.


## N001 Cabinet Secretariat — six-room public-information reference
- [Research and workflow architecture](../../../research/cabinet-secretariat/N001_CABINET_SECRETARIAT_SYSTEM.md)
- [Machine-readable specification](../../../research/cabinet-secretariat/N001_CABINET_SECRETARIAT_SYSTEM.json)

Shared documentation pointer only; no room permission, government access, political profiling or runtime behavior changes. Siri Wannari identity remains UNKNOWN_SOURCE/HOLD.


## N001 Owner Identity Anchor — six-room provenance reference
- [Identity and provenance record](../../../research/identity/N001_OWNER_IDENTITY_ANCHOR.md)
- [Machine-readable identity record](../../../research/identity/N001_OWNER_IDENTITY_ANCHOR.json)

Shared documentation pointer only; no room permissions or runtime identity services are changed. Distinguish owner-provided project identity from official-source name matches.


## N001 ONWR — six-room shared reference
- [System architecture](../../../research/onwr/N001_ONWR_WATER_SYSTEM.md)
- [Machine-readable specification](../../../research/onwr/N001_ONWR_WATER_SYSTEM.json)

Shared documentation pointer only. No room permission, live data connection, physical control, or official warning authority is created.
