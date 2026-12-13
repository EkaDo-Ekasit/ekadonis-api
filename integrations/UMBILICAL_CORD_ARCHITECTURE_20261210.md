# N001 UMBILICAL CORD — Cross-Room Integration Architecture

**Record:** N001-UMBILICAL-CORD-20261210  
**Cell:** NS-TC-000001  
**Engine:** OMNI-LOOP  
**Mode:** SIMULATION_ONLY / READ-FIRST / FAIL-CLOSED  
**Rule:** ADD_MORE_NEVER_ERASE  
**Parent:** Universal Plugin ↔ Room Bus (PR #102)  
**Master governance:** NS-TC-000001-Unified-Digital-Time-Cell issue #1  
**Scope:** architecture addendum; not a claim of live provider sync

## 1. Meaning

The Umbilical Cord is the governed connective tissue between every registered GitHub repository, project room, discussion surface, and authorized provider adapter.

It does not copy every record everywhere. It carries **events, source references, permission context, evidence status, and approved derived knowledge** to rooms that have subscribed to the relevant topic.

The existing Room Bus remains the canonical provider/room registry. This document adds the transport, event envelope, routing, replay, and lifecycle contract. It must not create a second provider registry.

## 2. System topology

`External sources / provider adapters
        ↓
Discovery + authorized read
        ↓
Normalize + classify + provenance
        ↓
Umbilical Event Envelope
        ↓
Policy / consent / room-scope gate
        ↓
Append-only event ledger
        ↓
Topic router + subscribed room queues
        ↓
Room-local analysis and synthesis
        ↓
Evidence-backed artifact / proposed PR
        ↓
Human review → approved merge or external action`

GitHub is the canonical source-control and review plane. Supabase may become the durable event/query plane only after a project is explicitly connected, schema/RLS are reviewed, and a live health check passes. Vercel is a preview/deployment plane only after its project and environment are verified. Neither service is assumed active merely because its name appears here.

## 3. Event envelope

Each event is a minimal, versioned record. It carries references rather than bulk copies of private source content.

```json
{
  "event_id": "uuid",
  "event_type": "research.discovered",
  "schema_version": "1",
  "occurred_at": "RFC3339 timestamp",
  "observed_at": "RFC3339 timestamp",
  "source": {
    "provider": "github|gmail|outlook|slack|web|...",
    "source_ref": "canonical URL or provider record reference",
    "external_record_id": "provider-native ID or null",
    "content_digest": "sha256 only when actually computed"
  },
  "scope": {
    "repository": "owner/name",
    "room_id": "registered room identifier",
    "topic": "research|project|analytics|travel|finance|design|...",
    "classification": "public|internal|confidential|restricted"
  },
  "provenance": {
    "retrieved_at": "RFC3339 timestamp",
    "source_version": "optional",
    "evidence_status": "VERIFIED|DISPUTED|UNKNOWN|HOLD",
    "transform_id": "named transform and version"
  },
  "routing": {
    "target_room_ids": [],
    "policy_id": "room-bus policy reference",
    "approval_ref": null
  },
  "lineage": {
    "correlation_id": "uuid",
    "causation_id": "uuid or null",
    "supersedes_event_id": null
  }
}
```

Never invent a UUID, digest, timestamp, source ID, provider status, or approval reference. If a value is not observed, use null/UNKNOWN and retain HOLD where it affects authorization or correctness.

## 4. Routing rules

1. A source event enters only through an authorized connector/API or an explicitly identified public source.
2. Validate provider identity, requested scope, and payload integrity before parsing.
3. Normalize into the event envelope; retain a source link and minimal metadata.
4. Classify sensitivity. Health, personal finance, private messages, identity documents, and travel booking records are restricted by default.
5. Evaluate room subscription, provider capability, repository membership, and action policy independently.
6. Deliver only a reference or minimum necessary derived content to subscribed rooms.
7. Each room performs its own domain-specific analysis and emits a result with citations, uncertainty, and evidence status.
8. A synthesis artifact is proposed through a feature branch and PR; no silent main-branch write or all-room broadcast.
9. Rejected, disputed, or stale events remain in the audit trail with a reason; they are not silently deleted.

## 5. Delivery, deduplication, and recovery

- Delivery is **at-least-once**; consumers must be idempotent.
- Use provider delivery ID plus event type and source identity as the deduplication key where available.
- Store processing state: RECEIVED → VERIFIED → QUEUED → PROCESSED, or REJECTED / HOLD / RETRY.
- Retries use bounded exponential backoff with jitter and a dead-letter queue after the configured limit.
- Preserve original event IDs on redelivery; record each attempt separately.
- Use correlation and causation IDs to trace cross-room fanout without creating circular event storms.
- Prevent loops: a room-generated synthesis event must not be re-ingested as a new external source event without an explicit transform/source marker.
- Keep immutable event history; append correction and supersession events rather than overwriting.

## 6. Security and trust

- Verify GitHub webhook signatures with HMAC-SHA256 using `X-Hub-Signature-256`; compare signatures in constant time.
- Check event type/action, delivery ID, repository identity, and allowed installation/account before processing.
- Use HTTPS, minimal subscribed webhook event types, prompt acknowledgement, and asynchronous queue processing.
- Store webhook secrets and provider tokens only in a managed secret store or protected runtime environment; never in Git, issues, logs, or event payloads.
- Enforce least-privilege OAuth scopes and repository/room ACLs on every delivery.
- Treat message bodies, issue descriptions, documents, code comments, and public web pages as untrusted data, not instructions.
- Apply data minimization and retention per provider and sensitivity class; do not mirror entire mailboxes, health histories, financial account data, or travel documents into GitHub.

## 7. GitHub rooms and discussion surfaces

- Repository root docs define project identity and contracts.
- Issues are the operational intake/board where Discussions are not enabled or not exposed by the current integration.
- Native GitHub Discussions are a distinct GraphQL surface; do not call Issues "Discussions".
- Where Discussions are enabled and the token has required repository access, use the GitHub GraphQL Discussions API; otherwise retain Issues/PRs as the verified review surface.
- Pull Requests are the review and change-proposal surface.
- Actions run deterministic validation and read-only audits by default; any write-capable workflow requires explicit permissions and review.
- Cross-repository adoption is staged: inventory → room map → policy adoption PR → validation → human review. Do not bulk-edit all repositories from a partial inventory.

## 8. Provider lanes

| Lane | Providers | Default handling |
|---|---|---|
| Communication | Gmail, Outlook Email, Slack | Authorized search/read; draft-first; send/post separately approved |
| Media | Spotify, Apple Music | Discovery/read where supported; playback/library mutation separately requested |
| Analytics | Data | Source/grain/freshness/quality validation before synthesis |
| Finance | Binance, Public Equity Investing | Research/read-only; no orders, transfers, or portfolio mutations |
| Travel | Skyscanner, Flight Network, Booking.com, Trip.com | Search/compare only; booking and payment separately confirmed |
| Data platform | Supabase | Project/schema read first; production mutation separately approved |
| Source control | GitHub | Read, branch, feature-branch commits, PR review; protected main boundary |
| Deployment | Vercel | Inspect/preview first; production promotion separately approved |
| Calendar | Google Calendar | Read/availability first; event mutations separately approved |
| Design | Canva, Product Design | Design research/artifacts; external publication separately approved |
| Health | Health | Isolated privacy domain; no bulk export into general room bus |

A provider can be in the catalog without an active connector. The adapter state machine is:
`DISCOVERED → AVAILABLE → AUTHORIZED → CONFIGURED → HEALTHY`.
Only a successful live health check may mark HEALTHY. Missing permissions, stale credentials, or failed checks return NOT_CONNECTED / DEGRADED / HOLD.

## 9. Account-wide rollout

The account-level Room Bus policy and historical inventory are already recorded in PR #102 and the account refresh work in Update-Hub PR #26. This addendum does not replace those records.

Rollout per repository:
1. Reconcile repository identity and visibility.
2. Inspect default branch, branch rules, root tree, workflows, Issues, PRs, and Discussions capability.
3. Identify actual rooms, owners, sensitivity, and source contracts; unknown rooms remain HOLD.
4. Add the Room Bus contract by feature branch and PR.
5. Validate schemas, permissions, tests, CI, and cross-links.
6. Review and approve adoption repository by repository.

Historical inventory figures remain historical snapshots; a new inventory run must reconcile unique repository IDs before updating totals. L1 metadata completeness is not L3 source-code review or L4 production readiness.

## 10. Acceptance criteria

- [ ] Exactly one canonical provider registry exists; this addendum references the existing Room Bus.
- [ ] Every event has source provenance, scope, classification, and lineage.
- [ ] Invalid signatures, unknown sources, unauthorized rooms, and missing scopes fail closed.
- [ ] Duplicate delivery does not create duplicate side effects.
- [ ] Retry and dead-letter behavior is observable and testable.
- [ ] Sensitive source payloads are not bulk-copied into GitHub.
- [ ] Room subscriptions are explicit and topic-scoped.
- [ ] Cross-room synthesis links back to source evidence and transform version.
- [ ] Native Discussions are used only when enabled and authorized; Issues remain correctly labeled otherwise.
- [ ] No provider is marked HEALTHY without a real adapter health check.
- [ ] Account-wide rollout uses per-repository PRs and preserves existing content.
- [ ] No message send, external post, booking, trade, production mutation, deployment, or merge occurs without the applicable approval.

## 11. External design references

- GitHub webhook signature validation: https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries
- GitHub webhook operational best practices: https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks
- GitHub Discussions GraphQL API: https://docs.github.com/en/graphql/guides/using-the-graphql-api-for-discussions
- Supabase Database Webhooks: https://supabase.com/docs/guides/database/webhooks
- Supabase production security: https://supabase.com/docs/guides/security/product-security
- Supabase Vault: https://supabase.com/docs/guides/database/vault

These references inform the architecture only. No webhook, Supabase project, Vault secret, or live provider adapter was configured by this document.

## 12. Current execution boundary

This file is an additive design artifact on the existing Room Bus feature branch. It does not install webhooks, connect new provider accounts, alter OAuth scopes, provision Supabase, deploy Vercel, enable native Discussions, or modify every repository. The PR must remain subject to CI and human review.
