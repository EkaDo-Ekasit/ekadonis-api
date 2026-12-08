# NEBULA HIPPOCAMPUS — Cross-Provider Connector Contract

Status: DESIGN + CONNECTOR CAPABILITY AUDIT / NOT A LIVE SYNC
Date: 2026-12-09
Base architecture: docs/HIPPOCAMPUS_MEMORY_ARCHITECTURE_V1.md
Policy: ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION

## Purpose
Define a safe, auditable boundary for connecting approved external sources to the
Hippocampus memory lifecycle. ChatGPT-connected tools are interactive access paths;
they are not automatically durable service credentials, background workers, or
GitHub Actions integrations.

## Pipeline
DISCOVER -> AUTHORIZE -> FETCH_MINIMUM -> NORMALIZE -> CLASSIFY -> DEDUPLICATE
-> VERIFY -> REVIEW -> COMMIT_REFERENCE -> RETRIEVE

No provider payload is copied to a public repository by default. Store source
references and non-sensitive metadata where possible. Keep private source payloads
inside their source system or an explicitly approved private store.

## Standard ingest envelope
Every candidate must carry:
- source_system and source_record_id (opaque, stable within the source)
- source_uri, if available and permitted
- observed_at and event_time (timezone-aware; UNKNOWN is allowed)
- retrieved_by and retrieval_method
- source_status: USER_PROVIDED, CONNECTOR_OBSERVED, SOURCE_VERIFIED, UNKNOWN, HOLD
- memory_type and project_scope
- privacy_class: PUBLIC, INTERNAL, PRIVATE, SENSITIVE
- permission_scope and retention_rule
- content_digest only when actually computed from the exact bytes
- original_reference or approved payload location
- transformation_log and related_memory_ids

A connector result means only that a provider returned data. It does not establish
the truth of a claim. Search snippets and semantic matches are candidate locators,
not verified memory.

## Connector modes
1. DISCOVERY_ONLY: search/list metadata; no payload persistence.
2. PRIVATE_REFERENCE: store only a private reference and minimum metadata.
3. APPROVED_INGEST: copy a narrowly scoped, user-authorized payload into a private
   store with retention and deletion handling.
4. PUBLIC_RESEARCH: ingest public, licensed, source-attributed material only.
5. DISABLED / HOLD: no retrieval or persistence.

Default every new provider to DISCOVERY_ONLY. No connector may escalate its own
scope. Private email, calendar, direct messages, financial activity, travel records,
precise location, health records, and personal event memories require explicit
source-specific scope and must never be copied into public GitHub files.

## Evidence and conflict handling
- USER-PROVIDED != VERIFIED.
- CONNECTOR_OBSERVED != SOURCE_VERIFIED.
- UNKNOWN SOURCE = HOLD.
- Similarity is not identity; deduplication requires source IDs or human review.
- Conflicting claims remain side-by-side with provenance.
- Corrections append a new record and link the superseded record; no silent rewrite.
- Never infer missing dates, participants, locations, transactions, decisions or
  biological/clinical conclusions.
- A reviewer must approve consolidation into semantic memory.

## Provider capability snapshot
See ../research/hippocampus/HIPPOCAMPUS_CONNECTOR_CAPABILITY_REGISTER_2026-12-09.json.
This is a session-level snapshot of exposed connector tools and observed results,
not a persistent OAuth integration or a complete account inventory.

## GitHub implementation boundary
GitHub Actions in this repository can run with the workflow permissions explicitly
granted to that workflow. ChatGPT connector authorization is not passed through
automatically. Do not place ChatGPT, Gmail, Outlook, Slack, Vercel, Supabase,
Binance, travel, or music credentials in repository files or workflow logs.
A future service integration must use separately provisioned least-privilege
credentials, secret storage, audit logs, and revocation procedures.

## Operational rollout gates
- G0: provider capability and access scope documented.
- G1: read-only discovery validated with test fixtures.
- G2: privacy and retention review approved.
- G3: private staging store and access controls tested.
- G4: human-reviewed ingest and provenance verified.
- G5: optional scheduled sync separately authorized and monitored.

Current state: G0 partial. No G1-G5 live integration is claimed.
