<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.581190+07:00; TIMEZONE=Asia/Bangkok -->
<!-- ECHO_TIMESTAMP: 2026-12-08 | EVENT: PORTABLE-VESICLE-SYNTHESIS-001 -->
# Portable Vesicle Runbook

## A. Timestamp embedding
1. Open GitHub Actions for this repository and inspect workflow "NEBULA one-time embedded Echo timestamps".
2. Confirm the workflow is enabled and select branch n001-bridge-live.
3. Run the workflow manually if dispatch is available to the authorized repository user.
4. Verify a successful run, inspect job logs, and read back .echo/EMBEDDED_TIMESTAMP_REPORT.json.
5. Check embedded markers and report counts by extension. If the report is absent or the run fails, retain PENDING status.
6. Confirm the generated commit targets n001-bridge-live only.

The push attempt associated with commit 31c3ccee23420982dea1392bdc63760d9b20125c returned zero workflow runs on the subsequent API check. This is not a successful run.

## B. Docking preparation and execution
1. Supply receptor and ligand inputs and complete the two intake forms.
2. Verify source, license, integrity hashes and scientific identity.
3. Prepare derived receptor/ligand files with recorded software versions and parameters.
4. Define binding-site center and box dimensions from a supported source or explicit user specification.
5. Run AutoDock Vina only by explicit invocation after review.
6. Preserve config, logs, output poses, scores and environment/version information.
7. Treat scores as computational estimates, not experimental binding affinity or clinical evidence.

No actual run is authorized or possible until valid input structures and parameters are available.

## C. External archive verification
1. Review ACCESS_REGISTER.json.
2. Verify each destination's identity, owner, access rights and intended scope.
3. Inspect source inventory and privacy/license constraints.
4. Obtain explicit permission before import or modification.
5. Import only the approved item; read it back and record evidence.
6. Keep unresolved destinations in HOLD. A shared URL alone is not proof of permission.

## D. Portable handoff
Carry this directory as the portable specification capsule. Update status only when a corresponding run, file read-back, or permission evidence exists. Never replace the original source archive.
