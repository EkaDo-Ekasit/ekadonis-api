# N001 DOOR DIRECTION — ทิศของประตู

- Record: `N001-DOOR-DIRECTION-SYSTEM-001`
- Parent: `1co-TGPSC-Hold / NEBULA N-001`
- Canon: `NO_VERSION`
- Mode: `SIMULATION_ONLY`
- State: `DESIGN_AND_SIMULATION_VALIDATION_ONLY`

## Two independent direction planes

### A. Physical door orientation
Record the swing type (inward/outward/sliding/revolving/none), handing (left/right/not applicable), declared viewing side, approach side (push/pull/both), swing arc, clear opening and maneuvering clearance. Never infer left/right handing without a declared viewing convention.

### B. Logical flow direction
Record source, destination, requested action and one of INGRESS, EGRESS, BIDIRECTIONAL or ONE_WAY. The direction label describes intended flow; it does not grant permission.

## Integration with the lock/key/latch
- MASTER KEY: credential identity and scope metadata.
- MASTER LOCK: policy decision.
- DOOR LATCH: enforcement point for the exact resource/action.
- DOOR DIRECTION: declares and validates physical orientation and logical flow context; it never overrides authorization or life-safety egress.

## Safety and compliance
The U.S. Access Board explains that maneuvering clearance depends on approach direction, swing and hardware, and is generally needed on both sides except for qualifying one-way-use doors. IBC examples require doors serving certain higher-occupant-load or Group H spaces to swing in the direction of egress. These are reference examples, not a substitute for Thai law, local authority review, occupancy classification or an approved fire/life-safety design.

Never apply a blanket rule that all doors must swing outward. Never let access-control logic obstruct required emergency egress. Physical orientation and digital permission are separate decisions.

## Simulation
`scripts/door_direction.py` validates declared fields and returns either `DIRECTION_PROFILE_VALID` or `HOLD_DIRECTION_UNVERIFIED`. It does not control hardware, certify code compliance, actuate a physical door or grant access.

## Tests
```bash
python -m unittest discover -s tests -p "test_door_direction.py" -v
python -m py_compile scripts/door_direction.py
```

Governance: `ADD_MORE_NEVER_ERASE`; `VERIFY_BEFORE_INTEGRATION`; `UNKNOWN_SOURCE=HOLD`; `SIMULATION_ONLY`; `NO_VERSION`.


## Thailand-specific reference layer (research addition)

- Ministerial Regulation No. 55 B.E. 2543, clause 31: fire-exit doors in the scope of this regulation are specified as outward-pushing swing doors, with fire-resistant construction, minimum clear dimensions and self-closing hardware.
- Ministerial Regulation on Occupational Safety, Health and Environment for Fire Prevention and Suppression B.E. 2555, clause 8: workplace escape-route doors must open in the direction of escape, remain unobstructed and must not be locked or otherwise made unusable while employees are working.
- Applicability is not universal to every door or every building. Confirm building classification, use, applicable amendments, the official legal text and local authority interpretation before any physical design decision. This software does not certify compliance.
