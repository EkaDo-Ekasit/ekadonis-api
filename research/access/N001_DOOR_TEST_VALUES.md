# N001 DOOR TEST VALUES — Nonthaburi / Bangkok / Nakhon Pathom

- Record: `N001-DOOR-TEST-VALUES-001`
- Canon: `NO_VERSION`
- Mode: `SIMULATION_ONLY`
- State: `TEST_MATRIX_AND_EMPTY_SITE_REGISTER`

## Purpose

Create one comparable register for door and doorset tests at sites in Nonthaburi, Bangkok and Nakhon Pathom. The province is a location label only. It does not automatically assign a wind-pressure class, rainfall intensity, seismic demand, acceptance class or pass/fail result.

## Standards and test families identified

| Test | Thai reference | What it addresses | Critical scope limit |
|---|---|---|---|
| Manual operating forces | TIS 4483-2568 | Opening, closing, entering/exiting, locking/unlocking force for manually operated pedestrian doors | Not automatic doors or emergency-exit devices |
| Wind resistance | TIS 4475-2568 | Positive/negative pressure test of window and pedestrian-door assemblies | Excludes frame-to-building connection and glass strength |
| Air permeability | TIS 4476-2568 | Air leakage of assembled windows and pedestrian-door sets | Excludes frame-to-building joint |
| Soft/heavy body impact | TIS 4479-2568 | Door impact-resistance test method | Test energy/configuration and acceptance must follow complete standard |
| Fire resistance | TIS 1335 Part 1-2567 | Fire testing of door/shutter assemblies | A test method is not itself a rating or approval |
| Smoke leakage | TIS 1341 Part 1-2567 | Ambient/medium-temperature leakage tests for smoke-control doors/shutters | Use applicable classification and exact test conditions |
| Seismic diagonal deformation | TIS 4487-2568 | Door opening performance under in-plane diagonal deformation | Does not assign site seismic demand |

The Thai TISI catalogue identifies TIS 4483, 4475, 4476 and 4479 as effective 6 November 2025; TIS 4487 is effective 12 November 2025. TIS 1335 Part 1 and TIS 1341 Part 1 became effective 22 February 2025.

## Regional test design

Each province receives the same core test schema, then site-specific inputs are added after survey:
- Exact site address/district/subdistrict and building use.
- Door type, dimensions, material, frame, hardware, seals and specimen ID.
- Installation details and wall/frame interface.
- Exposure, building height, terrain/shielding and design pressure from the applicable engineer.
- Test date, laboratory, method edition, calibration evidence and raw results.

Do not use provincial averages as a substitute for design wind pressure or water exposure. For all three provinces, the register currently has seven test rows with no actual measurements.

## Data fields and units

- Operating force: newtons (N).
- Wind resistance: pressure (Pa), deflection/residual deformation (mm), damage and post-test operation.
- Air permeability: differential pressure (Pa), leakage rate with explicit unit and specimen area.
- Impact: impact body type, energy (J), height (m), impact point and damage.
- Fire: target classification (minutes), actual test duration, integrity and insulation outcomes.
- Smoke leakage: temperature (°C), differential pressure (Pa), leakage rate and unit.
- Seismic deformation: imposed displacement (mm), deformation ratio and post-deformation operability.

The precise reporting units and acceptance criteria must follow the full referenced standard, test configuration, product classification and applicable building requirements.

## Why no pass/fail thresholds are prefilled

A standard test method defines how to test; it does not always establish the product's acceptance class or a universal value. Required thresholds depend on door type, intended use, product specification, building classification and applicable regulatory requirements. Do not invent a universal Newton, Pascal, leakage, impact, fire-minute or deformation limit.

## Current site register

| Province | Planned test rows | Actual result records | Status |
|---|---:|---:|---|
| Nonthaburi | 7 | 0 | HOLD — no lab data |
| Bangkok | 7 | 0 | HOLD — no lab data |
| Nakhon Pathom | 7 | 0 | HOLD — no lab data |

All 21 site-test rows remain `HOLD_NO_TEST_DATA`. This is deliberate: no laboratory report or field measurement was supplied.

## References

- TIS 4483-2568 — https://a.tisi.go.th/t/?n=9295
- TIS 4475-2568 — https://a.tisi.go.th/t/?n=9287
- TIS 4476-2568 — https://a.tisi.go.th/t/?n=9288
- TIS 4479-2568 — https://a.tisi.go.th/t/?n=9291
- TIS 1335 Part 1-2567 — https://a.tisi.go.th/t/?n=7997
- TIS 1341 Part 1-2567 — https://a.tisi.go.th/t/?n=7998
- TIS 4487-2568 — https://a.tisi.go.th/t/?n=4487-2568

Governance: `ADD_MORE_NEVER_ERASE`; `VERIFY_BEFORE_INTEGRATION`; `UNKNOWN_SOURCE=HOLD`; `SIMULATION_ONLY`; `NO_VERSION`.
