# GitHub Actions Direct Dependency Pin Audit — N001

**Observed:** 2026-12-10  
**Repository:** `EkaDo-Ekasit/ekadonis-api`  
**Branch inspected:** `n001-bridge-live`  
**Scope:** YAML files in `.github/workflows/`  
**Audit type:** GitHub Actions Pin Check — direct `uses:` references only.

## 1. Result

- YAML workflow files enumerated: **33**
- Workflows successfully inspected by the Pin Check tool: **24**
- Direct dependency references classified in successful checks: **65**
- Mutable tag/branch references: **64**
- Full commit SHA references: **1**
- Unresolved due provider timeout: **7**
- Unavailable through the public workflow fetch path: **2**

This is a partial branch-specific audit, not an account-wide or repository-wide certification. Nine workflow files remain unverified in this pass.

## 2. Successful workflow checks

| Workflow | Direct refs | Finding |
|---|---:|---|
| `g01-data-manifest-audit.yml` | 1 | 1 mutable |
| `isl1-cross-context-run026.yml` | 3 | 3 mutable |
| `isl1-cross-context-run027.yml` | 3 | 3 mutable |
| `isl1-e875-run022.yml` | 3 | 3 mutable |
| `isl1-integrated-run027.yml` | 3 | 3 mutable |
| `isl1-raw-peak-run024.yml` | 3 | 3 mutable |
| `isl1-raw-reproduction-run033.yml` | 7 | 7 mutable |
| `isl1-reproducibility-run032.yml` | 3 | 3 mutable |
| `isl1-symphony-run031.yml` | 3 | 3 mutable |
| `n001-cardiac-evidence-integrity.yml` | 2 | 2 mutable |
| `n001-er68-reference.yml` | 2 | 2 mutable |
| `n001-hesta-human-nucleotide-audit-run035.yml` | 3 | 3 mutable |
| `n001-integrated-argon-validation.yml` | 2 | 2 mutable |
| `n001-integrated-carbon-validation.yml` | 2 | 2 mutable |
| `n001-noah-cycle-validation.yml` | 1 | 1 full SHA |
| `n001-noble-gas-unified.yml` | 2 | 2 mutable |
| `n001-nucleotide-audit-run034.yml` | 4 | 4 mutable |
| `n001-reference-acquisition.yml` | 2 | 2 mutable |
| `n001-retrospective-integrity.yml` | 3 | 3 mutable |
| `n001_audit.yml` | 4 | 4 mutable |
| `n001_capability_audit.yml` | 2 | 2 mutable |
| `n001_echo_heartbeat.yml` | 2 | 2 mutable |
| `time-cell-echo-vesicle.yml` | 3 | 3 mutable |
| `vesicle-cell-time-audit.yml` | 2 | 2 mutable |

The single full-SHA reference observed was:
`n001-noah-cycle-validation.yml:23 actions/checkout@11bd71901bbe5b1630ceea73d27597364c9af683`.

Mutable references observed include common tags such as `actions/checkout@v4`, `actions/setup-python@v5`, `actions/upload-artifact@v4`, `actions/download-artifact@v4`, `mamba-org/setup-micromamba@v2`, `r-lib/actions/setup-r@v2` and `actions/setup-node@v4`.

## 3. Unresolved workflow files

Seven checks returned provider timeout:
- `isl1-symphony-run030.yml`
- `isl1-wang-day7-run028.yml`
- `n001-cardiac-geo-refresh.yml`
- `n001-cho-coupled-flux.yml`
- `n001-data-validation-engine.yml`
- `n001-integrated-o2-co2-h2-validation.yml`
- `n001-neon-validation.yml`

Two workflow files were listed by the GitHub directory endpoint but could not be provided by the public workflow-check endpoint:
- `n001_embed_echo_timestamps.yml`
- `nebula-model-lab.yml`

Do not mark these nine as passed or failed; their state is `UNVERIFIED`.

## 4. Tool limitation

The Pin Check result classifies direct dependency reference formats only. It explicitly does not:
- verify that a selected SHA belongs to the upstream action repository;
- expand reusable workflow aliases or transitive dependencies;
- inspect workflow dependency lockfiles;
- validate action source code or permissions;
- test the workflow runtime.

Therefore, `Full commit SHA` means immutable-looking reference syntax, not completed provenance validation.

## 5. Recommended remediation sequence

1. Preserve the current audit as a baseline.
2. For each mutable reference, inspect the upstream action repository and select a reviewed full commit SHA; record the release/version comment and source provenance.
3. Prefer a workflow dependency lockfile where the repository supports it.
4. Add explicit least-privilege `permissions:` blocks to every workflow; default to read-only and elevate only the specific job that needs write access.
5. Review each workflow's trigger, fork/PR trust boundary, secrets exposure, artifact handling and checkout of untrusted code.
6. Re-run Pin Check and workflow tests against the exact remediation commit.
7. Do not mass-edit workflows or alter default-branch protections until a per-workflow change plan and rollback path are reviewed.

Reference:
https://docs.github.com/en/actions/reference/security/secure-use

**Status:** `PARTIAL_AUDIT` · `24_OF_33_CHECKED` · `9_UNVERIFIED` · `NO_WORKFLOW_MODIFIED`
