# Repository Audit — ekadonis-api

**Audit date:** 2026-12-08  
**Review branch:** account-wide-audit-20261208  
**Mode:** additive documentation only; no runtime code changed.

## Evidence register

- **VERIFIED:** Default-branch `package.json` declares Node.js, `index.js` as entry point, and only a `start: node index.js` script with Express dependency.
- **VERIFIED:** The inspected default-branch `index.js` begins with Python imports (`sqlite3`, `json`, `requests`, `os`, `datetime`, `typing`) and Python class syntax.
- **HOLD:** The declared Node runtime and Python source syntax are inconsistent at the inspected default-branch snapshot. This may be a legacy or incomplete file; do not execute or rewrite until intended runtime and canonical source are confirmed.
- **VERIFIED:** The separate `n001-bridge-live` branch contains the N001 Er-68 reference dataset README, global cross-room registry, and six room crosslink files:
  - `01-genome-epigenome-atlas`
  - `02-mitochondrial-peptide-atlas`
  - `03-energy-ion-homeostasis`
  - `04-organelle-vesicle-network`
  - `05-organ-signal-network`
  - `06-cell-time-aging-atlas`
- **VERIFIED:** The N001 crosslink records explicitly distinguish documented relationships/research hypotheses from automatic causation.
- **CI_NOT_RUN:** No successful Actions run was inspected for the Er-68 workflow or this review branch.
- **SYNTHETIC:** Er-68 test fixtures are synthetic and remain distinct from reference values; no physical synthesis or biological validation is claimed.
- **HOLD:** Default branch and N001 feature branch are separate lines of work. This audit does not merge them.

## Gaps and next checks

1. Confirm intended runtime for default-branch `index.js`; then add a language-appropriate build/test command.
2. Keep N001 work on its dedicated feature branch until the project owner reviews the PR.
3. Validate JSON schemas, isotope completeness, provenance, and room-link integrity in CI.
4. Ensure tests never label synthetic fixtures as empirical reference observations.
5. Add branch-specific evidence for all six rooms and preserve each room's lineage.
6. Verify workflow permissions are least-privilege and external Actions are pinned to immutable commit SHAs before enabling privileged workflows.

## External references

- GitHub Actions secure use: https://docs.github.com/en/actions/reference/security/secure-use
- OWASP DevSecOps pipeline security: https://owasp.github.io/DevSecOpsGuideline/
- NIST SP 800-204D: https://csrc.nist.gov/pubs/sp/800/204/d/final
- FAIR principles: https://www.gofair.foundation/fair-principles
- W3C PROV: https://www.w3.org/TR/prov-overview/

## Status

`VERIFIED` = inspected repository files and branch content only.  
`SYNTHETIC` = test fixtures only. `CI_NOT_RUN` = no passing workflow evidence. `HOLD` = runtime mismatch and unverified CI/security.
