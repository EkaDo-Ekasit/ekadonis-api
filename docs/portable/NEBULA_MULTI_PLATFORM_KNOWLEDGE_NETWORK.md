<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.569967+07:00; TIMEZONE=Asia/Bangkok -->
# NEBULA N-001 — Multi-Platform Knowledge Network
ROOT: 1co-TGPSC-Hold
PROJECT: NEBULA N-001
OWNER: EKASIT DEEJUNDA
ARCHITECT ROLE: MINTRA (assistant role; not an independent account identity)
MODE: SIMULATION / RESEARCH / HUMAN-APPROVED OPERATIONS
VERSION: NO_VERSION
POLICY: ADD MORE, NEVER ERASE
INTEGRATION: VERIFY BEFORE INTEGRATION

## Purpose
A portable, source-preserving integration specification for research across
GitHub, Outlook Email, Spotify, Binance, OpenAI Platform, and Supabase.
This document describes intended interfaces; it does not install software,
grant third-party permissions, create credentials, or enable background sync.

## Platform registry

| Platform | Intended role | Available connector surface | Current evidence / boundary |
|---|---|---|---|
| GitHub | Canonical source, code, audit trail, portable exports | Repository search, branch search, file read/write | Repository EkaDo-Ekasit/ekadonis-api found. Branch n001-bridge-live exists. Connector reports push/admin permissions. Writes must target that branch, never main by default. |
| Outlook Email | Authorized correspondence and document discovery | Mailbox message search and other mailbox actions when requested | Search only the user-authorized mailbox scope; do not bulk-export private mail. |
| Spotify | Audio/podcast discovery and user-authorized library context | Search, collection inspection, playlist workflows, playback tools | Use metadata and user-authorized content only; do not treat listening data as research evidence without provenance. |
| Binance | Public market data and market research | Read-only market, token, spot/futures/options data tools | Market data is time-sensitive; timestamp every observation. No trading or account action is authorized by this specification. |
| OpenAI Platform | AI model/API platform research and project integration | Platform connector; API-key setup flow available separately | Never place API keys, secrets, or encrypted key payloads in GitHub. Key creation requires the dedicated user-facing setup flow and explicit project selection. |
| Supabase | Structured research store, database, auth, storage, realtime | Project listing, project details, docs, database/project tools | Latest project listing returned an empty project array. No Supabase project is currently evidenced as linked. Do not create a billable project without the required user choices and cost confirmation. |

## Research pipeline
1. DISCOVER — identify candidate records and their source platform.
2. PERMISSION — verify connector authentication, account scope, and action scope.
3. CAPTURE — retrieve only the minimum information needed for the research question.
4. PRESERVE — retain original title, source URL/identifier, timestamp, and retrieval context.
5. NORMALIZE — map records into a common schema without changing source meaning.
6. VALIDATE — check freshness, duplicates, missing fields, conflicting claims, and provenance.
7. ANALYZE — separate observed facts, interpretation, hypotheses, and unknowns.
8. EXPORT — write a portable record to the authorized GitHub branch or approved database.
9. AUDIT — record operation, outcome, timestamp, source references, and errors.

## Canonical record fields
- record_id: stable local identifier; never impersonate a provider ID
- source_platform: github | outlook | spotify | binance | openai_platform | supabase
- source_id: exact provider identifier when available
- source_url: canonical URL when available
- source_title: original title/subject/name
- observed_at: ISO-8601 timestamp with timezone
- retrieved_at: ISO-8601 timestamp with timezone
- data_class: public | user_authorized_private | derived | unknown
- verification: verified | disputed | unknown | hold
- summary: concise neutral summary
- lineage: parent record IDs and transformation notes
- limitations: missingness, sampling, permissions, freshness, uncertainty

## Governance and safety
- USER-PROVIDED != VERIFIED.
- UNKNOWN SOURCE = HOLD.
- No source record is silently overwritten or deleted.
- No credentials, tokens, private keys, passwords, or recovery codes in repository files,
  issues, commits, logs, or exported capsules.
- Private email and personal account data remain minimized and purpose-limited.
- Binance connector use in this network is research/read-only; no order placement.
- OpenAI API key setup is separate from ordinary research and must use the secure setup UI.
- Supabase public schemas require Row Level Security and least-privilege policies.
- No clinical, financial, or scientific claim is promoted beyond its supporting evidence.
- No external write, synchronization, or autonomous execution is claimed without a
  successful tool result and an audit record.

## Operational states
DISCOVERED -> PERMISSION_VERIFIED -> CAPTURED -> PRESERVED -> VALIDATED
-> ANALYZED -> EXPORT_READY -> EXPORTED
Alternative states: HOLD | FAILED | NOT_CONNECTED | NOT_CONFIGURED

## Current inspection snapshot
- GitHub repository: EkaDo-Ekasit/ekadonis-api
- Default branch: main
- Working branch: n001-bridge-live (found)
- GitHub connector permissions: admin, maintain, pull, push (reported by connector)
- Existing workflow inspected: .github/workflows/n001_audit.yml
- Supabase projects: [] (latest list_projects response)
- Other platform connectors: tool surfaces are available in this ChatGPT session;
  per-operation authentication and permission must still be checked at use time.

## Non-goals
This specification does not claim that the platforms are directly interconnected,
that a continuously running agent exists, that data is automatically mirrored,
or that a portable file can transfer account permissions to another AI system.

END — NEBULA N-001 MULTI-PLATFORM KNOWLEDGE NETWORK
