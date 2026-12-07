<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.581059+07:00; TIMEZONE=Asia/Bangkok -->
<!-- ECHO_TIMESTAMP: 2026-12-08 | EVENT: PORTABLE-VESICLE-SYNTHESIS-001 -->
# NEBULA N-001 — Portable Echo Vesicle

Status: ASSEMBLED_AS_PORTABLE_SPEC / SIMULATION_ONLY
Branch: n001-bridge-live
Policy: ADD MORE, NEVER ERASE

This capsule gathers the three requested workstreams into one portable, auditable package:
1. Embedded Echo timestamps across tracked source files.
2. Receptor/ligand intake and AutoDock Vina preparation.
3. External archive source and permission verification.

## Current execution truth
- Timestamp workflow scaffold exists in .github/workflows/n001_embed_echo_timestamps.yml and tools/echo_embed_timestamps.py.
- A feature-branch push was made to request the workflow trigger, but GitHub Actions returned zero runs for that commit when checked. No embedded-timestamp report was found. Timestamp embedding is therefore PENDING / NOT VERIFIED.
- Receptor and ligand source structures have not been supplied in this capsule. No PDB/PDBQT structures were fabricated and no docking was run.
- External archive destinations are registered as unverified until access, owner, source inventory, and import permission are checked.

## Portable contents
- CAPSULE_MANIFEST.json: capsule identity and state.
- receptor/RECEPTOR_INTAKE.txt: required receptor inputs and checks.
- ligand/LIGAND_INTAKE.txt: required ligand inputs and checks.
- external-archives/ACCESS_REGISTER.json: destination/source/permission register.
- RUNBOOK.md: safe execution sequence and evidence requirements.

## Required next gates
SOURCE -> PERMISSION -> KNOWLEDGE -> EXCHANGE -> INTEGRITY -> HOLD

Never treat a timestamp as proof of scientific validity or process execution. Never promote USER_PROVIDED to VERIFIED without evidence. Keep original structures immutable and write prepared files/results separately.
