# NEBULA TRAVEL LUGGAGE SYSTEM — 001

User request: กระเป๋า ลาก เดินทาง
Project: NEBULA N-001 / ARAYA AUTO ECHO
Root: 1co-TGPSC-Hold
Division: E-LIVING × E-MATERIALS
Mode: SIMULATION_ONLY
Version: NO_VERSION
Change policy: ADD_MORE_NEVER_ERASE

## 1. Purpose
Create a reusable research and product-system record for wheeled travel luggage: suitcase structure, dimensions and mass, wheel/handle/zipper/lock performance, material and repairability, airline baggage eligibility, packing safety, and time-stamped custody/arrival events.

This is not a purchase, product certification, airline booking, baggage reservation, tracking service or physical-device controller.

## 2. Product architecture

### A. Physical bag
- Form factor: carry-on spinner, checked suitcase, two-wheel trolley, soft-sided travel case, or modular travel bag. Keep form factor selectable; no single configuration is presumed.
- Shell/body: polycarbonate, polypropylene, ABS, aluminium, textile or other material; record supplier grade and test evidence rather than inferring performance from material name.
- Mobility: wheel count, diameter, tread material, bearing, axle, caster mount, replaceability and brake if present.
- Handle: telescopic stage count, extension lock, grip, wobble, pull load and cycle test.
- Closure: zipper type/chain, slider, seam, lock, TSA-compatible lock if applicable; never store lock combinations.
- Interior: divider, compression straps, lining tear resistance, pockets and repair access.
- Expansion: external dimensions must be recalculated in expanded state.
- Identity: non-sensitive local asset ID; avoid publishing serial numbers or baggage tag numbers.

### B. Trip-fit engine
For each segment, store carrier and operating carrier, cabin/class and fare family where relevant, route/date in a local private store, permitted cabin dimensions and mass, checked-piece count, per-piece mass and linear dimensions, special-item constraints, source URL, checked-at timestamp, effective date and expiry/recheck date.

Measure the bag at its widest points, including wheels, handles, feet and side pockets. Do not use IATA's general reference dimension as a universal allowance. The airline's current published rule and conditions of carriage govern.

### C. Battery and smart-bag safety gate
Keep four types separate:
1. Power bank — standalone portable battery.
2. Spare/loose battery — not installed in a device.
3. Installed smart-luggage battery — powers tracker, charging or motorized components.
4. Battery installed in a personal electronic device packed inside the suitcase.

Thailand aviation reference from the CAAT passenger dangerous-goods listing:
- Power banks: maximum two per person; up to 100 Wh; above 100 Wh and up to 160 Wh requires operator approval; not in checked baggage; rating must be clearly marked; protect against short circuit.
- CAAT further says do not charge a power bank or use it to charge another device while on board; keep it readily accessible and not in the overhead compartment.
- Spare lithium batteries are carry-on only and terminals must be protected.
- Luggage with a non-removable lithium battery is limited to 0.3 g lithium metal or 2.7 Wh lithium-ion. A removable battery must be removed before the bag is checked and carried in the cabin. Non-removable installed batteries above those limits are forbidden.
- These are jurisdiction/source-specific reference rules. Recheck CAAT, every operating airline and any transit-country authority before travel; a carrier may be stricter.

The validator intentionally does not issue legal clearance or green-light a real trip.

### D. Packing and custody event ledger
Suggested event types: BAG_REGISTERED, DIMENSIONS_MEASURED, WEIGHT_MEASURED, CONTENTS_CHECKED_LOCAL, BATTERY_SCREENED, BAG_CLOSED, CHECKED_IN, ACCEPTED_BY_CARRIER, TRANSFER_OBSERVED, ARRIVED, DAMAGE_OBSERVED, CLAIM_OPENED, REPAIRED, RETIRED.

Only non-sensitive status metadata belongs in public records. Passenger identity, itinerary, PNR, passport data, addresses, precise live location, baggage-tag IDs, photos of contents and private claim documents remain local/private.

### E. Evidence & service record
Keep manufacturer claims, independent lab test results, field observations, synthetic simulation and repair receipts separate. A source claim is not a physical test result. A synthetic fixture is not a measurement. A test method is not a pass certificate.

## 3. Mechanical design and test matrix
Test the loaded sample under defined load, temperature, surface and cycle conditions. Record sample serial locally, test rig, calibration, method revision, operator, result and failure mode.

- Wheels/casters: rolling endurance, uneven-surface impacts, wear, bearing play, axle and mount retention.
- Telescopic handle: extension/retraction cycling, pull load, snatch, wobble and lock retention.
- Shell/body: drop, corner impact, compression, tumble, puncture and abrasion as appropriate.
- Zipper/closure: opening cycles, lateral strength, burst/overpacking resistance, slider retention.
- Locks/hardware: cycle, corrosion and tamper/retention evaluation; no security guarantee from a TSA mark.
- Textile/interior: abrasion, seam/strap pull, lining tear, water repellency and colourfastness.
- Environmental: temperature/humidity conditioning and post-conditioning function.
- Repairability: replaceable wheel/handle modules, accessible fasteners, parts availability and repair instructions.

Public references include SATRA luggage test guidance and CTC-P-BA-014 rolling-system endurance. CTC describes a weighted trolley pulled via its telescopic handle on an obstacle treadmill, generally at 5 km/h, with distance to irreversible deterioration recorded. These references do not establish a universal pass threshold for this design.

## 4. Cross-room routing
Project room routing is metadata only:
- M01 SPACE_STATION_SURVIVAL — resilience, long-haul continuity, damage and repair preparedness.
- M02 STARLIGHT_ONE — product catalogue, form-factor comparison and user-facing specification.
- M03 NEBULA_BRAIN — trip-fit rules, evidence normalization and conflict detection.
- M04 ERA_LOST_ARCHIVE — append-only bag history, test reports, repair and claim lineage.
- M05 SCIENCE_LAB — materials, wheel, handle, shell and zipper validation.
- M06 COSMIC_EXPLORATION — travel scenarios, interline transfer and journey-state modelling.

This product domain is not biological. Existing Human Cell Time Organ Atlas rooms are not populated with luggage data; no biological equivalence or physiological cross-link is claimed.

## 5. Integration with TIME-CELL ECHO VESICLE
Use the existing versionless Echo event envelope to preserve event ID and monotonic sequence; source, observation and record times separately; source, destination, scope and permission; integrity-chain references and HOLD/ACCEPT state.

Echo carries evidence and state changes only. It does not grant permission, establish source truth, track people, unlock locks, actuate wheels, operate a motor or connect to a live airline system. Default permission remains HOLD.

## 6. Data governance
SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD
- USER_PROVIDED != VERIFIED
- UNKNOWN_SOURCE = HOLD
- VERIFY_BEFORE_INTEGRATION
- ADD_MORE_NEVER_ERASE
- No secrets, personal data, booking references, identity data, private tracking URLs or sensitive packing lists in public GitHub.
- No external account integrations, purchases, bookings, messages or device control.
- No product claims, material certification, regulatory clearance or airline acceptance without direct evidence.
- No account-wide mass fanout to repositories not inspected for relevance.

## 7. Current research snapshot
- CAAT passenger dangerous-goods listing read; power-bank and installed smart-luggage battery details recorded in the rule register.
- CAAT October 25, 2026 notice recommends checking airline rules before packing and taking photos of bag exterior and contents as private claim evidence; do not publish those photos to GitHub.
- IATA passenger baggage guidance confirms cabin allowance varies by airline, cabin class and aircraft type.
- SATRA luggage testing guidance and CTC wheel endurance method reviewed.
- No specific airline, itinerary, bag sample, manufacturer, physical test report or product purchase was supplied. Live trip eligibility and product quality remain NOT_ASSESSED.
- GitHub and Slack public searches did not find an existing luggage module or substantive public discussion in the searched scope. Private Slack channels and DMs were not searched.

## 8. Release gates
No production integration, purchasing, public product release, airline rule auto-clearance or physical testing claim. First review the spec and synthetic validator; then separately scope any real sample, airline route, private data store or external connector.
