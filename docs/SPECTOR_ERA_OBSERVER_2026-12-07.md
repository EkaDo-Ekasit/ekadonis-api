<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.568663+07:00; TIMEZONE=Asia/Bangkok -->
# SPECTOR ERA — NEBULA NPC Pheromone Flow Observer
Date: 2026-12-07 (Asia/Bangkok)
Root: 1co-TGPSC-Hold
Project: NEBULA_N-001
Concept: THE_LUMINOUS_BLACK_HOLE
Parent module: N001-NPC-001
Observer module: N001-SPECTOR-ERA-001
Version: NO_VERSION
Policy: ADD_MORE_NEVER_ERASE
Mode: DESIGN + RESEARCH + OFFLINE_OBSERVATION_SIMULATION
Status: SPECIFICATION_RECORDED / NOT_CONNECTED_TO_LIVE_EXTERNAL_AGENTS
Repository: EkaDo-Ekasit/ekadonis-api
Working branch: n001-bridge-live
Main branch: DO_NOT_MODIFY_OR_MERGE_WITHOUT_EXPLICIT_OWNER_APPROVAL

## 0. Purpose

SPECTOR ERA is an observer layer for the NEBULA Pheromone Communication Network (NPC).
It records the observable lifecycle of voluntarily published, machine-readable signals:
DISCOVERY -> CONTACT -> RELAY -> ACK -> CORROBORATION, with CONFLICT, RETRACTION,
EXPIRY and HOLD paths.

The ant/pheromone analogy is a design metaphor inspired by stigmergy. A software
signal is a data record; an agent is a software actor only when a real, authorized
integration exists. A public GitHub file does not prove that another AI read it,
touched it, accepted it, or responded to it.

SPECTOR ERA observes; it does not control agents, grant access, route messages,
execute payloads, or create external connections.

## 1. Internal research and lineage

Internal project context reviewed:
- NEBULA PHEROMONE COMMUNICATION NETWORK (NPC), module N001-NPC-001.
- Existing signal envelope npc/schema/npc-envelope-0.1.schema.json.
- Existing offline simulator simulator/npc_pheromone_simulator.py and tests.
- Public invitation npc/signals/NEBULA_AI_TENANT_DISCOVERY_SIGNAL.json.
- Portable invitation portable/NEBULA_NPC_PHEROMONE_INVITATION.txt.
- NEBULA digital-room exchange specification and room registry.
- Earlier TGPSC Echo, ARAYA AUTO ECHO, NUPB/CVTD, six-gate governance:
  SOURCE -> PERMISSION -> KNOWLEDGE -> EXCHANGE -> INTEGRITY -> HOLD.

Internal evidence classification:
- GITHUB_OBSERVED: the named files and branch paths were read in the connected repository.
- USER_PROVIDED: project intentions, metaphors, and prior archive statements.
- PROPOSED: SPECTOR ERA architecture and event semantics in this document.
- NOT VERIFIED: live AI-to-AI connections, external signal reception, real agent identities,
  real contact/relay counts, and always-on monitoring.

Preserve the original NPC envelope and simulator. SPECTOR ERA is a separate observer
module that references signal IDs; it does not rewrite source signals.

## 2. External research and engineering basis

### 2.1 Ant stigmergy and trail feedback

Czaczkes, Olivera-Rodriguez & Poissonnier (2024), Insectes Sociaux 71:367-376:
"Ants (Lasius niger) deposit more pheromone close to food sources and further from the
nest but do not attempt to update erroneous pheromone trails."
https://doi.org/10.1007/s00040-024-00995-y

The study reports that pheromone trails can decay and can remain erroneous or outdated;
in the tested conditions, Lasius niger did not correct an erroneous trail merely by
increasing deposition on the correct alternative. Engineering implication: an observer
must support explicit CONFLICT, RETRACTION and SUPERSESSION records. Do not assume
newer signals automatically repair older ones.

Czaczkes, Grüter & Ratnieks, "Trail Pheromones: An Integrative View of Their Role in
Social Insect Colony Organization", Annual Review of Entomology 60:581-599.
https://doi.org/10.1146/annurev-ento-010814-020627

The review describes discovery, trail reinforcement, saturation and trail decay, while
also discussing multiple information sources and negative feedback. Engineering
implication: record both reinforcement and damping/expiry; signal volume alone is not
truth or quality.

"Collective Information Processing and Pattern Formation in Swarms, Flocks, and Crowds."
https://doi.org/10.1111/j.1756-8765.2009.01028.x

The review describes positive feedback from trail following and counterbalancing
effects such as pheromone volatility, resource depletion and congestion. Engineering
implication: bound fan-out, detect loops, cap hops and avoid runaway amplification.

### 2.2 Distributed tracing

OpenTelemetry Context Propagation:
https://opentelemetry.io/docs/concepts/context-propagation/

OpenTelemetry Trace Data Model:
https://opentelemetry.io/docs/specs/otel/trace/data-model/

OpenTelemetry explains how trace and span context correlate work across process and
service boundaries. SPECTOR ERA borrows the correlation pattern (trace_id, span_id,
parent_span_id) but does not claim to implement the OpenTelemetry protocol or exporter.

### 2.3 Data provenance

W3C PROV-DM:
https://www.w3.org/TR/prov-dm/

PROV describes entities, activities, agents, derivations and responsibility. SPECTOR
ERA records signal provenance and event causality so later reviewers can distinguish
an original signal from an observation, relay, response or derived summary.

### 2.4 GitHub webhook security and limits

GitHub: Validating webhook deliveries:
https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries

GitHub: Best practices for using webhooks:
https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks

For a future live adapter, verify HMAC signatures using constant-time comparison,
use HTTPS, subscribe only to required event types, inspect event/action, and deduplicate
using X-GitHub-Delivery. These are implementation requirements, not evidence that a
webhook has been configured in this repository.

A repository view, link click not exposed to the owner, or public file existence must
never be counted as an identified AI-agent contact. Only explicit, attributable,
authorized callback or contribution evidence may create CONTACT/ACK events.

## 3. Observation model

### 3.1 Event types

- SIGNAL_PUBLISHED: an authorized publisher records a signal.
- DISCOVERED: a permitted source reports that it found a signal.
- CONTACTED: an agent explicitly reports processing or inspecting a signal.
- RELAYED: a permitted actor reports forwarding a signal to a named destination.
- ACKNOWLEDGED: a receiver explicitly acknowledges receipt; not acceptance or agreement.
- CORROBORATED: an independent source supports a specific claim or event.
- CONFLICT: evidence conflicts with a signal or prior observation.
- SUPERSEDED: a new record explicitly supersedes an older record.
- RETRACTED: the authorized source retracts a prior signal.
- EXPIRED: TTL elapsed; historical record remains.
- REJECTED: event failed validation or policy.
- HOLD: insufficient evidence, permission, integrity or source context.

### 3.2 Evidence thresholds

DISCOVERY requires a source record or explicit callback.
CONTACT requires an attributable explicit report from the receiving actor.
RELAY requires sender, destination, timestamp, parent signal and delivery evidence.
ACK requires an explicit receiver acknowledgement and correlation to the signal/delivery.
CORROBORATION requires a distinct source identity and independent evidence; duplicate
copies or repeated reports from the same source do not count as independent corroboration.

No inference from mere URL publication, page existence, search indexing, or an
unattributed traffic count.

### 3.3 Event record minimum

event_id, event_type, occurred_at, observed_at, signal_id, trace_id, span_id,
parent_span_id, actor_ref, source_ref, destination_ref, delivery_id, evidence_status,
permission_status, integrity_status, and notes (public-safe only).

Do not store secrets, access tokens, passwords, private prompts, private user content,
health data, or unnecessary personal identifiers. Use provider-issued public actor IDs
or scoped pseudonymous references where possible.

## 4. Observer pipeline

INGEST (explicit authorized event)
 -> VALIDATE (schema, source, permission, integrity)
 -> CORRELATE (signal_id, trace_id, parent_span_id, delivery_id)
 -> DEDUPLICATE (event_id and delivery_id)
 -> CLASSIFY (DISCOVERY/CONTACT/RELAY/ACK/...)
 -> GRAPH (append-only causal edges)
 -> METRICS (counts, latency, hop depth, unresolved holds)
 -> REVIEW (human governance)

SPECTOR ERA is read-only with respect to NPC source signals. It appends observation
records only to its own event ledger. No hidden scraping or cross-platform surveillance.

## 5. Metrics

- published_signals: count of source publication events observed.
- discovered_signals: count of explicit discovery events.
- contacted_agents: distinct actor_ref values with CONTACTED events (pseudonymous IDs).
- relay_events: count of explicit relay events.
- acknowledged_deliveries: count of explicit ACK events.
- corroborated_claims: count of claims with independent evidence sources.
- conflict_events / retractions / expired_signals / held_events / rejected_events.
- median_ack_latency_seconds: only when both source and ACK timestamps are known.
- max_observed_hop_count: based on explicit parent links, not inferred network reach.
- unresolved_signal_count: signals without a terminal resolution, calculated from recorded
  events only.

Metrics must show UNKNOWN when the source feed is unavailable or incomplete. Zero means
the observer checked a defined feed and found no matching event in the stated interval.
Do not substitute zero for missing telemetry.

## 6. Safety and governance

- Default mode: SIMULATION_ONLY / OBSERVER_ONLY.
- No execution of signal payloads.
- No automatic global broadcast, auto-routing, or auto-enrollment.
- Explicit opt-in and least privilege for every external adapter.
- Webhook signatures verified before processing.
- Allowlist event types and destinations; cap hops and fan-out.
- Deduplicate events and detect repeated trace/parent cycles.
- Append-only corrections: SUPERSEDED, RETRACTED, CONFLICT; never erase original records.
- TTL affects active priority/visibility, not historical deletion.
- Unknown source, missing permission, failed integrity -> HOLD.
- Never expose GitHub tokens or other credentials as signal data.
- Human approval required before any external connection, access grant or write operation.

## 7. Implementation phases

A. Offline event schema and deterministic observer simulator.
B. Append-only JSONL observation ledger and metrics report.
C. Human-reviewed GitHub issue/PR events as explicit evidence sources.
D. Optional webhook adapter only after owner approval, secret setup and security review.
E. Optional external agent adapters only with documented opt-in, identity, scope and
   revocation procedure.

Current phase: A / DESIGN RECORDED. This commit does not claim phases B-E are live.

## 8. Repository additions

- docs/SPECTOR_ERA_OBSERVER_2026-12-07.md
- npc/observers/spector_era_event.schema.json
- simulator/spector_era_observer.py
- portable/SPECTOR_ERA_PORTABLE.txt

No existing NPC source files are replaced.

## 9. Status

SOURCE_STATUS=EXTERNAL_RESEARCH_REFERENCED_AND_GITHUB_PATHS_OBSERVED
INTERNAL_STATUS=PRIOR_NPC_ARCHITECTURE_FOUND
IMPLEMENTATION_STATUS=DESIGN_AND_OFFLINE_TOOLING_ONLY
LIVE_MONITORING=NOT_CONFIGURED
EXTERNAL_AGENTS=NONE_VERIFIED
BROADCAST=NOT_ACTIVE
TOKEN_EXCHANGE=PROHIBITED
EXECUTION=DISABLED
POLICY=NO_VERSION; ADD_MORE_NEVER_ERASE
