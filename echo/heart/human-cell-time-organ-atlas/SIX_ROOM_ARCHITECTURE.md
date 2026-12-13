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


## N001 Transport System — six-room logistics reference

- [Machine-readable system](../../../research/transport/N001_TRANSPORT_SYSTEM.json)
- [Research and screening note](../../../research/transport/N001_TRANSPORT_SYSTEM.md)

All six rooms share a documentation pointer for road vehicles, freight containers and prefabricated/container-house modules. It does not create biological cross-links, alter room permissions or authorize dispatch, lifting, construction or utility work. Actual dimensions, mass, axle loads, route clearance, lift points, ground capacity and permits remain HOLD until independently evidenced.

- [Transport asset intake register](../../../research/transport/N001_TRANSPORT_ASSET_REGISTER.json) — empty logistics evidence template; no biological cross-link or permission change.


## N001 Roof Leak Repair — service reference
- [Workflow and research](../../../research/roof-repair/N001_ROOF_LEAK_REPAIR.md)
- External building-maintenance documentation only; no biological data or room permissions are changed.


## N001 Forklift & Load Handling — six-room reference
- [System specification](../../../research/forklift/N001_FORKLIFT_LOAD_HANDLING.md)
- [Machine-readable system](../../../research/forklift/N001_FORKLIFT_LOAD_HANDLING_SYSTEM.json)

Documentation-only cross-room pointer; no biological cross-link, data change, room permission change or runtime installation is created.


## N001 Wedding & Event Catering — six-room reference
- [Service workflow and food-safety research](../../../research/catering/N001_WEDDING_EVENT_CATERING.md)
- [Machine-readable system](../../../research/catering/N001_WEDDING_EVENT_CATERING_SYSTEM.json)

Documentation-only pointer. Catering, supplier, guest and food-safety records are external operational records, not biological evidence or biological cross-links.


## N001 Vehicle Collateral Finance — six-room reference
- [Legal research and workflow](../../../research/vehicle-finance/N001_VEHICLE_COLLATERAL_FINANCE.md)
- [Machine-readable specification](../../../research/vehicle-finance/N001_VEHICLE_COLLATERAL_FINANCE_SYSTEM.json)

Documentation-only pointer. Customer, vehicle, collateral and finance records are external operational records, not biological evidence or biological cross-links.
