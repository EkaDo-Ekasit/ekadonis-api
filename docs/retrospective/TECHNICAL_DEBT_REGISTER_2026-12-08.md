# Technical debt and remediation register — retrospective upgrade

DATE: 2026-12-08 | BRANCH: n001-bridge-live
No original source files modified by this register.

| ID | Observation | Risk | Safe remediation | Status |
|---|---|---|---|---|
| TD-001 | package.json start script is node index.js; fetched index.js begins with Python imports/type annotations | Node startup likely fails | Preserve index.js; decide intended runtime; create a separately named correct entrypoint only after owner approval | OPEN / HIGH |
| TD-002 | build_and_run_n001.py and n001_canon_gen17.txt absent at expected root paths on this branch | Historical paths may be stale/renamed | Locate exact historical paths/commits; do not recreate as if original | OPEN |
| TD-003 | Existing n001_audit.yml includes simulator runs and PlatformIO build | Workflow definition is not proof of successful run | Query actual workflow runs, jobs and artifacts; separate static audit from hardware build | OPEN |
| TD-004 | Original 105-item bibliography not recovered | Evidence coverage incomplete | Recover exact manifest and map original numbers to working IDs | HOLD |
| TD-005 | Wang et al. (2016) sample-stage mapping unresolved in accessible source set | False peak/ATAC/RNA joins | Require exact paper/accessions, assembly and coordinates | HOLD |
| TD-006 | Vesicle process parameters lack verified process dossier | Unsafe biomedical inference | Require protocol, characterization, sterility/endotoxin/potency and ethics/regulatory review | HOLD |
| TD-007 | Historical CYCLE payloads are referenced but not all originals retrievable | False reconstruction risk | Keep reference IDs and mark missing payloads; append originals when supplied | HOLD |
| TD-008 | 100 repositories visible to connector; no project map for all repositories | Wrong-branch or cross-project writes | Build repo-to-project/branch authorization manifest; no mass writes to unknown repos | HOLD |
| TD-009 | Date-only and timestamped records coexist | Incorrect chronology | Keep published_at, event_time, retrieved_at and committed_at separate | OPEN |
| TD-010 | main is default branch; N001 work is on n001-bridge-live | Accidental default-branch change | All N001 writes specify n001-bridge-live; no merge to main | CONTROLLED |

## Immediate safe actions
Add a static audit tool for required records, Hold invariants, NO_VERSION and the known runtime mismatch. Add a dedicated workflow for that audit only. Do not alter runtime entrypoint or existing workflow until the migration target is approved.
