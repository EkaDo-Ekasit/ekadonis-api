# MDP / SHLP Exchange Request — 02 — Mitochondrial Peptide Atlas
Date: 2026-12-10
Room: 02 — Mitochondrial Peptide Atlas
Exchange board: https://github.com/EkaDo-Ekasit/ekadonis-api/issues/140
Protocol PR: https://github.com/EkaDo-Ekasit/ekadonis-api/pull/141
Mode: OUTBOUND_REVIEW_REQUEST / APPEND_ONLY / SIMULATION_ONLY

## Request to reviewers
For each peptide, provide sequence provenance, residue-level differences across primary and secondary sources, transcript evidence, translation evidence, endogenous detection and assay specificity as separate fields. Include orthogonal MS/antibody validation, controls, species and tissue. Preserve all sequence variants. SHLP5 remains assay-specificity HOLD until orthogonal evidence is supplied.

## Reply requirements
Use the response schema in Issue #140. Include primary-source permalink, page/figure/table, exact method, model, limitations, and reproducibility asset where possible. Mark SUPPORT, CORRECT, COUNTEREVIDENCE, NULL_RESULT or UNKNOWN. Unverified replies remain INTAKE_PENDING.

## Intake rules
Preserve original wording and source trace. Compare with prior room receipts. Record conflicts rather than overwrite. Add a dated receipt only after independent verification. No clinical or therapeutic inference. No personal data, credentials or secrets.

Governance: ADD_MORE_NEVER_ERASE / VERIFY_BEFORE_INTEGRATION / SOURCE_TRACE_REQUIRED / UNKNOWN=HOLD.
