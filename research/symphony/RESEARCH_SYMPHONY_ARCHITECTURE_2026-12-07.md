<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.671167+07:00; TIMEZONE=Asia/Bangkok -->
# TGPSC :: RESEARCH SYMPHONY ARCHITECTURE
DATE: 2026-12-07
ROOT: 1co-TGPSC-Hold
PROJECT: NEBULA N-001
VERSION: NO_VERSION
MODE: DESIGN / RESEARCH / SIMULATION ONLY
BRANCH: n001-bridge-live

## System boundary
Research Symphony is an inspectable coordination architecture over research
records and authorized connectors. GitHub is the versioned archive and change
ledger. It is not a message bus by itself and does not continuously poll other
platforms. A workflow event proves only that workflow event occurred.

## Logical layers
1. OPERATOR / CONSENT — explicit task, destination, purpose and permission.
2. MINTRA ORCHESTRATION — route work to the relevant research lane and preserve
   source lineage; no independent authority beyond the user's granted scope.
3. SOURCE ADAPTERS — MCP for tools/resources, A2A for independent agent tasks,
   REST/OpenAPI for deterministic services, and dataset-specific readers.
4. INTAKE GATE — source, permission, scope, license, ethics and privacy checks.
5. NORMALIZATION — domain schemas with explicit units, species, stages,
   timestamps, modality and missingness.
6. VALIDATION — schema, quality, provenance, reproducibility and conflict checks.
7. EVIDENCE FUSION — compare sources without erasing disagreement.
8. APPEND-ONLY LEDGER — original, derived record, parent references and audit.
9. HUMAN REVIEW / EXPORT — approve any external write, send, deployment or use.

## Event envelope (conceptual contract)
{
  "event_id": "stable unique identifier",
  "workstream_id": "RS-xx",
  "source_id": "source identifier",
  "source_type": "PUBLIC_DATASET|PAPER|USER_INPUT|SIMULATION|CONNECTOR",
  "observed_at": null,
  "captured_at": "ISO-8601 timestamp",
  "permission_state": "PUBLIC_LICENSE|USER_APPROVED|NOT_REQUIRED|PENDING|HOLD",
  "evidence_status": "VERIFIED|DISPUTED|USER_PROVIDED|SIMULATION|UNKNOWN|HOLD",
  "parent_record_ids": [],
  "schema_id": "domain schema identifier",
  "method": "reproducible method reference",
  "payload_ref": "repository path or approved storage reference",
  "integrity": "digest only when actually computed",
  "next_action": "explicit pending action"
}

## Research lane contract
Each lane owns its own source registry, raw-data policy, analysis method,
domain-specific validation and HOLD list. Cross-lane fusion is allowed only
through cited, normalized derived records. Never fuse unlike modalities or
species into one unlabeled value.

## Connector status contract
CONNECTED, TOOL_AVAILABLE, CONNECTION_PENDING, NOT_CONNECTED,
NOT_CONFIGURED, HOLD, FAILED. Status must be based on a current observable
connector result, not a remembered suggestion or tool catalogue alone.

## Safety
No patient-level BDMS/N Health LIS data, no private account exports, no secrets
in GitHub, no arbitrary code execution from event payloads, no background agent,
no autonomous writes and no unapproved external action. Default is read-only
research or local synthetic simulation.
