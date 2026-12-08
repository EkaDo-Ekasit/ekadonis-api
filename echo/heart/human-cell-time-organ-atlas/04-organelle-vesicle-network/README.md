# Organelle & Vesicle Network

Atlas: N001-HUMAN-CELL-TIME-ORGAN-ATLAS
Mode: SIMULATION_ONLY
Version: NO_VERSION
Rule: ADD_MORE_NEVER_ERASE

## Scope
Mitochondria, ER, MAM/contact sites, Golgi, endosome, lysosome, extracellular vesicles and vesicle trafficking; distinguish vesicles from organelles and EV subtypes.

## Files
- nodes.json — room node inventory.
- crosslinks.json — typed relationships to this and other rooms.
- evidence-ledger.md — public source register and limitations.

## Integration contract
Use stable uppercase IDs. Each relationship must state its type, evidence reference and whether it is established physiology, review-level synthesis or a hypothesis. Attach species, tissue/cell type, assay and temporal context where available. Unknown terms stay HOLD. No causal inference from correlation.

## Parent index
[Six-room architecture](../SIX_ROOM_ARCHITECTURE.md)


## N001 Time Gate — software-only reference

This scalar is not vesicle-trafficking latency, organelle transport speed, EV release timing, or a kinetic measurement. No organelle/vesicle mechanism is asserted.

- Canonical interval: `11.60 <= t <= 11.70` (inclusive); default `t=11.67`.
- Unit: `UNKNOWN`; all fixtures are synthetic software tests, not biological or physical measurements.
- [Synthetic test matrix](../../../../research/time/N001_TIME_GATE_TEST_MATRIX.json)
- [Time Gate specification](../../../../research/time/README.md)
- Room routing record: [N001_TIME_GATE_SIX_ROOM_ROUTING.json](../../../../research/time/N001_TIME_GATE_SIX_ROOM_ROUTING.json)

This is an additive documentation pointer only. It creates no biological cross-link, causal claim, clinical inference or runtime room installation.

## N001 Master Key — scoped-access reference

- [N001 Master Key specification](../../../../research/keys/README.md)
- [Machine-readable key policy](../../../../research/keys/N001_MASTER_KEY_SYSTEM.json)

Organelle and vesicle records use resource-specific scopes; key presence alone is not authentication or authorization. This is a documentation pointer only; no credential is enrolled and no room access is activated.


## N001 Door Latch — additive PEP reference

- [N001 Door Latch specification](../../../../research/access/README.md)
- [Machine-readable policy](../../../../research/access/N001_DOOR_LATCH_SYSTEM.json)

Organelle and vesicle records remain protected by explicit per-resource decisions; no cross-room or wildcard bypass is created. The current module is simulation-only and never actuates a real resource.


## N001 Door Direction — additive reference

- [Machine-readable specification](../../../../research/access/N001_DOOR_DIRECTION_SYSTEM.json)
- [Research and simulation note](../../../../research/access/N001_DOOR_DIRECTION.md)

Record physical orientation and logical ingress/egress separately. Unknown viewing side, swing or flow direction remains HOLD. This documentation does not change room permissions, biological evidence status or runtime behavior; physical orientation never grants data access.


## N001 Door Surface — additive reference

- [Machine-readable specification](../../../../research/access/N001_DOOR_SURFACE_SYSTEM.json)
- [Research and screening note](../../../../research/access/N001_DOOR_SURFACE.md)

Record surface substrate, texture, finish, tactile profile and evidence separately. This is an architecture/documentation reference only and does not change room permissions, biological evidence or runtime behavior. Unknown source or performance remains HOLD.


## N001 Door Ring — additive access-hardware reference

- [Machine-readable specification](../../../../research/access/N001_DOOR_RING_SYSTEM.json)
- [Research and screening note](../../../../research/access/N001_DOOR_RING.md)

This is a documentation-only reference. Ring fittings do not grant access to organelle or vesicle records and do not change room permissions or biological evidence. Unknown hardware provenance remains HOLD.


## N001 Door Roof — additive building-envelope reference

- [Machine-readable specification](../../../../research/access/N001_DOOR_ROOF_SYSTEM.json)
- [Research and screening note](../../../../research/access/N001_DOOR_ROOF.md)

Documentation pointer only. This entrance-canopy record does not grant access to organelle or vesicle records and does not change room permissions or biological evidence. No building work is authorized; unknown structural or site evidence remains HOLD.


## N001 Door Test Values — additive cross-room reference

- [Three-province test matrix](../../../../research/access/N001_DOOR_TEST_VALUES.json)
- [Test-field guide](../../../../research/access/N001_DOOR_TEST_VALUES.md)

Documentation pointer only. This register does not alter organelle or vesicle records or room permissions. Door-test values are external engineering data, not cellular transport measurements.


## N001 Force Auto Door — external safety reference
- [Safety research and workflow](../../../../research/automatic-door/N001_FORCE_AUTO_DOOR.md)
- [Machine-readable specification](../../../../research/automatic-door/N001_FORCE_AUTO_DOOR_SYSTEM.json)

Documentation pointer only. This room receives no door-control capability, no biological evidence and no biological data changes. Hardware actuation is explicitly disabled.


## N001 Dental Care — external cross-domain reference
- [Dental care safety and quality architecture](../../../../research/dental-care/N001_DENTAL_CARE_SYSTEM.md)
- [Machine-readable specification](../../../../research/dental-care/N001_DENTAL_CARE_SYSTEM.json)

Documentation pointer only. No dental patient data or clinical claims are imported into this biological atlas room; no cross-domain clinical inference is authorized.


## N001 Cabinet Secretariat — external public-information reference
- [Research and workflow architecture](../../../../research/cabinet-secretariat/N001_CABINET_SECRETARIAT_SYSTEM.md)
- [Machine-readable specification](../../../../research/cabinet-secretariat/N001_CABINET_SECRETARIAT_SYSTEM.json)

Cross-domain documentation pointer only. No biological inference, government access, political targeting or runtime capability is added. Siri Wannari identity remains UNKNOWN_SOURCE/HOLD.


## N001 Owner Identity Anchor — provenance reference
- [Identity and provenance record](../../../../research/identity/N001_OWNER_IDENTITY_ANCHOR.md)
- [Machine-readable identity record](../../../../research/identity/N001_OWNER_IDENTITY_ANCHOR.json)

Cross-room documentation pointer only. No biological inference, credential, permission or government authority is created. Same-name official-source matches are not identity resolution.


## N001 ONWR — cross-room water information reference
- [System architecture](../../../../research/onwr/N001_ONWR_WATER_SYSTEM.md)
- [Machine-readable specification](../../../../research/onwr/N001_ONWR_WATER_SYSTEM.json)

Cross-domain documentation pointer only. It does not modify Atlas scientific content, provide live hydrological feeds, or authorize operational water decisions.
