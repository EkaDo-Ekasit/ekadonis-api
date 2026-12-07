# NEBULA N-001 — GitHub Heart

**Canonical project repository:** `EkaDo-Ekasit/ekadonis-api`  
**Working branch:** `n001-bridge-live`  
**Default branch:** `main` — do not modify or merge without explicit owner approval.  
**Root:** `1co-TGPSC-Hold`  
**Version policy:** `NO_VERSION`  
**Change rule:** `ADD_MORE_NEVER_ERASE`

This repository is the canonical, inspectable project record for NEBULA N-001: research provenance, room/module/node registers, permission governance, specifications, source artifacts, tests, CI evidence and append-only history.

It is the project's architectural "heart"; it is not by itself an always-on runtime, an autonomous agent, a universal credential, or a bridge to every external service or physical device.

## Start here

1. [NPC-ENGINE — versionless coordination and time provenance](docs/NPC_ENGINE_VERSIONLESS_TIME_PROVENANCE.md) — NO_VERSION policy, source/discovery/receipt timestamps, TTL, corroboration, supersession and retraction.
2. [Versionless room/time registry](npc/rooms/versionless-room-time-registry.json) — stable room labels, time-zone policy and explicit connection state.
3. [NPC Pheromone Communication Network — research and design specification](docs/N001_NEBULA_PHEROMONE_COMMUNICATION_NETWORK_2026-12-07.md) — ant-inspired stigmergy, local/global routing, security, feedback and lineage.
4. [NPC signal envelope schema](npc/schema/npc-envelope-0.1.schema.json) — retained compatibility artifact.
5. [NPC offline simulator](simulator/npc_pheromone_simulator.py) — deterministic, credential-free local processing.
6. [NPC versionless engine](simulator/npc_versionless_engine.py) — offline timestamp-aware event processing.
7. [NPC engine unit tests](tests/test_npc_versionless_engine.py) — time provenance, expiry, corroboration, relation lineage and HOLD checks.
8. [BDMS Physician Schedule Research](docs/BDMS_PHYSICIAN_SCHEDULE_RESEARCH.md) — public professional profiles and appointment schedules, Cardiology-first scope, privacy boundaries and time-aware change tracking.
9. [BDMS source registry](research/bdms/source_registry.json) — official source entry points and explicit connection/evidence states.
10. [BDMS observation ledger](research/bdms/observations.csv) — append-only dated public schedule snapshots; currently header-only.
11. [BDMS change log](research/bdms/change_log.csv) — append-only differences between dated observations.
12. [BDMS research data rules](research/bdms/README.md) — capture and privacy rules.
13. [GitHub Heart & Delegated Authority Charter](docs/NEBULA_GITHUB_HEART_AUTHORITY_GOVERNANCE_2026-12-07.md) — owner authority, delegated scope, action permissions and safety invariants.
14. [G01 sLPM FOUND / NOT FOUND Research Update](docs/G01_sLPM_FOUND_NOT_FOUND_RESEARCH_UPDATE_2026-12-07.md) — internal/external search results and pending evidence.
15. [G01 sLPM PEtracer / HESTA record](docs/G01_sLPM_PEtracer_HESTA_2026-12-07.md) — lineage/spatial research record.
16. [G01 sLPM S2-S4 / HESTA crosswalk audit](docs/G01_sLPM_PEtracer_S2-S4_HESTA_CROSSWALK_AUDIT_2026-12-07.md) — crosswalk audit.
17. [G01 sLPM GATA6 addendum](docs/G01_sLPM_GATA6_CROSSWALK_ADDENDUM_2026-12-07.md) — GATA6 evidence boundaries.

## Operating model

`SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD`

- Read and research only within available public/connected scopes.
- Routine additive documentation and reversible in-scope work may be committed to `n001-bridge-live` under the owner's standing delegation.
- External side effects, third-party writes, publishing, deployments, financial actions, device control and destructive operations require their own scoped authorization.
- Preserve original sources and lineage. Do not silently overwrite or delete.
- Never put secrets, access tokens, credentials, or sensitive personal data in this public repository.
- Label findings `SOURCE_VERIFIED`, `GITHUB_OBSERVED`, `USER_REPORTED`, `SIMULATION_ONLY`, `PENDING`, `NOT_FOUND_IN_SCOPE`, `NOT_QUERIED`, or `HOLD` as appropriate.

## Current integration boundaries

- GitHub branch access and CI are connected through the authorized GitHub integration.
- CI tests/builds run in hosted runners; a successful firmware build does not mean a physical device is connected or controlled.
- Gemini runtime, NotebookLM synchronization, Mintra archive synchronization and physical hardware operation must each be independently verified; do not infer them from source files or this repository.
- BDMS module currently has source entry points and empty observation/change ledgers. No live schedule feed, authenticated EPMS connection or scheduled polling is configured.
- Legacy root `index.js` has a Python/Node runtime mismatch with `package.json` and is under HOLD pending isolated review. Do not run `npm start` until reviewed.

See the governance charter for the complete action matrix and current observed state.
