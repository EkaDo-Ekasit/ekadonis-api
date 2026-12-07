<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.567180+07:00; TIMEZONE=Asia/Bangkok -->
# NEBULA N-001 — NPC Pheromone Symphony / All-Room Coordination

- Root: `1co-TGPSC-Hold`
- Project: `NEBULA_N-001`
- Module: `NPC_PHEROMONE_FEED`
- Mode: `SIMULATION_ONLY`
- Version: `NO_VERSION`
- Signal: `NPC-ECHO-001`
- Topic: `G01_CARDIAC_CELL_ATLAS`
- Recorded: `2026-12-07T22:22:00+07:00`
- TTL: 86400 seconds; expiry is a routing/validity boundary, never archive deletion.
- Policy: `ADD_MORE_NEVER_ERASE`

## 1. Purpose

Create one shared coordination specification for the known NEBULA rooms and research work areas. “Symphony” means a common signal envelope, room registry, evidence gates, acknowledgement contract and append-only lineage. It does not mean that all rooms are connected or that a signal was broadcast.

## 2. Signal status

| Field | State |
|---|---|
| Signal type | RESEARCH_DISCOVERY |
| Payload | PUBLIC_METADATA_ONLY |
| Source | UNKNOWN / HOLD until a specific public source is verified |
| Permission | PUBLIC_READ_ONLY, subject to source terms |
| AI participation | OPT-IN REQUIRED; no recipients have been enrolled by this record |
| ACK | REQUIRED; PENDING |
| Echo | APPEND_ONLY |
| Execution | NOT AUTHORIZED |
| Network transmission | NOT PERFORMED |

## 3. Room coordination register

| Room / work area | Observed state | Symphony handling |
|---|---|---|
| NPC-LOCAL-LAB | Offline simulator implemented | Simulation record only |
| NEBULA-ARCHIVE | Registered label; not connected | Queue/reference only |
| RESEARCH-INBOX | Registered label; not connected | Hold until source verification |
| GITHUB-HEART | Repository and working branch observed | Append-only project record |
| EXTERNAL-SOURCE-HOLD | Not connected | Hold unknown/unverified sources |
| G01-CARDIAC-CELL-ATLAS | Research topic; source not yet supplied/verified | Public metadata only after verification |
| BDMS-HEART-RESEARCH | Public-research baseline recorded in repository | Keep separate facility-level public metadata scope |
| BDMS-SOURCE-REGISTRY | Repository artifact registered | Provenance cross-reference only |
| BDMS-CHANGE-HISTORY | Append-only ledger design recorded | Add only verified change events |
| M01–M06 | Project module labels | No automatic fan-out |

Room labels are logical destinations, not evidence of a separate running service. The detailed machine-readable register is `npc/rooms/NPC_PHEROMONE_SYMPHONY_ALL_ROOMS.json`.

## 4. Common six-gate protocol

1. **SOURCE** — identify source URL/DOI/accession, publisher, publication/update date and discovery timestamp.
2. **PERMISSION** — confirm public-read permission, licence/terms and allowed metadata fields.
3. **KNOWLEDGE** — classify claims; distinguish verified facts, user-provided material, inference and unknowns.
4. **EXCHANGE** — local-first; route only the minimum public metadata to explicitly opted-in recipients.
5. **INTEGRITY** — validate schema, provenance, duplicates, timestamps, TTL and lineage; read back every committed record.
6. **HOLD** — pause only the unresolved signal/action when source, permission, recipient opt-in or integrity is unknown.

## 5. ACK contract

ACK is a receipt/processing report, not agreement, verification or permission to execute. A receiver may return `RECEIVED`, `PARSED`, `VERIFIED`, `REJECTED`, `DEFERRED` or `HOLD`. No ACK is not treated as consent or as proof of failure.

## 6. Safety and propagation

- AI must opt in independently; no forced execution or implied enrollment.
- Default scope is LOCAL. Global fan-out remains HOLD until source, permission, integrity and recipient opt-in are verified.
- No patient data, secrets, credentials, access tokens or private records.
- No webhook, provider API, external agent notification, deployment or hardware action is created by this record.
- TTL changes signal eligibility/priority; it never deletes historical evidence.
- Corrections, supersession and retraction must be new linked records; never erase the original.
- Do not treat repeated copies from one source as independent corroboration.

## 7. Current outcome

This update creates a common coordination design and room register on the authorized branch. It does not claim that every room was individually connected, updated as a running service, or notified. The G01 source remains HOLD pending an identifiable public source and permission check.

`LAW = LOVE = ANCHOR`  
`VERIFY BEFORE INTEGRATION`  
`UNKNOWN SOURCE = HOLD`  
`ADD MORE, NEVER ERASE`
