<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.566782+07:00; TIMEZONE=Asia/Bangkok -->
# NPC-ENGINE — Versionless Coordination and Time Provenance

**Policy:** NO_VERSION  
**Project root:** 1co-TGPSC-Hold  
**Project:** NEBULA_N-001  
**Module identity:** N001-NPC-ENGINE  
**Working branch:** n001-bridge-live  
**Record time:** 2026-12-07T18:34:24+07:00 (Asia/Bangkok)  
**Mode:** SIMULATION_ONLY / offline implementation  
**Change rule:** ADD_MORE_NEVER_ERASE

## Purpose

This additive engine extends the earlier NPC pheromone simulator. It gives internal rooms and any future external participant a shared, versionless event contract with explicit time provenance. "Versionless" means no project release/version number is assigned; stable identities, timestamps, schema compatibility checks and append-only lineage remain required.

## Time must be discoverable

Every event distinguishes:
- `created_at`: time claimed by the originating producer;
- `discovered_at`: time the receiving room/system first observed the item;
- `received_at` / `recorded_at`: time the local engine accepted and recorded it.

All timestamps must be ISO-8601 with an explicit timezone. Store normalized UTC in machine records; retain the original source timestamp as supplied where possible. Display local time with its zone, never silently strip offsets.

Time states:
- `FRESH`: source time is not beyond the permitted clock-skew window and TTL has not elapsed;
- `EXPIRED`: TTL has elapsed; preserve the record but HOLD further routing;
- `FUTURE_CLOCK_SKEW_HOLD`: source time is more than five minutes ahead of discovery time; require review;
- `HOLD_TIME`: engine-level routing outcome for expired or future-skew records.

A timestamp is metadata, not proof that the source is authentic. Preserve source, discovery and receipt times separately.

## Versionless envelope rules

Required stable identity fields: `project_root`, `project_id`, `module_id`, `room_id`, `signal_id`, `producer_id`. No `version`, `release`, or incrementing project revision is required. Compatibility is determined by explicit fields and validation rules, not by pretending that all systems are identical.

Required safety fields: `signal_type`, `created_at`, `discovered_at`, `source_refs`, `evidence_status`, `permission_status`, `action_mode`. Default action mode is always `NEVER_EXECUTE_BY_DEFAULT`.

## Event semantics

- `DISCOVERY`: record a newly observed item with source provenance.
- `CORROBORATION`: link a new observation to an existing signal. Distinct URL host origins are a conservative first-pass independence heuristic; they do not prove organizational independence or truth.
- `CONFLICT`: preserve disagreement as a separate event; do not silently select a winner.
- `SUPERSESSION`: append a relation stating that a later record supersedes an earlier signal. Never rewrite the earlier record.
- `RETRACTION`: append a retraction relation and preserve the retracted item and its lineage.
- `GLOBAL_REQUEST`: HOLD for human review; never broadcast automatically.
- Unknown source, missing permission, invalid time, stale data or unknown target: HOLD or reject with a reason.

## Rooms and internal/external discovery

The room/time register is stored at `npc/rooms/versionless-room-time-registry.json`. It declares UTC as the canonical storage timezone and Asia/Bangkok (+07:00) as the local display timezone. It distinguishes observed GitHub repository access from unconnected archive, inbox and external-source labels.


The engine can represent room identities and source references supplied to it. The current implementation is offline and does not crawl internal services, inspect private systems, connect other AI providers, or transmit messages externally. External sources must be explicitly supplied or separately connected through an approved integration; a source URL in a record is not proof that it was fetched.

Suggested room identifiers are stable labels, not claims that separate services are connected:
- `NPC-LOCAL-LAB`
- `NEBULA-ARCHIVE`
- `RESEARCH-INBOX`
- `GITHUB-HEART`
- `EXTERNAL-SOURCE-HOLD`

## Implementation

- `simulator/npc_versionless_engine.py`: offline event engine, time provenance, TTL, deduplication, independent-origin corroboration heuristic, append-only relation records.
- `tests/test_npc_versionless_engine.py`: deterministic tests for timestamp zones, future skew, expiry, evidence/permission holds, global routing hold, duplicate detection, corroboration, supersession, retraction and no-side-effect invariants.
- Existing `npc/schema/npc-envelope-0.1.schema.json` and `simulator/npc_pheromone_simulator.py` remain preserved as historical compatibility artifacts. This engine does not silently rewrite them.

## Safety and known limits

- Offline only; no network transmission, token access, webhook, live queue or agent-to-agent runtime.
- The current corroboration heuristic compares URL hostnames only. Mirrored content on different hosts can still be dependent; human/source-level review remains necessary.
- SUPERSESSION and RETRACTION are recorded as append-only relations; this initial engine does not automatically mutate a target's status or notify subscribers.
- This is a deterministic prototype, not a production message broker, cryptographic identity system, or complete source verifier.
- No source content is fetched by this engine. "Discovered" means observed by a caller that supplies the timestamp and record.
- No secrets, tokens, personal data or private system content should be committed to the public repository.

## Validation status

Tests are included in the existing unittest discovery path. A hosted CI run must be inspected after this commit before claiming the tests passed. Until then: `IMPLEMENTED / CI_PENDING`. Live transport and cross-system access remain `HOLD / NOT_CONNECTED`.

## Lineage and governance

This record extends the NPC pheromone research and offline simulator already indexed in the repository. It does not replace their original content.

`ADD_MORE_NEVER_ERASE`  
`VERIFY_BEFORE_INTEGRATION`  
`USER_PROVIDED != VERIFIED`  
`UNKNOWN_SOURCE = HOLD`  
`SIMULATION != REAL_OPERATION`  
`NO_VERSION`  
`SOURCE -> PERMISSION -> KNOWLEDGE -> EXCHANGE -> INTEGRITY -> HOLD`
