# Energy & Ion Homeostasis

Atlas: N001-HUMAN-CELL-TIME-ORGAN-ATLAS
Mode: SIMULATION_ONLY
Version: NO_VERSION
Rule: ADD_MORE_NEVER_ERASE

## Scope
Cellular substrate use, redox couples, oxidative phosphorylation, adenylate energy state, phosphate/proton balance and sodium, potassium and calcium gradients.

## Files
- nodes.json — room node inventory.
- crosslinks.json — typed relationships to this and other rooms.
- evidence-ledger.md — public source register and limitations.

## Integration contract
Use stable uppercase IDs. Each relationship must state its type, evidence reference and whether it is established physiology, review-level synthesis or a hypothesis. Attach species, tissue/cell type, assay and temporal context where available. Unknown terms stay HOLD. No causal inference from correlation.

## Parent index
[Six-room architecture](../SIX_ROOM_ARCHITECTURE.md)


## N001 Time Gate — software-only reference

This scalar is not energy, ATP, redox potential, ion concentration, proton motive force or a thermodynamic time measurement. No conversion to physical units is defined.

- Canonical interval: `11.60 <= t <= 11.70` (inclusive); default `t=11.67`.
- Unit: `UNKNOWN`; all fixtures are synthetic software tests, not biological or physical measurements.
- [Synthetic test matrix](../../../../research/time/N001_TIME_GATE_TEST_MATRIX.json)
- [Time Gate specification](../../../../research/time/README.md)
- Room routing record: [N001_TIME_GATE_SIX_ROOM_ROUTING.json](../../../../research/time/N001_TIME_GATE_SIX_ROOM_ROUTING.json)

This is an additive documentation pointer only. It creates no biological cross-link, causal claim, clinical inference or runtime room installation.

## N001 Master Key — scoped-access reference

- [N001 Master Key specification](../../../../research/keys/README.md)
- [Machine-readable key policy](../../../../research/keys/N001_MASTER_KEY_SYSTEM.json)

Energy, redox and ion datasets require explicit read/write scopes; no credential grants universal access to physiological or assay records. This is a documentation pointer only; no credential is enrolled and no room access is activated.


## N001 Door Latch — additive PEP reference

- [N001 Door Latch specification](../../../../research/access/README.md)
- [Machine-readable policy](../../../../research/access/N001_DOOR_LATCH_SYSTEM.json)

Energy, redox and ion datasets require request-level authorization; a simulated latch state never grants assay or physiological data access. The current module is simulation-only and never actuates a real resource.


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

This is a documentation-only reference. Ring fittings do not grant access to energy, redox, ion or assay records and do not change room permissions. Unknown hardware provenance remains HOLD.


## N001 Door Roof — additive building-envelope reference

- [Machine-readable specification](../../../../research/access/N001_DOOR_ROOF_SYSTEM.json)
- [Research and screening note](../../../../research/access/N001_DOOR_ROOF.md)

Documentation pointer only. This entrance-canopy record does not grant access to energy, redox, ion or assay records and does not change room permissions. No building work is authorized; unknown structural or site evidence remains HOLD.


## N001 Door Test Values — additive cross-room reference

- [Three-province test matrix](../../../../research/access/N001_DOOR_TEST_VALUES.json)
- [Test-field guide](../../../../research/access/N001_DOOR_TEST_VALUES.md)

Documentation pointer only. This register does not alter energy, redox, ion or assay data. Door-test values are engineering measurements, not physiological measurements.


## N001 Transport System — additive logistics reference

- [Machine-readable system](../../../../research/transport/N001_TRANSPORT_SYSTEM.json)
- [Research and screening note](../../../../research/transport/N001_TRANSPORT_SYSTEM.md)

Documentation pointer only. Vehicle/container mass and load records are engineering data, not cellular energy, redox or ion measurements. No physiological inference is permitted.

- [Transport asset intake register](../../../../research/transport/N001_TRANSPORT_ASSET_REGISTER.json) — empty template for logistics evidence; biological data and permissions remain separate.


## N001 Roof Leak Repair — external service reference
- [Service workflow](../../../../research/roof-repair/N001_ROOF_LEAK_REPAIR.md)
- Documentation pointer only; this building-maintenance workflow is not biological evidence and does not change room permissions.


## N001 Forklift & Load Handling — external logistics reference
- [System specification](../../../../research/forklift/N001_FORKLIFT_LOAD_HANDLING.md)
- [Machine-readable system](../../../../research/forklift/N001_FORKLIFT_LOAD_HANDLING_SYSTEM.json)

Room 3 receives a documentation pointer only. Forklift and cargo records are not biological evidence; no room permissions, biological data or runtime behavior are changed.


## N001 Wedding & Event Catering — external service reference
- [Service workflow and food-safety research](../../../../research/catering/N001_WEDDING_EVENT_CATERING.md)
- [Machine-readable system](../../../../research/catering/N001_WEDDING_EVENT_CATERING_SYSTEM.json)

Room 3 receives a documentation pointer only. Catering records are not biological evidence; no biological data, room permissions or runtime behavior are changed.


## N001 Vehicle Collateral Finance — external reference
- [Legal research and workflow](../../../../research/vehicle-finance/N001_VEHICLE_COLLATERAL_FINANCE.md)
- [Machine-readable specification](../../../../research/vehicle-finance/N001_VEHICLE_COLLATERAL_FINANCE_SYSTEM.json)

Room 3 receives a documentation pointer only. Vehicle finance records are not biological evidence; no biological data, permissions or runtime behavior are changed.
