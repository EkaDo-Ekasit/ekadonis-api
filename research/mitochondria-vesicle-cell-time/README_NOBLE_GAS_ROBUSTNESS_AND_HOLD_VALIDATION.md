# N001 Noble-Gas Robustness and HOLD Validation

Mode: SIMULATION_ONLY | Version: NO_VERSION | Rule: ADD_MORE_NEVER_ERASE

## Scope
Synthetic tests challenge the anomaly engine beyond injected positive faults:
- False-positive controls: clean synthetic records must remain unflagged.
- False-negative controls: injected isotope interference, calibration drift, inventory imbalance and recovery closure faults must be detected.
- Boundary values: exact inclusive tolerance is accepted; values just outside are flagged.
- Invalid numerical inputs: negative, NaN and infinity are rejected.
- HOLD propagation: one quarantined, lineage-preserving receipt per configured room; no automatic promotion or release.

## Artifacts
- `NOBLE_GAS_FALSE_POSITIVE_FALSE_NEGATIVE_BOUNDARY_HOLD_SYNTHETIC_2026-12-08.json`
- `n001_noble_gas_test_metrics.py`
- `n001_noble_gas_hold_router.py`
- `tests/test_n001_noble_gas_fp_fn_boundary_hold.py`
- Six room `crosslinks.json` files append a `QUALITY_HOLD_PROPAGATION` link to this test protocol.

## HOLD lifecycle
`HOLD -> REVIEW_READY -> INDEPENDENT_REVIEW_REQUIRED`

Release to review requires source verification, permission, evidence review, integrity pass and a named human reviewer. The router never sets `ACCEPTED`, never clears a HOLD automatically, and does not write to external instrument systems. A missing source/provenance field keeps the event in HOLD.

## Metrics
Confusion-matrix counts TP, FP, TN, FN and rates are calculated only from labeled synthetic cases. A zero FP/FN count in this small deterministic fixture set is a test expectation, not a statistically validated real-world performance estimate. Production sensitivity/specificity requires representative, independently labeled real-world data and predeclared acceptance criteria.

## Scientific and safety limits
All values and IDs are synthetic. Tolerances are test inputs, not noble-gas laboratory standards. An inventory residual is not proof of a physical leak. No sample identity, instrument calibration, gas purity, process recovery, clinical/biological effect or operational readiness is validated.

## External methodology references
- NIST/ASB Best Practice Recommendation for Validation of Forensic DNA Software: positive, negative, boundary, fuzz, reliability and regression testing selected by risk/complexity.
- FDA, General Principles of Software Validation: normal inputs alone are insufficient; robustness should include unexpected and invalid inputs, boundary analysis and combinations.
- NASA Software Engineering Handbook SWE-068: document procedures, expected ranges, inconclusive results, anomalies and pass/fail outcomes.
