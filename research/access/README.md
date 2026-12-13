# N001 DOOR LATCH — ลิ้นประตู

- Record: `N001-DOOR-LATCH-SYSTEM-001`
- Parent: `1co-TGPSC-Hold / NEBULA N-001`
- Canon: `NO_VERSION`
- Mode: `SIMULATION_ONLY`
- State: `DESIGN_AND_SIMULATION_VALIDATION_ONLY`

## Place in the lock/key/latch model

- **MASTER KEY:** identifies the credential and its requested scope; its current repository implementation checks metadata only.
- **MASTER LOCK:** evaluates the access policy and produces a decision.
- **DOOR LATCH:** the Policy Enforcement Point (PEP) that applies the decision to one explicitly identified resource.

The latch is not an identity provider and does not create or verify credentials. It cannot override a deny/hold decision from the lock. It cannot convert key metadata into proof of possession.

## Decision sequence

1. Receive a unique request with subject reference, resource, action, exact scope and timestamp.
2. Validate request structure and time representation.
3. Require active key metadata.
4. Require an independent cryptographic verifier decision.
5. Require an explicit `ALLOW` from the lock policy.
6. Require exact scope membership.
7. Only then record a synthetic `SIMULATED_OPEN` transition.
8. Otherwise remain closed or held; emit redacted audit information.

## Security model

The design follows OWASP Authorization guidance: deny by default, least privilege, and authorization checks on every request. The architecture separates a Policy Decision Point (PDP) from a Policy Enforcement Point (PEP), consistent with OWASP authorization patterns and NIST SP 800-162 ABAC concepts.

## Critical limits

`scripts/door_latch.py` is a deterministic simulation. It never unlocks a real room, GitHub repository, API, database, or physical door. The synthetic proof marker exists only in tests. It is not accepted as a real authenticator. No runtime access enforcement, session management, replay cache, hardware interface, or production cryptographic verification is implemented.

The six Atlas rooms receive documentation references only. Other repositories/rooms remain HOLD until their paths and owners are confirmed. No global account-wide access changes are made.

## Tests

```bash
python -m unittest discover -s tests -p "test_door_latch.py" -v
python -m py_compile scripts/door_latch.py
```

## Governance

`ADD_MORE_NEVER_ERASE`; `VERIFY_BEFORE_INTEGRATION`; `UNKNOWN_SOURCE=HOLD`; `SIMULATION_ONLY`; `NO_VERSION`.


## N001 Door Direction — additive orientation/flow reference

- [Machine-readable specification](N001_DOOR_DIRECTION_SYSTEM.json)
- [Research and simulation note](N001_DOOR_DIRECTION.md)
- Validator: `scripts/door_direction.py`
- Tests: `tests/test_door_direction.py`

Physical swing/handing and logical ingress/egress are separate fields. Direction labels never grant access or override emergency egress. Simulation only; no hardware actuation or code-compliance certification.


Thailand-specific legal references are documented in `N001_DOOR_DIRECTION.md`; applicability depends on building/use classification and must be verified against official current law and the local authority. No compliance certification is claimed.


## N001 Door Surface — additive material/tactile reference

- [Machine-readable specification](N001_DOOR_SURFACE_SYSTEM.json)
- [Research and screening note](N001_DOOR_SURFACE.md)
- Validator: `scripts/door_surface.py`
- Tests: `tests/test_door_surface.py`

Record substrate, texture, tactile profile, finish, location and tested performance separately. Unknown or unverified claims remain HOLD. Never modify a listed fire-door assembly without explicit listing/manufacturer and authority approval.


## N001 Door Ring — additive ring-fitting reference

- [Machine-readable specification](N001_DOOR_RING_SYSTEM.json)
- [Research and screening note](N001_DOOR_RING.md)
- Validator: `scripts/door_ring.py`
- Tests: `tests/test_door_ring.py`

Record ring function, construction, mounting, material, geometry, fastener evidence and product-specific tests separately. Screen pinch/entrapment, snagging, projection, egress and accessibility. A ring fitting is not a lock or access credential. Unknown evidence remains HOLD; no physical installation or certification is claimed.


## N001 Door Roof — additive entrance-canopy reference

- [Machine-readable specification](N001_DOOR_ROOF_SYSTEM.json)
- [Research and screening note](N001_DOOR_ROOF.md)
- Validator: `scripts/door_roof.py`
- Tests: `tests/test_door_roof.py`

Record canopy form, support, cover/frame material, dimensions, wind/load basis, anchors, drainage and overflow, headroom, egress, glazing retention and approval evidence. Unknowns remain HOLD. No structural approval, permit determination or installation is claimed.


## N001 Door Test Values — three-province test register

- [Machine-readable test matrix and site register](N001_DOOR_TEST_VALUES.json)
- [Research and test-field guide](N001_DOOR_TEST_VALUES.md)
- Validator: `scripts/door_test_values.py`
- Tests: `tests/test_door_test_values.py`

Seven test families are registered for Nonthaburi, Bangkok and Nakhon Pathom. Province labels do not assign test classes or thresholds. All 21 site rows remain HOLD until real laboratory measurements, acceptance criteria and provenance are supplied.


## N001 Transport System — vehicle/container/house logistics

- [Machine-readable system](../transport/N001_TRANSPORT_SYSTEM.json)
- [Research and screening note](../transport/N001_TRANSPORT_SYSTEM.md)
- Validator: `scripts/transport_system.py`
- Synthetic tests: `tests/test_transport_system.py`

End-to-end logistics chain from vehicle/cargo intake through route, permits, lift/load, securement, delivery, placement and handover. Engineering, legal and site approvals are external evidence gates; the validator does not issue them.

- [Empty real-asset intake register](../transport/N001_TRANSPORT_ASSET_REGISTER.json) — actual vehicle, cargo, container, house-module, route and site evidence only; arrays intentionally empty.


## N001 Roof Leak Repair
- [Service workflow](../roof-repair/N001_ROOF_LEAK_REPAIR.md)
- [Machine-readable schema](../roof-repair/N001_ROOF_LEAK_REPAIR_SYSTEM.json)


## N001 Forklift & Load Handling — safety and equipment reference
- [Research and workflow](../forklift/N001_FORKLIFT_LOAD_HANDLING.md)
- [Machine-readable system](../forklift/N001_FORKLIFT_LOAD_HANDLING_SYSTEM.json)
- [Empty evidence register](../forklift/N001_FORKLIFT_ASSET_REGISTER.json)

Documentation and record validation only. No lift authorization, training certificate or physical control is created.


## N001 Wedding & Event Catering
- [Research and workflow](../catering/N001_WEDDING_EVENT_CATERING.md)
- [Machine-readable system](../catering/N001_WEDDING_EVENT_CATERING_SYSTEM.json)
- [Empty event register](../catering/N001_CATERING_EVENT_REGISTER.json)

Documentation and record validation only; no live booking, food production, payment or food-safety release is enabled.


## N001 Vehicle Collateral Finance
- [Legal research and workflow](../vehicle-finance/N001_VEHICLE_COLLATERAL_FINANCE.md)
- [Machine-readable specification](../vehicle-finance/N001_VEHICLE_COLLATERAL_FINANCE_SYSTEM.json)
- [Empty case register](../vehicle-finance/N001_VEHICLE_FINANCE_CASE_REGISTER.json)

Financial service classification and authorization must be verified before operation; no live lending or custody is enabled.
