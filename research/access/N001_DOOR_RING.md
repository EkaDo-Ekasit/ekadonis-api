# N001 DOOR RING — แหวนประตู

- Record: `N001-DOOR-RING-SYSTEM-001`
- Parent: `1co-TGPSC-Hold / NEBULA N-001`
- Canon: `NO_VERSION`
- Mode: `SIMULATION_ONLY`
- State: `HARDWARE_METADATA_AND_SAFETY_SCREENING_ONLY`

## 1. Component boundary

This module treats “door ring” as a ring-shaped fitting attached to a door leaf: a pull ring, knocker ring, combined pull/knocker or decorative ring. It is not a video doorbell, lock, latch, access credential or permission mechanism. The ring can be fixed, pivoting, hinged or recessed; its declared function and construction must remain separate.

## 2. What the record captures

- Function: pull, knocker, combined or decorative.
- Construction and mounting: fixed/pivoting/hinged/recessed; surface, through-bolt, back-to-back or recessed mount.
- Material and finish: stainless steel, brass, bronze, steel, aluminum, polymer, wood; polished, brushed, painted, coated, plated or patinated.
- Geometry: outer diameter, section diameter, clear grip aperture, hand clearance, projection, edge radius, pinch gap and door thickness.
- Fixing: exact fastener type/length, substrate suitability, retention and manufacturer instructions.
- Evidence: mounting pull-out, static load, impact, cycle durability, corrosion, finish wear and fastener retention.

Unknown dimensions, material identity, mounting method or test evidence remain `HOLD`. A product photograph or material name is not a test report.

## 3. Safety and accessibility synthesis

Screen the complete ring and mounting interface for sharp edges, burrs, finger entrapment, pinch points, snagging, loose fasteners, excessive projection, damage to the door and interference with circulation or door operation.

A ring may require fingers to be inserted, grasped or rotated. It must not be assumed accessible. U.S. Access Board guidance says applicable operable door hardware should work with one hand and not require tight grasping, pinching or twisting; operating force and mounting height also matter. A ring fitting is not automatically an acceptable substitute for a compliant lever, push plate or other required accessible control. Apply Thai requirements and the building's actual classification before making a compliance claim.

A knocker-only or decorative ring must never obstruct, replace or impair required latch, panic, fire-exit or emergency-egress hardware.

## 4. Material and durability evidence

For outdoor or coastal exposure, request the exact alloy, finish system, corrosion-test method, test duration, specimen preparation and report. EN 1670 is a building-hardware corrosion-resistance reference. EN 1906 addresses lever handles and knob furniture; do not automatically apply its classification to every ring pull or knocker. Confirm the product's actual scope and applicable conformity route.

Do not assign a load rating, cycle life or corrosion grade from appearance. Require product-specific reports and installation instructions.

## 5. Fire-rated door and mounting boundary

Do not drill, cut, weld, glue, through-bolt or otherwise modify a fire-rated door or assembly unless that exact fitting and installation are permitted by the assembly listing, manufacturer and relevant authority. If the fire rating or permitted mounting detail is unknown, `HOLD`.

## 6. Simulation contract

`scripts/door_ring.py` checks declared metadata and explicit hazard flags only. It can return `RING_PROFILE_RECORDED`; this means the submitted metadata passed the software screen, not that the ring is safe, accessible, durable, certified or correctly installed. No physical installation, door actuation, access grant or security claim is performed.

## 7. External references

- U.S. Access Board, Chapter 3 — Operable Parts: https://www.access-board.gov/guidelines-and-standards/buildings-and-sites/about-the-ada-standards/guide-to-the-ada-standards/chapter-3-operable-parts/
- U.S. Access Board, ADA Standards Guide, Chapter 4 — Entrances, Doors and Gates: https://www.access-board.gov/files/ada/guides/ADA-Standards-Guide_Chapters1-5.pdf
- Singapore BCA, Code on Accessibility 2019, door-handle guidance: https://www.corenet.gov.sg/media/2268627/accessibility-code-2019.pdf
- BSI, EN 1906 scope and test topics: https://shop-checkout.bsigroup.com/products/building-hardware-lever-handles-and-knob-furniture-requirements-and-test-methods

These are external reference materials, not a statement that foreign requirements govern a Thai installation. Thai law, building classification, fire strategy, manufacturer instructions and authority approval must be checked for the actual project.

Governance: `ADD_MORE_NEVER_ERASE`; `VERIFY_BEFORE_INTEGRATION`; `UNKNOWN_SOURCE=HOLD`; `SIMULATION_ONLY`; `NO_VERSION`.
