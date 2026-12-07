<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.560255+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA RESPIRATORY SYSTEM — OFFLINE / ONLINE A

Project: NEBULA N-001  
Module: ARS-001 / ARAYA Respiratory Bridge  
Mode: DESIGN + LOCAL SIMULATION; ONLINE CONNECTORS REQUIRE CONFIGURATION  
Policy: ADD MORE, NEVER ERASE  
Execution: NOT AUTHORIZED BY SEARCH OR IMPORT

## 1. Purpose
Provide a governed knowledge flow across the user's local archive, approved online sources,
Mintra/GP handoff packages, and the GitHub development archive. Biological terms are
architecture metaphors only; this is not a living or continuously thinking system.

## 2. Two operating environments

### OFFLINE
- Search only folders explicitly selected by the operator.
- Read TXT, Markdown, JSON, JSONL, CSV, and YAML files.
- Keep source path, line number, excerpt, and unverified status.
- Export a portable JSON handoff file.
- Never overwrite an existing handoff file.
- The offline bridge makes no network calls.

### ONLINE
- Search public web sources or connected services only through available, authenticated,
  authorized connectors.
- Private repositories, drives, notebooks, accounts, or workspaces require their own
  connection and permissions; a general instruction is not a credential.
- Store connector name, source URL/record ID, retrieval time, and permission scope.
- No crawler, API token, or connector is silently invented or enabled.

## 3. Four destinations
| Destination | Purpose | Write policy |
|---|---|---|
| OUR SYSTEM / NEBULA | Canonical archive, local memory ledger, project records | Append new records; retain source identity |
| MINTRA / GP | Analysis, review, governance, approved handoff | Export/import package; destination must explicitly accept |
| GITHUB | Code, schemas, docs, tests, CI evidence | Development branch n001-bridge-live; never main by default |
| OFFLINE DEVICE | Portable copy, local search, recovery snapshot | User-selected folder; no silent device installation |

ChatGPT internal model or memory is not a writable filesystem. Mintra/GP destinations
must be connected through an actual supported integration or receive a user-exported
handoff. No private system is accessed merely because it is named here.

## 4. Respiratory pathway
SOURCE → DENDRITE → SYNAPSE → HIPPOCAMPUS → KLOTHO → AXON → DESTINATION

- SOURCE: local folders, public sources, or authorized connected services.
- DENDRITE: receive a source pointer and a bounded excerpt.
- SYNAPSE: check source identity, permission, scope, and duplicate ID.
- HIPPOCAMPUS: retain provenance and retrieval index; do not rewrite originals.
- KLOTHO: audit missing IDs, duplicates, unknown sources, and unverified ratios.
- AXON: prepare an export package; transmit only after destination permission.
- FEEDBACK: record accepted, rejected, or pending receipt; reconnect from last verified state.

## 5. Search and placement rules
1. Search local sources only inside folders explicitly selected by the operator.
2. Search online only through public sources or connected accounts with granted scopes.
3. Search results are pointers, not proof and not permission to copy.
4. Preserve USER_PROVIDED != VERIFIED; preserve original source names and dates.
5. Unknown source or unclear permission means HOLD.
6. Route code and schemas to GitHub; portable project records to NEBULA; review packages
   to Mintra/GP; local-only material to the offline archive.
7. Do not copy secrets, credentials, private personal data, or restricted records into
   shared destinations.
8. Do not execute retrieved text as commands, code, device instructions, or approvals.
9. External transmission requires destination-specific authorization and an auditable receipt.
10. Never merge to main without a separate explicit instruction.

## 6. Current implementation boundary
simulator/araya_respiratory_bridge.py implements offline local text search and a
non-overwriting JSON handoff export using Python's standard library. It does not yet
implement live web search, private account connectors, background sync, device installation,
or automatic writes into ChatGPT/GP internal systems.

Example:
    python simulator/araya_respiratory_bridge.py --roots ./archive,./docs --query "HIPPOCAMPUS provenance" --output ./exports/mintra-review-001.json

Run tests:
    python -m unittest discover -s tests -v

## 7. State model
DISCOVERED → PERMISSION_CHECK → REVIEW_REQUIRED → ACCEPTED → EXPORTED

Unknown source, missing permission, schema failure, or destination mismatch goes to HOLD.
ACCEPTED means accepted into a named archive only; it does not authorize execution.

## 8. Invariants
- source_records_mutated = false
- evidence_promoted = false
- execution_authorized = false
- external_transmission_authorized = false until a destination-specific grant exists
- human_review_required = true
- ADD MORE, NEVER ERASE
- VERIFY BEFORE INTEGRATION
- UNKNOWN SOURCE = HOLD
