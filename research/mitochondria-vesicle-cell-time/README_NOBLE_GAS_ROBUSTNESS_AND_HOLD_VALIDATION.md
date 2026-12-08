# N001 Noble-Gas Robustness Validation

Mode: SIMULATION_ONLY | Version: NO_VERSION | Rule: ADD_MORE_NEVER_ERASE

## Purpose
Challenge the existing noble-gas QC detectors with clean controls, injected faults, exact threshold boundaries, just-outside-boundary cases, malformed inputs and cross-room HOLD propagation.

## Test classes
- False-positive controls: clean synthetic isotope, calibration, inventory and recovery records must not produce anomaly flags.
- False-negative challenges: known injected synthetic faults must produce their expected detector issue.
- Boundary checks: exact tolerance is accepted under the current inclusive policy; a value just outside tolerance is flagged.
- Input robustness: negative, NaN and infinite values are rejected.
- HOLD propagation: a high-severity engine result emits six room receipts. Receipts remain quarantined and cannot promote data.
- Release gate: source verification, permission, evidence review, integrity pass and a human reviewer are all required. Successful review moves only to REVIEW_READY; independent review is still required.

## Files
- `NOBLE_GAS_FALSE_POSITIVE_FALSE_NEGATIVE_BOUNDARY_HOLD_SYNTHETIC_2026-12-08.json`
- `n001_noble_gas_test_metrics.py`
- `n001_noble_gas_hold_router.py`
- `tests/test_n001_noble_gas_fp_fn_boundary_hold.py`

The unified engine imports the HOLD router and includes a `hold_propagation` receipt whenever any HIGH/CRITICAL issue exists. This is a result payload only; it does not automatically edit, quarantine, delete or promote source files in the six rooms. The six room crosslinks and global registry entry are append-only governance references.

## Run
```bash
python -m unittest discover -s research/mitochondria-vesicle-cell-time/tests -p 'test_n001_noble_gas*.py' -v
```

## Interpretation
False-positive and false-negative rates are calculated only over the explicit synthetic labeled test cases. They are not estimates of field performance or clinical/laboratory diagnostic accuracy. Boundary tolerances are fixture policy values, not validated instrument acceptance limits. A PASS is software-test evidence only; it is not gas certification, physical leak proof, laboratory validation, or biological evidence.
