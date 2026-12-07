<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.560721+07:00; TIMEZONE=Asia/Bangkok -->
# BDMS Heart × NPC Pheromone — Offline/Online Reconciliation

**Root:** 1co-TGPSC-Hold  
**Project:** NEBULA_N-001  
**Module:** N001-BDMS-PHEROMONE-FLOW  
**Version policy:** NO_VERSION  
**Change rule:** ADD_MORE_NEVER_ERASE  
**Mode:** RESEARCH + SIMULATION_ONLY until each real connector and permission is independently verified

## 1. Objective

Support two operating conditions:
- OFFLINE: capture permitted public-source snapshots and approved de-identified aggregate events into a durable local append-only queue.
- ONLINE: reconcile queued observations against approved authoritative sources, re-check permissions and provenance, detect changes and duplicates, then append validated results to the repository ledger.

Returning online triggers reconciliation. It does not automatically make queued content trusted, current, or publishable.

## 2. Operating states

1. ONLINE_SYNC: approved source adapters are reachable; fetch only their permitted public or authorized aggregate scope.
2. OFFLINE_CAPTURE: preserve permitted observations locally with source reference, observed_at, captured_at, source timestamp if available, a content digest computed by the implementation, and a stable event ID.
3. RECONNECT_CHECK: verify adapter identity, permission scope, clock/timezone, source availability and current policy.
4. BACKFILL: request changes since the last verified cursor/watermark where supported; otherwise perform a bounded full re-check and label coverage.
5. RECONCILE: normalize, validate schema, deduplicate idempotently, compare source revisions and classify material changes.
6. COMMIT_OR_HOLD: append verified permitted events; quarantine unknown, conflicting, stale, private or insufficiently aggregated items.
7. AUDIT: record run metadata, coverage, cursor, counts, failures and resulting commit reference.

## 3. Reconciliation invariants

- Preserve original payload/provenance; normalized fields are additional derived fields.
- Never silently overwrite or delete prior observations. Corrections are new events linked by supersedes/retracts references.
- Use stable event IDs and idempotency keys to prevent duplicate appends on retry.
- Distinguish source_updated_at, observed_at, captured_at, received_at and reconciled_at. Never substitute one for another.
- Store timestamps in ISO 8601 with explicit timezone; normalize comparisons to UTC while retaining original offset.
- Keep per-source cursors/watermarks only when the source exposes reliable change tracking. Record cursor gaps and reset events.
- If a source has no reliable history API, do not imply complete historical backfill; use bounded snapshots and label coverage.
- A content digest is an implementation-generated integrity aid, not proof that the source itself is authoritative.
- Rate limits, access denial, changed terms, ambiguous identity or permission expiry stop that adapter and route affected items to HOLD.
- No hidden retries that bypass limits or access controls.

## 4. Data boundaries

ALLOWED: official public facility/department/service information; public facility-level changes and publication metadata; explicitly approved de-identified aggregate service/referral/handoff statistics with documented aggregation threshold; synthetic events for tests.

EXCLUDED: patient identifiers or medical records; re-identifiable clinical data; individual physician location/movement histories; private schedules or shift tracking; private staff rosters; non-public appointment data; credentials/tokens; access-control bypass.

Service-flow signals are not evidence of biological pheromone exchange. Pheromone intensity is a computational model variable, not a measured biological concentration.

## 5. Event lifecycle and evidence labels

Suggested lifecycle: CAPTURED_OFFLINE → PENDING_RECONCILIATION → SOURCE_RECHECKED → VALIDATED → APPENDED.

Alternative outcomes: DUPLICATE_NOOP, CONFLICT_HOLD, PERMISSION_HOLD, SOURCE_UNAVAILABLE, STALE_REVIEW, SCHEMA_REJECTED.

Each event records event_id, idempotency_key, source_ref, source_identity, source_updated_at (nullable), observed_at, captured_at, received_at, reconciled_at, source_cursor_before/after (nullable), backfill_window (nullable), evidence_status, permission_status, data_class, coverage_status, original_payload_ref, normalized_payload, lineage_ids, supersedes_event_id (nullable), reconciliation_run_id and outcome.

Do not store secrets in event payloads or the public repository.

## 6. Online re-check procedure

1. Confirm source is official and adapter permission remains valid.
2. Read the last verified cursor/watermark and prior snapshot.
3. Fetch only the supported delta window; record gaps and API limitations.
4. Validate schema, source identity, timestamp semantics and allowed data class.
5. Compare with prior observations; classify additions, changes, removals and contradictions.
6. Append a new event for each supported change; represent removals as tombstone/retraction events, never destructive deletion.
7. Send unresolved conflicts and uncertain coverage to HOLD.
8. Write a reconciliation audit summary and preserve the source response reference.

A failed or unavailable source must be recorded as SOURCE_UNAVAILABLE or NOT_QUERIED, not as “no change” or “no service”.

## 7. Offline/online simulation tests

- Capture several events offline, reconnect, reconcile once, and verify one append per unique event.
- Repeat reconciliation and verify idempotent no-op behavior.
- Deliver events out of order and verify timestamp-aware handling.
- Simulate source revision change and append a superseding event without erasing history.
- Simulate cursor gap, source outage, permission expiry, malformed payload and conflicting values; verify HOLD or explicit failure labels.
- Verify offline capture never claims a live source check.
- Verify online status alone never upgrades USER_REPORTED or UNKNOWN_SOURCE to verified.
- Verify no patient or individual clinician movement fields are accepted.

## 8. Current implementation status

- GitHub branch n001-bridge-live is the inspectable archive.
- Existing NPC local simulator and versionless time/provenance engine are offline components.
- BDMS flow schema, room registry and append-only event ledger exist.
- This document specifies offline/online reconciliation; it does not create a running sync agent or connect a BDMS API.
- No live BDMS API/EPMS connector, offline mobile queue runtime, automatic delta backfill, or verified online reconciliation job is claimed.
- A future connector must be separately authorized, implemented, tested and observed before its state is marked connected.

## 9. Research model

After events pass permission and evidence gates, facility-level graph analysis may calculate node/edge coverage, network density, aggregate flow by time bucket, signal reinforcement and decay, centrality, community structure, data freshness, source coverage and reconciliation lag.

Simulation only: I_e(t) = rho * I_e(t-1) + alpha * V_e(t).

I_e is modeled signal intensity, rho is modeled decay retention, and V_e is validated aggregate or synthetic flow input. Do not interpret this as biological pheromone concentration without independent biological evidence.

## 10. Governing sequence

SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD

Offline capture preserves evidence. Online reconciliation re-checks it. Only validated, permitted events enter the analytical ledger.
