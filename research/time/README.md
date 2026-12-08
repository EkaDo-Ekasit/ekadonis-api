# N001 Time Gate System

- Record: `N001-TIME-GATE-SYSTEM-001`
- Parent: `1co-TGPSC-Hold / NEBULA N-001`
- Canon: `NO_VERSION`
- Mode: `SIMULATION_ONLY`
- Default gate input: `t = 11.67`
- Configured interval: `[11.60, 11.70]`, both endpoints included
- Predicate: `11.60 <= t <= 11.70`

## What this engine does

It evaluates a supplied numeric scalar against a configured interval. It is deterministic, offline, and side-effect-free. It does not read the system clock, schedule tasks, control a device, or infer a physical unit.

## Canonical test vectors

| Input | Result | Explanation |
|---:|---|---|
| 11.5999 | REJECT | below lower bound |
| 11.60 | PASS | inclusive lower boundary |
| 11.61 | PASS | inside interval |
| 11.67 | PASS | source-confirmed application default |
| 11.70 | PASS | inclusive upper boundary |
| 11.71 | REJECT | above upper bound |
| 11.76 | REJECT | farther above upper bound |
| invalid text | HOLD | cannot parse finite decimal |

## State contract

- `PASS_IN_WINDOW`: valid scalar satisfies the predicate.
- `REJECT_OUT_OF_WINDOW`: valid scalar is outside the interval.
- `HOLD_INVALID_INPUT`: malformed, NaN, or infinite input.
- `HOLD_INVALID_CONFIGURATION`: malformed bounds or lower bound greater than upper bound.

The default boundary mode is CLOSED (inclusive). An OPEN interval is available as an explicit configuration option and has its own tests. The engine does not silently swap reversed bounds.

## Provenance and semantics

A read-only inspection of `EkaDo-Ekasit/ForyouMyson/main/src/services/physics.ts` found `INITIAL_EKADONIS_STATE.t = 11.67`, `T_range = [11.60, 11.70]`, and an inclusive comparison. This confirms an application-level time-window gate parameter, not a physical measurement. No unit is declared.

NIST and BIPM define the SI second using the caesium-133 hyperfine transition frequency. These sources do not assign seconds to this application's scalar. Likewise, the quantum phase term `Et/ħ` requires time expressed in seconds and a defined physical model/state; this engine does not calculate it.

## Frequency-energy separation

- Photon energy uses `E = h f`.
- Period for ordinary frequency uses `T = 1/f`.
- This gate uses a separate scalar `t`.
- No conversion or equation links `t` to the 787 Hz or 787 THz cases.

## Run locally

```bash
python -m unittest discover -s tests -p "test_time_gate.py" -v
python scripts/time_gate.py 11.67
```

## Governance

`ADD_MORE_NEVER_ERASE`; `VERIFY_BEFORE_INTEGRATION`; `UNKNOWN_SOURCE=HOLD`; `SIMULATION_ONLY`; `NO_VERSION`.

M01–M06 routes are recorded as reference routes in the JSON manifest. This PR does not claim direct writes into separate room systems or automatic Slack publication.


## Synthetic test matrix expansion — 2026-12-09

- Machine-readable fixture: `research/time/N001_TIME_GATE_TEST_MATRIX.json`.
- 42 explicit cases cover closed/open boundaries, just-inside/just-outside values at high decimal precision, equivalent decimal/scientific notation, whitespace and signs, negative values, NaN/sNaN/infinities, null/boolean/text inputs, custom intervals, zero-width intervals and malformed configurations.
- A deterministic 121-point sweep from 11.590 through 11.710 in 0.001 increments checks the entire local boundary neighborhood without random seeds or external dependencies.
- Metamorphic checks cover repeatability, input-order independence, custom-interval isolation and exact Decimal comparison without tolerance or rounding.
- All values are synthetic software test fixtures, not measured clock values, biological data or physical observations.

## Expected state interpretation

- Valid finite scalar inside configured interval: `PASS_IN_WINDOW`.
- Valid finite scalar outside interval: `REJECT_OUT_OF_WINDOW`.
- Invalid scalar including null, boolean, malformed text, NaN or infinity: `HOLD_INVALID_INPUT`.
- Invalid bounds, reversed bounds, non-finite bounds or unknown boundary mode: `HOLD_INVALID_CONFIGURATION`.
- Unit remains UNKNOWN. The test matrix does not assign seconds or establish a physical-time source.
