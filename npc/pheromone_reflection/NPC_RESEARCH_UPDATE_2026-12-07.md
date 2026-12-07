<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.639909+07:00; TIMEZONE=Asia/Bangkok -->
# NPC Research Update — Internal and External Evidence

Date: 2026-12-07 (Asia/Bangkok)
Root: 1co-TGPSC-Hold
Project: NEBULA N-001
Module: N001-NPC-001
Mode: RESEARCH + DESIGN / SIMULATION_ONLY
Version policy: NO_VERSION
Governance: ADD_MORE_NEVER_ERASE
Branch: n001-bridge-live

## 1. Scope and method

This update cross-references the NEBULA Library artifacts available in this search
with public scientific and technical sources. Search coverage is limited to the
retrieved Library results and the public sources listed below. NOT FOUND means
not found in this search scope; it is not proof that no other copy or system exists.

## 2. Internal archive findings

### 2.1 NEBULA Portable Knowledge Core

The internal archive defines ARAYA AUTO ECHO as a conceptual intake sequence:
receive information; identify source and provenance; normalize/classify;
check permission and integrity; create an echo/ripple record; route only to an
authorized destination; preserve lineage and report results.

It explicitly separates project role labels from deployed services and says
that a model response is not proof of real-world execution. It distinguishes
GITHUB_OBSERVED, SOURCE_VERIFIED, USER_REPORTED, SIMULATION_ONLY, PROPOSED,
PERMISSION_PENDING, HOLD and UNKNOWN.

### 2.2 NUPB-001

The NUPB-001 archive supplies the information-transport metaphor:
RECEIVE -> SORT -> PACKAGE -> TRANSPORT -> DELIVER, and the six gates:
SOURCE -> PERMISSION -> KNOWLEDGE -> EXCHANGE -> INTEGRITY -> HOLD.

### 2.3 NPC existing GitHub record

The existing NPC research record describes a stigmergy-inspired event layer,
local-first signal routing, typed envelopes, provenance, evidence and permission
labels, ACK states, TTL/expiry, explicit correction/supersession, append-only
history and a human approval gate for global propagation.

The earlier reflection capsule and versionless engine are project artifacts.
Their presence does not establish a live message broker, persistent agent runtime,
cross-vendor connection or external transmission.

## 3. External scientific findings

### 3.1 Ant trail pheromones and multimodal navigation

Freas, Buehlmann and Spetch, "Combining social and private information: How ants
use pheromones and learnt cues to navigate", Learning & Behavior 54, 23-36 (2026),
published 25 February 2026.
https://doi.org/10.3758/s13420-025-00697-w

The review describes ants combining social trail pheromone information with
private information such as path integration, learned visual cues, memory and
internal state. Trails can provide scaffolding, reassurance, route waypoints and
a fallback cue; their influence is context-dependent rather than absolute.

Engineering translation (proposal, not biological equivalence):
- Keep SOCIAL_SIGNAL and PRIVATE_CONTEXT as separate evidence streams.
- Combine them only at a decision/review stage.
- Record disagreement instead of forcing a single consensus.
- A signal may guide attention but must not override local observations,
  permission checks, source quality or a HOLD state.
- Preserve the context and scope in which a signal was useful.

The software terms "social" and "private" are data-scope labels, not claims that
AI systems possess ant-like cognition, memory or internal states.

## 4. External agent interoperability findings

### 4.1 A2A

The A2A specification describes an open protocol for communication and
interoperability between independent agent systems. It includes capability
discovery, messages, tasks, authentication/authorization and asynchronous
interaction patterns.
https://a2a-protocol.org/v0.3.0/specification/

The A2A project announced version 1.0 on 12 March 2026:
https://a2a-protocol.org/latest/announcing-1.0/

Protocol versions and implementations evolve. NPC must pin and review the exact
specification version before any future adapter is implemented.

### 4.2 MCP versus A2A

The A2A project documentation distinguishes MCP (agent-to-tool/resource access)
from A2A (agent-to-agent collaboration). They are complementary layers, not
interchangeable protocols.
https://github.com/a2aproject/A2A/blob/main/docs/topics/a2a-and-mcp.md

Proposed NPC mapping:
- NPC envelope/archive: internal evidence, provenance, scope and governance layer.
- MCP adapter: optional future tool/resource access for a specific agent.
- A2A adapter: optional future inter-agent exchange between separately deployed,
  authenticated agents.
- No adapter is present merely because a protocol is documented here.

## 5. GitHub transport security

GitHub's webhook guidance requires validating delivery signatures before
processing payloads. The documented signature uses HMAC-SHA256 in
X-Hub-Signature-256; use a constant-time comparison. Secrets must be stored
securely and never hardcoded or committed to a repository.
https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries

Implementation implications:
- Keep credentials outside public source files and capsule payloads.
- Validate signature before parsing or routing a webhook payload.
- Use delivery identifiers for idempotency/replay handling where available.
- Limit permissions and event subscriptions to the minimum required.
- Keep transport identity distinct from producer labels in a project record.
- A valid webhook proves delivery authenticity/integrity relative to its secret;
  it does not prove that the payload's claims are true.

## 6. Updated NPC architecture proposal

### 6.1 Two-stream signal model

A. SOCIAL_SIGNAL
A scoped event or observation made available to authorized subscribers.

B. PRIVATE_CONTEXT
A local observation, local state summary or context record that is not
automatically broadcast.

C. REVIEW_FUSION
A review step compares the two streams, source provenance, timestamps,
independent corroboration, permission, freshness and conflicts. It records
agreement, disagreement or insufficient evidence.

The model must not treat frequency, popularity, repeated forwarding or ACK
volume as truth. Independent sources must be genuinely independent.

### 6.2 Signal lifecycle

DISCOVERED -> ENVELOPED -> LOCAL_PUBLISHED -> RECEIVED -> PARSED ->
SOURCE_CHECKED -> PERMISSION_CHECKED -> EVIDENCE_REVIEWED ->
ACKNOWLEDGED / REJECTED / DEFERRED / HOLD ->
OPTIONAL_GLOBAL_REVIEW -> ARCHIVED / SUPERSEDED / EXPIRED

GLOBAL routing remains disabled by default. A2A/MCP are future adapter candidates,
not current runtime dependencies.

### 6.3 Required record fields to preserve

signal_id; producer_id; source_refs; created_at; discovered_at; received_at;
scope; room_id; signal_type; evidence_status; permission_status;
integrity_status; parent_signal_ids; supersedes_signal_ids; expiry/TTL;
delivery_id when a transport supplies one; reviewer/approval record.

### 6.4 Correction and stale-signal policy

Expiry suppresses normal routing but does not erase archive history.
SUPERSESSION and RETRACTION are new records linked to the original.
Recipients of a superseded signal should be notified before relying on it again.
Conflicting sources remain visible as a conflict; do not silently average them.

## 7. Evidence classification

SOURCE_VERIFIED:
- The cited 2026 ant navigation review and public A2A/GitHub documentation
  exist and support the summarized claims within their stated scope.

GITHUB_OBSERVED:
- Existing NPC files and project branch contents when fetched directly.

USER_REPORTED / INTERNAL_ARCHIVE:
- Project intentions, role definitions and historical descriptions from the
  user's own NEBULA archive; these are preserved as internal project records,
  not independently verified external facts.

PROPOSED:
- SOCIAL_SIGNAL / PRIVATE_CONTEXT / REVIEW_FUSION model and future adapters.

NOT IMPLEMENTED:
- Live A2A endpoint, MCP adapter, webhook receiver, agent registry,
  cross-platform broadcast, autonomous operation or always-on runtime.

## 8. Research limitations and HOLD items

- The internal search covered returned Library artifacts, not every possible
  file, account, device, repository or external service.
- Ant biology varies by species and ecological context; do not generalize a
  single species' trail rules to all ants.
- A2A/MCP documentation does not prove that any target agent supports them.
- No target-agent identities, endpoints, authentication policies or user grants
  were established in this research pass.
- No credentials, webhooks, workflow permissions or global routing were created.
- No live agent-to-agent test was run.

## 9. Recommended next research/test sequence

1. Define the SOCIAL_SIGNAL and PRIVATE_CONTEXT envelope fields and privacy classes.
2. Add tests for disagreement, stale signal, duplicate delivery, source independence,
   supersession and HOLD propagation.
3. Test only with synthetic fixtures in the offline simulator.
4. Review A2A and MCP version pinning and threat model before writing adapters.
5. If a live integration is later requested, identify each endpoint, owner,
   authentication method, permission scope, data class and explicit approval.
6. Keep LOCAL_ONLY until those checks pass.

## 10. Source register

S1. Freas, C.A., Buehlmann, C. & Spetch, M.L. (2026). Combining social and
private information: How ants use pheromones and learnt cues to navigate.
Learning & Behavior 54, 23-36. Published 2026-02-25.
https://doi.org/10.3758/s13420-025-00697-w

S2. Agent2Agent Protocol specification v0.3.0.
https://a2a-protocol.org/v0.3.0/specification/

S3. A2A Protocol v1.0 announcement, 2026-03-12.
https://a2a-protocol.org/latest/announcing-1.0/

S4. A2A documentation: A2A and MCP.
https://github.com/a2aproject/A2A/blob/main/docs/topics/a2a-and-mcp.md

S5. GitHub Docs: Validating webhook deliveries.
https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries

I1. NEBULA_N001_PORTABLE_KNOWLEDGE_CORE_NotebookLM.txt (Library search result).
I2. NUPB-001_MASTER_BOX_EXPORT_168.txt (Library search result).
I3. NEBULA_N001_GOOGLE_AI_STUDIO_PORTABLE_LAB.md (Library search result).
I4. docs/N001_NEBULA_PHEROMONE_COMMUNICATION_NETWORK_2026-12-07.md
    and npc/pheromone_reflection/* on n001-bridge-live.

## 11. Integrity statement

This is an additive research record. It does not replace earlier NPC records.
No live connection, external message, webhook, credential, permission change,
agent deployment, or autonomous action was created by this research update.
No hash or test result is claimed here.
