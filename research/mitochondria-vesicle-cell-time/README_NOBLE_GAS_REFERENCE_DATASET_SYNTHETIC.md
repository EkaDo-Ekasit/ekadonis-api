# N001 Noble Gas Reference Dataset — Synthetic Fixture

**Classification:** `SYNTHETIC_TEST_DATA`  
**Evidence status:** `SYNTHETIC_NOT_REAL_MEASUREMENT`  
**Mode:** `SIMULATION_ONLY`  
**Version:** `NO_VERSION`  
**Preservation rule:** `ADD_MORE_NEVER_ERASE`

## Purpose

This deterministic illustrative fixture exercises the N001 Noble Gas Unified Engine across He, Ne and Ar, including all four evidence layers and the composed upstream validation chain.

It is not a natural sample, laboratory observation, certified reference material, vendor specification, industrial plant record or geological reference dataset. All identifiers use the `SYNTH-` prefix. Numeric values are invented solely to test data contracts and calculations.

**Do not use these values for geochemical source attribution, isotope interpretation, calibration of real instruments, equipment sizing, process design, safety decisions, purity certification or scientific claims.**

## Files

- `NOBLE_GAS_REFERENCE_DATASET_SYNTHETIC_2026-12-08.json` — complete input fixture.
- `tests/test_n001_noble_gas_reference_dataset.py` — end-to-end integration tests.
- `n001_noble_gas_unified_engine.py` — four-layer He-Ne-Ar QC engine.
- `n001_noble_gas_unified_input.schema.json` — input contract.
- `.github/workflows/n001-noble-gas-unified.yml` — test workflow.

## Four calculation layers

1. **Bulk gas:** mole fractions on an explicitly declared wet/dry basis; composition closure is checked.
2. **Isotope signature:** gas-specific isotope ratios with instrument, standard, timestamp, mass-bias, blank and interference-correction metadata.
3. **Inventory:** species inventory uses `n_i = y_i P_abs V / (Z R T) + n_i,dissolved`. The compressibility factor is supplied, not inferred. The time-series derivative is a net inventory change only.
4. **Recovery:** `recovery_i = product_i / feed_i`. Tail, measured loss and accumulation close the species balance. Product purity and specific energy remain separate metrics.

## Upstream composition

The same synthetic input also exercises the existing sequence:

`O2/CO2 base QC → Hydrogen QC → Argon QC → Neon QC → Noble Gas Unified QC`

The test harness verifies the full upstream engine is invoked and that no HIGH/CRITICAL issue is produced for this deliberately complete fixture. A passing result means only that the configured offline software checks accept the synthetic input.

## Expected test coverage

- 5 synthetic dataset integration tests.
- 7 Noble Gas Unified Engine unit tests.
- 24 existing upstream validation tests.

## Scientific and data-quality guardrails

- He, Ne and Ar have distinct isotope systems; isotope ratios are not interchangeable.
- Reference compositions and isotope ratios are contextual, not universal acceptance limits.
- Bulk composition, isotope signature, PVT inventory, gross process streams, net inventory change, molar recovery, purity and energy intensity are distinct quantities.
- Net inventory change is not gross production, uptake, feed or product flow.
- Industrial noble-gas production is generally recovery/separation and purification of existing gas species, not elemental synthesis.
- Software PASS is not instrument calibration certification, gas purity certification, process safety approval, isotope-source proof or age determination.
- Real sample data must be separately supplied with provenance, units, standards, calibration certificates, method and uncertainty; never overwrite this fixture with real observations.
