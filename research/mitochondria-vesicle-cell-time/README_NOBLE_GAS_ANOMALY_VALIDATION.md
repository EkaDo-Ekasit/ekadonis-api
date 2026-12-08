# N001 Noble-Gas Anomaly Validation

Mode: SIMULATION_ONLY | Version: NO_VERSION | Rule: ADD_MORE_NEVER_ERASE

This add-on is now called by `n001_noble_gas_unified_engine.py` when an `anomaly_suite` object is supplied. The unified result includes the anomaly-suite receipt and emits each detected anomaly into the engine issue list. It tests four injected fault classes against isolated synthetic fixtures:
1. Isotope interference: unresolved interfering species / affected m/z / unvalidated correction.
2. Calibration drift: regression slope of QC residual (observed minus reference) over sequence position exceeds an explicitly configured limit.
3. Inventory leakage: unexplained species-balance residual. This is a diagnostic flag, **not proof of a physical leak**.
4. Recovery balance failure: feed minus product, tail, measured loss and accumulation exceeds the declared tolerance.

## Files
- `NOBLE_GAS_ANOMALY_CASES_SYNTHETIC_2026-12-08.json`
- `n001_noble_gas_anomaly_guard.py`
- `tests/test_n001_noble_gas_anomaly_guard.py`
- `NOBLE_GAS_ANOMALY_CROSS_ROOM_MAP.json`

## Run
```bash
python -m unittest research/mitochondria-vesicle-cell-time/tests/test_n001_noble_gas_anomaly_guard.py -v
python -m unittest discover -s research/mitochondria-vesicle-cell-time/tests -p 'test_n001_noble_gas*.py' -v
```

All records are synthetic and clearly prefixed SYNTH-. The suite does not control instruments, validate a laboratory method, certify gas, establish a physical leak, or approve a process. Thresholds are test-policy inputs, not universal standards. A clean software test is not laboratory validation.

## Evidence basis
The FIRMS Good Practice Guide for IRMS (3rd ed., 2025) describes the need to evaluate isobaric interference, calibration/normalisation, QC materials and reject results outside validated criteria; it cautions against over-correction. Noble-gas mass-spectrometry literature describes procedural blanks and standards as checks on sensitivity, stability, leaks and residual background. These sources guide test categories only; synthetic limits here are not copied as laboratory acceptance limits.
