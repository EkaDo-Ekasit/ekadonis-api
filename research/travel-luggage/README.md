# NEBULA TRAVEL LUGGAGE SYSTEM

Status: REFERENCE_ONLY / SIMULATION_ONLY / NO_VERSION
Project: NEBULA N-001 / ARAYA AUTO ECHO
Division: E-LIVING + E-MATERIALS
Rule: ADD_MORE_NEVER_ERASE

## Module contents
- NEBULA_TRAVEL_LUGGAGE_001.md — system architecture, product requirements and evidence boundaries.
- NEBULA_TRAVEL_LUGGAGE_001.json — machine-readable module manifest.
- TRAVEL_BAG_SCHEMA.json — luggage asset data contract, including optional colourway metadata.
- RED_COLORWAY_ADDENDUM.md / .json — red colour family proposal and verification plan.
- RED_COLORWAY_SOURCES.md — public references for red colourways and descriptive baggage colour code.
- AIR_TRAVEL_RULES_TH_2026.json — Thailand aviation baggage safety reference.
- LUGGAGE_TEST_PLAN.json — mechanical/material test plan; proposed targets are not certifications.
- ROOM_ROUTING.json — six-room project routing metadata and domain boundaries.
- SYNTHETIC_FIXTURES.json — explicitly synthetic test cases.
- SOURCES.md — public-source register.
- validate_travel_luggage.py and test_travel_luggage.py — offline metadata checks.

## Design principle
A rolling travel bag is a physical asset with measurable dimensions, mass, rolling components, closure system, material properties, battery configuration, trip-specific acceptance rules and append-only journey events. Colourway is optional metadata; it does not imply durability, colourfastness or certification.

The red proposal starts with a matte/fine-texture high-visibility red shell, dark protective trim and neutral interior. Crimson, burgundy, oxide red and red-pattern alternatives remain separate design proposals. Final colour matching requires a physical swatch and declared colour standard. UV, abrasion, rub-transfer and cleaning compatibility need defined tests before performance claims.

The module reuses the existing TIME-CELL ECHO VESICLE as a time-provenance envelope. The Echo capsule records data events only; it does not track a person, open a bag, unlock a lock, control a motor or execute a physical action.

## Start
1. Register the bag's empty mass, external dimensions including wheels/handles, shell/fabric, wheel type, handle and lock.
2. Record optional colourway, finish, physical swatch and supplier/batch evidence separately from material identity.
3. Select the actual airline and every operating carrier on the itinerary.
4. Load the current carry-on/checked allowance and dangerous-goods rules from each carrier and applicable aviation authority.
5. Classify each battery separately: power bank, spare battery, installed smart-bag battery, or device battery.
6. Pack, weigh and photograph the bag locally; never publish personal contents or travel identifiers to this public repository.
7. Record hand-off and arrival events only with minimum necessary metadata.

## Safety and evidence
- Airline-specific rules override generic size examples; dimensions include wheels, handles, feet and side pockets.
- For Thailand, the CAAT passenger dangerous-goods listing is a key reference. Recheck CAAT and the airline before each flight.
- A rule record expires for operational use when its recheck date is reached or the carrier/route changes.
- Mechanical and colour test methods are references, not product certification. Only an identified lab report can establish that a physical sample passed.
- No personal itinerary, passenger name, booking reference, passport number, home address, baggage tag number, private tracking link, valuables inventory, lock combination or credentials are stored here.

## Validation
python -m unittest discover -s tests -p 'test_travel_luggage.py' -v
python research/travel-luggage/validate_travel_luggage.py

A pass validates metadata and synthetic cases only. It does not certify a physical suitcase, determine live airline acceptance, or confirm a real trip.
