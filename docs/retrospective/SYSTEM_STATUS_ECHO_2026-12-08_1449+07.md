# NEBULA N-001 system status echo — 2026-12-08 14:49 +07

STATUS_KIND=APPEND_ONLY_OPERATIONAL_SNAPSHOT
BRANCH=n001-bridge-live
OBSERVED_HEAD=6cb95aebce4cb64d197026d59aba79d3c6084a7e
MAIN_WRITE=NOT_PERFORMED
MERGE_TO_MAIN=NOT_PERFORMED
SIMULATION_ONLY=TRUE
TGPSC_CELL_TIME_ECHO=NO_VERSION
ADD_MORE_NEVER_ERASE=TRUE

## GitHub Actions verified at snapshot

| Workflow | Run | Result | Artifact |
|---|---:|---|---|
| N001 public cardiac GEO refresh | 47963559330 | SUCCESS | n001-cardiac-geo-refresh-33 (9,345,471 bytes) |
| N001 cardiac evidence integrity | 47963559341 | SUCCESS | no artifact declared |
| N001 branch audit | 47963559358 | SUCCESS | n001-build-and-governance-1124 (12,145,766 bytes) |
| N001 retrospective integrity audit | 47963559423 | SUCCESS | n001-retrospective-audit-42 (686 bytes) |

These are GitHub Actions workflow results, not biological experiments, clinical validation, hardware activation or proof of external system-wide synchronization.

## Cardiac genomics data state

- Day-5 CPC (Dobreva et al. 2019) and Day-7 EB (Wang et al. 2016) remain independent strata from download through peak-to-gene/RNA linkage.
- Public GEO supplementary data and metadata are retained in the workflow artifact and generated reports.
- BED-like coordinate export: 41,063 intervals across Day-5 CPC ATAC, Day-7 EB ISL1 ChIP and Day-7 EB JMJD3 ChIP.
- MACS XLS coordinates are retained separately; observed MACS-to-BED start-minus-one conversion is documented, and 1,004 JMJD3 MACS intervals without BED matches remain preserved.
- Day-5 CPC ATAC-to-RNA symbol association: 13,712 genes. The supplied ATAC peak file is control ATAC; it is not a condition-matched differential ATAC contrast.
- Day-7 EB ChIP-to-Cuffdiff symbol association: 3,321 genes. The processed Cuffdiff supplement is condition-level, not replicate-level raw RNA counts.
- Gene-symbol association is not a same-cell pairing, causal link, or proof that a peak regulates the linked gene.
- mm9 retained; raw coordinates preserved; no liftover or cross-stage pooling.

Canonical report: reports/cardiac_genomics/README.md
Generated tables: reports/cardiac_genomics/
Workflow: .github/workflows/n001-cardiac-geo-refresh.yml
Workflow run: https://github.com/EkaDo-Ekasit/ekadonis-api/actions/runs/47963559330

## Runtime mismatch — planned, not repaired

Observed:
- package.json declares main=index.js and start=node index.js.
- index.js begins with Python imports and Python type annotations, not valid Node.js module syntax.
- This is a confirmed language/entrypoint mismatch in the inspected files; actual production deployment state has not been established.

Safe remediation sequence:
1. HOLD the existing index.js and package.json contents; preserve their history and checksums.
2. Inventory the repository for the intended Python service entrypoint, dependency lock/requirements, ASGI/WSGI framework, expected routes and deployment target.
3. Add a separately named, side-by-side entrypoint for the confirmed intended runtime; do not overwrite index.js during discovery.
4. Add isolated startup, import, route and health-check tests for that entrypoint.
5. Document the Node-vs-Python architecture decision and migration/rollback plan.
6. Only after explicit approval, update package scripts/deployment configuration in a dedicated commit or PR; preserve a rollback path.
7. Run CI and verify the intended deployment target before calling the runtime migration complete.

Current runtime status: OPEN / HIGH. No runtime code was rewritten, no production service was started, and no dependency or deployment assumptions were invented.

## System boundaries

- This snapshot updates only the named repository and branch.
- It does not claim that every historical record, every repository in the account, or every external service has been synchronized.
- Original 105-item bibliography recovery remains a separate HOLD unless the exact source manifest is recovered.
- Strict holds remain unchanged: LUNA_TAN, POTETO, BRD-07, ERA LOST ARCHIVE.
- User-provided material remains distinct from independently verified evidence.
- No external wet-lab, cell/vesicle synthesis, docking, hardware flashing or clinical work was performed.

NEXT_SAFE_STEP=RUNTIME_ENTRYPOINT_INVENTORY
