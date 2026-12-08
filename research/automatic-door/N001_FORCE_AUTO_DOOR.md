# N001 FORCE AUTO DOOR — POWERED PEDESTRIAN DOOR SAFETY SYSTEM

- Record: N001-FORCE-AUTO-DOOR-001
- Canonical version: NO_VERSION
- Mode: SIMULATION_ONLY
- State: DESIGN_AND_RECORD_VALIDATION_ONLY
- Parent: NEBULA N-001 / 1co-TGPSC-Hold
- Governance: ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; UNKNOWN_SOURCE=HOLD.

## 1. Scope and terminology
Interpret FORCE AUTO DOOR as a powered pedestrian door system: automatic sliding, swing, folding or revolving doors. It does not mean forcing movement, defeating an interlock, bypassing a sensor or increasing motor force.

Vehicular gates and garage doors are separate machine classes. Fire-rated/smoke-control doors, emergency exits, security doors, lift doors and industrial doors need their own applicable product/building-code analysis.

## 2. Safety boundary
This repository contains requirements, evidence, inspection records and simulation only. It does not issue motor commands, energize relays, control a PLC, connect live sensors, unlock a real door or alter an installed system. No physical actuation is implemented.

FORCE OPEN, FORCE CLOSE, sensor bypass, safety-edge bypass, interlock bypass and automatic restart after a protective trip are prohibited. Competent powered-door specialists must design and validate safety-related controls for the actual installation.

## 3. External standards and references
- EN 16005:2023 / EN 16005:2023+A1:2024 is a principal European reference for powered pedestrian doorsets. It covers sliding, swing, revolving, balanced and folding doors for normal access, escape routes and fire/smoke-control applications. Obtain the current official national adoption and full normative text.
- EN 16005 hazard previews include inadequate functional safety of protective devices/control systems, electric shock/fire, unsafe restart after power interruption, uncontrolled movement, manual-operation hazards and unintended activation.
- UL 325 covers operators and systems for doors, gates and related electrically powered opening/closing appliances in its applicable North American framework. It is not automatically a Thai legal requirement and is not a substitute for local building/fire requirements.
- Risk assessment must consider children, older people, people with disabilities, wheelchair users, slow-moving users, cross-traffic, emergency egress and foreseeable misuse.
- Manufacturer instructions, declared performance, installation records, maintenance requirements and competent-person inspection are essential evidence. A standards reference alone does not certify a specific door.

References:
1. DIN Media EN 16005:2023+A1:2024 scope: https://www.dinmedia.de/en/standard/din-en-16005/374970115
2. ANSI preview of EN 16005:2023 scope: https://webstore.ansi.org/preview-pages/DS/preview_M345333CURES.pdf
3. EN 16005 hazard list preview: https://cdn.standards.iteh.ai/samples/68019/22def93a1f39440eba9ababda6af2e07/SIST-EN-16005-2024.pdf
4. UL 325 current publisher scope/revision page: https://shopulstandards.com/ProductDetail.aspx?UniqueKey=33700
5. CIBSE automatic door/gate safety and maintenance guidance: https://www.cibse.org/knowledge-research/knowledge-portal/ctt5-cibse-top-tips-5-automatic-doors-gates
6. BSI risk assessment/risk reduction guidance: https://standardsdevelopment.bsigroup.com/projects/9024-10875

Thailand applicability is HOLD pending confirmation of actual door type, building use, egress role, fire strategy, electrical installation and competent local authority requirements. Do not claim EN/UL compliance or Thai certification from this document.

## 4. Door classes
- AUTO_SLIDING_PEDESTRIAN
- AUTO_SWING_PEDESTRIAN
- AUTO_FOLDING_PEDESTRIAN
- AUTO_REVOLVING_PEDESTRIAN
- POWER_ASSISTED_MANUAL_DOOR
- FIRE_SMOKE_CONTROL_DOOR (specialist interface only; separate approval)
- VEHICULAR_GATE_OR_GARAGE_DOOR (separate system; excluded)

Each asset records class, manufacturer/model, intended duty, environment, opening dimensions, leaf mass, drive/controller identity, installation location, escape-route status, fire/smoke role and design documentation.

## 5. Abstract states (not a controller program)
ISOLATED → INSPECTION_REQUIRED → READY_FOR_COMPETENT_TEST → NORMAL_OPERATION_RECORDED
Fault/hold states: SAFETY_FAULT_HOLD, SENSOR_FAULT_HOLD, OBSTRUCTION_EVENT_HOLD, POWER_INTERRUPTION_HOLD, EMERGENCY_MODE_HOLD, FIRE_INTERFACE_HOLD, MAINTENANCE_LOCKOUT, OUT_OF_SERVICE.

These states record observed/approved conditions only. Reset from a safety fault requires inspection, cause resolution, protective-device verification and authorized documented reset. No automatic restart is assumed.

## 6. Hazard register
- Crushing, impact, shearing, drawing-in and trapping at leading/trailing edges, hinges, guides and closing gaps.
- Presence detection and protective sensor coverage on approach and sweep/closing zones, including cross-traffic and blind spots.
- Protective stop/reversal and monitored protective-device faults, as specified for the selected door and manufacturer.
- Safe speed/force/energy limits and measured evidence for the actual installation; never invent universal numeric limits.
- Unexpected activation, nuisance activation, sensor misalignment, contamination, reflections, sunlight, weather, pets and small users.
- Power interruption/restoration and prevention of unsafe automatic restart.
- Manual operation/release, emergency egress and rescue access appropriate to door type and fire strategy.
- Fire alarm, smoke control and access-control interfaces; fire strategy must be designed/approved by competent professionals.
- Glass breakage, sharp edges, leaf stability, floor tracks, trip hazards and structural anchorage.
- Electric shock, fire, isolation, earthing, cable protection, water ingress and environmental rating.
- Accessibility, clear opening, controls, signage and alternative access where powered operation is unsuitable.
- Cybersecurity and access permissions if connected monitoring/control is introduced in a separately approved system.

## 7. Mandatory no-bypass rules
1. Never defeat, short, mask, bridge or disable a safety sensor, safety edge, monitored input, emergency stop or interlock.
2. Never increase closing force/speed or change controller parameters to overcome friction, poor alignment or mechanical defects.
3. Never force movement against an obstruction or protective stop.
4. Never assume power failure means unlock, lock, open or close; response depends on egress, fire strategy, door design and risk assessment.
5. Never restart after a safety fault without documented inspection and authorized reset.
6. If a safety device fails or the door behaves unpredictably, mark OUT_OF_SERVICE, make the area safe under the site procedure, preserve emergency egress and call a qualified technician.
7. Do not block, wedge open or defeat a fire/smoke door.
8. Competent-person tests require a controlled zone and a documented test plan.

## 8. Inspection and maintenance evidence
Record door ID/class/site, manufacturer/model/serial, controller/drive, installation date, installer competence, drawings, risk assessment, escape/fire role, manual, sensor inventory and coverage map, protective-device test records, measured speed/force/energy results where applicable, power-failure behavior, fire-interface test, accessibility review, maintenance interval, service records, defects, lockout evidence, repairs, authorized reset and next inspection due.

Inspection frequency follows applicable law, manufacturer instructions, risk assessment and local authority—not a generic interval invented here. Require post-repair and post-incident checks and reassessment after material changes.

## 9. Documentation-only test protocol
1. Confirm asset identity, door class, installation documentation and risk assessment.
2. Control the test zone and protect people.
3. Inspect physical condition, mounting, guides, hinges, glazing, floor, labels and manual release.
4. Verify each protective device and coverage using manufacturer-approved methods and competent personnel.
5. Record activation, presence detection, protective stop/reversal and reopening behavior without defeating any device.
6. Record power interruption/restoration and confirm no unsafe restart.
7. Verify emergency egress/fire interfaces against the approved fire strategy with responsible professionals.
8. Record instrument/calibration, measured values, source of pass criteria, operator, witness, date/time, defects and evidence.
9. Missing evidence, failed safety function, unexplained movement or uncertain egress response = HOLD / OUT_OF_SERVICE.

No numeric acceptance thresholds are supplied because they depend on door class, configuration, standard edition and manufacturer. Obtain normative text and manufacturer test methods.

## 10. Roles
- OWNER / DUTY_HOLDER: site access, risk assessment, incident response and maintenance oversight.
- COMPETENT_INSTALLER: design/install/commission within qualifications and approvals.
- COMPETENT_INSPECTOR: authorized safety inspection and documented test.
- FIRE_BUILDING_AUTHORITY: reviews relevant egress/fire strategy where required.
- SYSTEM_ARCHIVIST: records evidence only; cannot approve safety or operate equipment.
No repository role is authorized to energize or control real equipment.

## 11. Data security
No access codes, credentials, alarm bypass details, sensitive floorplans, occupant identities or live sensor streams in public GitHub/Slack/board posts. Keep generic specifications and synthetic tests in GitHub; restrict sensitive site documents with encryption, least privilege, retention and audit.

## 12. Release gates
- G1 Door class and intended use confirmed.
- G2 Site/building/fire/egress requirements reviewed.
- G3 Competent risk assessment completed.
- G4 Manufacturer and installation documentation verified.
- G5 Protective-device coverage and measured safety tests passed.
- G6 Power-loss, manual release and emergency/fire interfaces verified.
- G7 Maintenance plan and competent-person assignment established.
- G8 Legal/building/owner acceptance documented.
Until relevant gates are evidenced, status remains HOLD. This repository does not certify release.

## 13. Canon
ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; UNKNOWN_SOURCE=HOLD; SIMULATION_ONLY; NO_VERSION.
