# N001 Data Validation Engine
Mode: SIMULATION_ONLY / NO_VERSION / ADD_MORE_NEVER_ERASE

Offline QC for independent O2 flux, CO2 flux and oxygen-isotope streams.

## Run
\`\`\`bash
python3 research/mitochondria-vesicle-cell-time/n001_data_validation_engine.py input.json --output qc_report.json
\`\`\`
Exit 0 = PASS or PASS_WITH_WARNINGS; exit 2 = HOLD.

## Checks
- ISO-8601 timestamps with timezone; duplicate, order, non-finite and optional gap checks.
- Linear calibration fit from reference/observed pairs; policy-driven R-squared, slope and intercept checks; provenance required.
- Isotope correction solves the instrument-specific 3x3 response matrix after background subtraction; computes normalized m/z 32/34/36 fractions and differences from supplied natural-abundance vector.
- C/O elemental residuals only when system boundary, all fluxes and uncertainty-based tolerances are supplied.

## Scientific guardrails
No universal O2:CO2 ratio is assumed. Net O2 is not gross O2 evolution when O2 uptake occurs; net CO2 assimilation is not automatically gross fixation. Isotope correction requires instrument-specific matrix/background and measured water 18O enrichment. A PASS is a data-QC result, not proof of a biological mechanism. The engine does not control instruments.

No experimental data, calibration runs or isotope experiments are included. Thresholds must be configured from instrument specifications, validated standards, uncertainty budgets and protocol.
