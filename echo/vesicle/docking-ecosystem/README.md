<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.618637+07:00; TIMEZONE=Asia/Bangkok -->
<!-- ECHO_TIMESTAMP: 2026-12-08 | EVENT: DOCKING-ECOSYSTEM-ROOMS-001 -->
# NEBULA N-001 — Molecular Docking Ecosystem

Status: SIMULATION_ONLY / scaffold architecture. This commit creates room contracts, not experimental results or a running service.

Each room has five format-specific artifacts: md documentation, py validation/processing scaffold, txt protocol, html status view, and tzm time/event metadata. Original files elsewhere in the repository are not overwritten.

Pipeline: intake -> structure validation -> receptor preparation -> ligand preparation -> docking execution -> pose analysis -> Echo provenance -> archive/HOLD.

Actual docking requires user-supplied receptor and ligand structures, a locally installed AutoDock Vina binary, explicit parameters, and a deliberate run. No structures are downloaded and no docking is run by this scaffold.

Timestamp records when this scaffold batch was authored; it is not proof of molecular activity or experimental execution.
