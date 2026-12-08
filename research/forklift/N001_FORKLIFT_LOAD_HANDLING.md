# N001 FORKLIFT & LOAD HANDLING — ระบบรถโฟล์คลิฟท์และการยกเคลื่อนย้ายสิ่งของ

- Record: N001-FORKLIFT-LOAD-HANDLING-001
- Canon: NO_VERSION
- Mode: SIMULATION_ONLY
- State: DESIGN_AND_RECORD_VALIDATION_ONLY
- Parent: 1co-TGPSC-Hold / NEBULA N-001
- Integration: N001 Transport System; cars, containers and house modules remain distinct cargo classes.

## Purpose
Evidence-led intake, equipment matching, lift planning, pre-use inspection, pedestrian segregation, load movement, parking, maintenance and handover records. It is not a forklift controller, operator licence, lift plan approval or proof of safe capacity.

## Equipment taxonomy
Record exact make/model/serial and manufacturer class. Thai DLPW forklift training categories include warehouse forklift, side loader, counterbalance forklift, telehandler, industrial forklift, rough-terrain forklift, walkie stacker, order picker, reach truck, reach stacker and other types. Do not treat training for one category as automatic authorization for another. Manual pallet trucks and non-powered devices are separate categories; follow their manufacturer instructions and workplace procedures.

## Workflow
`REQUEST → ASSET_IDENTIFICATION → OPERATOR_COMPETENCE_CHECK → LOAD_AND_CG_CAPTURE → OEM_CAPACITY_CHART_CHECK → FLOOR_AND_ROUTE_SURVEY → PRE_USE_INSPECTION → LIFT_PLAN_AND_EXCLUSION_ZONE → CONTROLLED_MOVE → SET_DOWN_AND_STABILITY_CHECK → POST_USE_PARKING → MAINTENANCE_AND_HANDOVER`

## Minimum evidence
### Forklift
- Equipment type, manufacturer, model, serial, power source and attachments.
- Current OEM data plate/capacity chart, rated capacity at stated load centre and lift height, residual capacity with the actual attachment, tyre/fork/mast condition and inspection/maintenance history.
- Brake, steering, horn, lights, warning devices, hydraulics, mast/chains, forks/locking pins, overhead guard, seat belt/restraint and battery/fuel/charging condition as applicable.
- Defects, inspection date, inspector and out-of-service tag/reference.

### Load
- Actual mass and measurement source, dimensions, centre of gravity, packaging integrity, stability, fork-pocket geometry, load centre, permitted lifting points and any special handling notes.
- Never infer mass from appearance or use the truck's headline rated capacity without checking the exact OEM load chart and attachment configuration.
- No improvised fork extensions, clamps, hooks, slings or attachments without manufacturer/qualified engineering approval and an applicable capacity rating.

### Worksite
- Floor/slab condition and load rating, gradients, ramps, dock edges, trailer restraint, overhead obstructions, turning envelope, visibility, lighting, weather and pedestrian/vehicle interface.
- Establish a segregated route and exclusion zone. Use a trained spotter when visibility or route conditions require it. Never allow anyone under an elevated load or on the forks.

## Safety HOLD
Stop and isolate the truck for any safety-critical defect, missing/illegible data plate or OEM chart, unknown load mass/centre of gravity, capacity mismatch, unstable or damaged load, unsuitable floor, unsafe slope/edge/dock, poor visibility, uncontrolled pedestrians, overhead conflict, unapproved attachment, operator competence not evidenced, or adverse conditions outside the OEM limits.

Never lift people on forks or a pallet. Personnel lifting requires purpose-designed equipment and a separately assessed, legally compliant procedure; this workflow does not authorize personnel lifting. Do not stand or pass under a raised load. Keep forks low while travelling, tilt and travel only as the OEM/operator training directs, and never exceed the load chart.

## Thai legal and training context
The Thai Ministerial Regulation on machinery, cranes and boilers B.E. 2564 (2021), clause 40, requires employers to ensure forklift operators receive training in the relevant forklift type, safe operation, inspection and maintenance from a qualified/experienced trainer under the prescribed curriculum. The DLPW Director-General announcement dated 23 December 2567 lists the equipment categories above. Verify the current official Gazette text, subsequent amendments, training evidence and site-specific employer obligations before real operation. This repository does not issue a training certificate or determine legal compliance.

## Interface with N001 Transport
- A forklift used to load a car/container/house module is the lifting equipment, not the cargo or road vehicle.
- Cargo mass, dimensions, centre of gravity, approved lifting points and transport restraints remain separate records.
- A container or house module must not be lifted from corner castings unless the exact module's manufacturer-approved lifting design and equipment compatibility explicitly permit it.
- Crane, reach stacker, telehandler and forklift are not interchangeable; use the exact equipment's load chart and operating envelope.

## Software validation boundary
The validator checks record completeness, state transitions and explicit evidence flags. It does not calculate dynamic stability, residual capacity, floor bearing, fork stress, load chart interpolation, lifting accessories, legal compliance or operator competence. Such determinations require OEM documents and qualified personnel.

## References
- Thai DLPW FAQ: https://osh.labour.go.th/คำถามถามบ่อย/
- Thai DLPW legal discussion compilation (B.E. 2564 clause 40 and DLPW forklift training announcement dated 23 Dec 2567): https://osh.labour.go.th/wp-content/uploads/2026/03/book-raw-2025.pdf#page=116
- Thai OSH Act B.E. 2554 (2011), employer safety training: https://asean-osh.labour.go.th/wp-content/uploads/2025/09/OSH-ACT.pdf
- OSHA Powered Industrial Trucks overview: https://www.osha.gov/powered-industrial-trucks
- OSHA load composition and capacity/load-centre guidance: https://www.osha.gov/etools/powered-industrial-trucks/load-handling/load-composition/
- OSHA pedestrian traffic and no-rider guidance: https://www.osha.gov/etools/powered-industrial-trucks/workplace/pedestrian-traffic

## Governance
ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; UNKNOWN_SOURCE=HOLD; SIMULATION_ONLY; NO_VERSION.
No live dispatch, truck actuation, customer booking, training certification, lift authorization or account-wide rollout is implemented.
