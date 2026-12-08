# N001 DOOR ROOF — หลังคาประตู

- Record: `N001-DOOR-ROOF-SYSTEM-001`
- Parent: `1co-TGPSC-Hold / NEBULA N-001`
- Canon: `NO_VERSION`
- Mode: `SIMULATION_ONLY`
- State: `CANOPY_METADATA_AND_ENGINEERING_SCREENING_ONLY`

## 1. Component boundary

This module covers a roof/canopy above or immediately outside an entrance: cover, frame, brackets/posts, wall/column connections, flashing, gutter, downpipe, drainage, drip edge and clearance. It is not a general building roof design, a structural calculation package or permission to modify an existing building.

## 2. External research synthesis

### Thai building-material regulation — B.E. 2566

The published text of the Ministerial Regulation on materials used in controlled-use building construction B.E. 2566 includes:
- Clause 11: external finish materials must be attached so they do not fall and endanger occupants or passers-by.
- Clause 12: external wall materials should be considered for weather, wind, water and moisture resistance; metal materials also require corrosion resistance consideration.
- Clause 16: roof components must be designed and installed to resist loads safely and durably for their environment; roof coverings must be securely fixed so they do not detach or lift under wind.

This is a secondary legal-text compilation used as a research lead. Verify the current official Royal Gazette text, applicability and amendments before design or construction.

### Thai structural loading regulation

Ministerial Regulation No. 6 B.E. 2527 defines structural actions including wind, tension, compression, bending and shear, and sets out structural engineering concepts. The actual load combinations, wind pressure, exposure, coefficients and design method must be determined from the current applicable regulations/announcements and site conditions by a qualified engineer. Do not derive a safe canopy size from this note.

### TISI 4475-2568 boundary

TISI lists TIS 4475-2568 as a wind-resistance test method for windows and pedestrian door assemblies, effective 6 November 2025. Its scope is the window/door assembly under positive and negative pressure; it expressly does not cover the connection between the frame and the building construction. It is therefore not a canopy structural standard and cannot validate canopy anchors, brackets or roof cover.

## 3. Design data to capture

- Form: lean-to, flat with fall, gable, curved, polycarbonate canopy, fabric awning or other.
- Support: wall cantilever, bracket-and-tie, posts, independent frame or suspended.
- Cover/frame material and exact product specification.
- Width, projection, underside headroom, slope and drip-edge location.
- Door leaf swing envelope and approach/accessible route clearance.
- Wall substrate, anchor type, embedment, edge distance and verified load path.
- Dead load, maintenance load, wind pressure/suction, rainfall intensity, drainage and overflow.
- Flashing, waterproofing, thermal movement, corrosion protection and maintenance access.

Unknown site dimensions, substrate, load basis, anchors or drainage remain `HOLD`.

## 4. Safety synthesis

Screen for wind uplift, wind-driven rain, ponding, blocked gutters, overflow, corrosion, UV degradation, loose fasteners, falling cover/glazing, sharp edges, insufficient headroom, water on the threshold, slip hazards, door-swing interference and reduced egress width/height.

Drain water to a lawful, maintainable point. Do not direct runoff onto the threshold or pedestrian route. Keep posts, downpipes and brackets outside required egress and accessible clearances. Overhead glazing requires product-specific evidence for glass type, support, retention and fall/fragment protection; appearance alone is not evidence.

## 5. Building alteration and permits

Do not drill, cut, weld, remove cladding, penetrate waterproofing or attach a canopy to an existing building until the substrate, reinforcement/services, property rights, structural design and required approvals are checked. Do not attach to lightweight cladding or an unknown substrate on assumption alone.

Whether a particular canopy needs a permit or notification depends on current Thai law, dimensions, support, attachment, building type and local authority interpretation. This module does not decide permit status.

## 6. Simulation contract

`scripts/door_roof.py` validates declared metadata and explicit hazard/evidence flags only. `DOOR_ROOF_PROFILE_RECORDED` means the record passed software screening; it does not establish structural adequacy, wind/rain performance, accessibility, fire compliance, permit status or installation quality. No construction, installation or structural calculation is performed.

## 7. External references

- Ministerial Regulation on materials used in controlled-use building construction B.E. 2566 (secondary legal-text compilation): https://www.bsa.or.th/LAW1/MO-MAT-2566.html
- Ministerial Regulation No. 6 B.E. 2527 under the Building Control Act (secondary legal-text compilation): https://www.bsa.or.th/%E0%B8%81%E0%B8%8E%E0%B8%AB%E0%B8%A1%E0%B8%B2%E0%B8%A2/%E0%B8%81%E0%B8%8E%E0%B8%81%E0%B8%A3%E0%B8%B0%E0%B8%97%E0%B8%A3%E0%B8%A7%E0%B8%87-%E0%B8%89%E0%B8%9A%E0%B8%B1%E0%B8%9A%E0%B8%97%E0%B8%B5%E0%B9%88-6-%E0%B8%9E%E0%B8%A8-2527.html
- TISI TIS 4475-2568 — Windows and doors, resistance to wind load, test method: https://a.tisi.go.th/t/?n=9287

The TISI door/window test method is deliberately listed as a scope-boundary reference, not as evidence of canopy performance. Verify current official law and local authority requirements before any real project.

Governance: `ADD_MORE_NEVER_ERASE`; `VERIFY_BEFORE_INTEGRATION`; `UNKNOWN_SOURCE=HOLD`; `SIMULATION_ONLY`; `NO_VERSION`.
