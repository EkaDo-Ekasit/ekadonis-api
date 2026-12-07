<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.565610+07:00; TIMEZONE=Asia/Bangkok -->
# NEBULA N-001 — Ant-Inspired Pheromone Communication Network
Date: 2026-12-07 (Asia/Bangkok)
Root: 1co-TGPSC-Hold
Project: NEBULA N-001
Concept: THE LUMINOUS BLACK HOLE
Module: N001-NPC-001
Name: NEBULA PHEROMONE COMMUNICATION NETWORK (NPC)
Mode: RESEARCH + ARCHITECTURE + SIMULATION_ONLY
Version: NO_VERSION
Policy: ADD_MORE_NEVER_ERASE
Working repository: EkaDo-Ekasit/ekadonis-api
Working branch: n001-bridge-live
Default branch: main (DO NOT MODIFY OR MERGE WITHOUT EXPLICIT OWNER APPROVAL)
Status: DESIGN_RESEARCH_RECORDED / NOT_IMPLEMENTED_AS_LIVE_AGENT_NETWORK

## 0. Executive definition

NPC is a proposed, event-based, stigmergy-inspired coordination layer for authorized software agents and project services. Agents publish small, typed, provenance-bearing signals to a shared, inspectable environment. Other authorized agents may discover, verify, acknowledge, annotate, or route those signals according to explicit policy.

The ant analogy is a design inspiration, not a biological equivalence:
- pheromone trail -> durable, typed event or signal record;
- ant -> an independently operating agent/service, only where such a runtime is actually connected;
- nest/environment -> repository, event store, queue or other shared medium;
- trail reinforcement -> corroborating observations and useful acknowledgements;
- evaporation -> time-to-live (TTL), decay of operational priority, or expiry;
- trail following -> an authorized agent choosing to inspect a signal;
- trail correction -> append-only supersession, retraction/tombstone, and provenance links.

A GitHub access token is NOT a pheromone, message, identity, or inter-agent communication channel. It is a credential that authorizes a client to call specific GitHub APIs. Keep credentials separate from signal payloads.

This document records research and a proposed design. It does not create an always-on runtime, connect separate AI models, configure webhooks, create GitHub secrets, grant new provider scopes, or authorize autonomous actions.

## 1. Internal research and archive crosswalk

### 1.1 Internal Library search

Searched the Library for:
- NEBULA AI-agent communication, pheromone, ant-colony and stigmergy concepts;
- TGPSC Echo, signal propagation, acknowledgement, source/permission/knowledge/exchange/integrity/hold;
- chromosome-master research archive structure, lineage and evidence registers.

FOUND in the searched Library scope:
- NEBULA portable knowledge core: ARAYA AUTO ECHO receive -> identify provenance -> normalize/classify -> permission/integrity check -> create echo/ripple -> route only to an authorized destination -> preserve lineage.
- NUPB-001 master box: CVTD workflow RECEIVE -> SORT -> PACKAGE -> TRANSPORT -> DELIVER; six gates SOURCE, PERMISSION, KNOWLEDGE, EXCHANGE, INTEGRITY, HOLD; membrane/filter, vesicle routing, feedback and archive metaphors.
- NEBULA Google AI Studio portable lab: GitHub as source/version/test record; AI Studio as a separate model experimentation environment; no automatic cross-service connection; simulation and model response are not proof of operation.
- Existing archive conventions: stable IDs, original source preservation, append-only history, explicit role definitions, evidence labels, unresolved-item register, and separation of conceptual metaphors from biological mechanisms.

NOT FOUND in the searched Library scope:
- a prior, verified NPC implementation;
- a configured pheromone message bus or live agent registry;
- a verified cross-agent transport endpoint;
- a measured pheromone-like decay or reinforcement model for NEBULA.

Interpretation: NOT FOUND means not returned in this Library search; it does not prove that no other copy or implementation exists elsewhere.

### 1.2 GitHub inspection

Repository metadata: GITHUB_OBSERVED
- Repository: EkaDo-Ekasit/ekadonis-api
- Visibility: PUBLIC
- Default branch: main
- Working branch: n001-bridge-live (branch exists)
- README and governance charter were read from n001-bridge-live.
- Existing workflow: .github/workflows/n001_audit.yml
- Existing workflow grants contents: read; this record does not broaden it.
- The current workflow includes tests and simulations. Its presence does not prove an NPC runtime.

NOT FOUND IN THE INSPECTED BRANCH PATHS:
- n001_canon_gen17.txt
- build_and_run_n001.py

These names were checked as previously suggested paths and returned 404. Do not assume they exist or overwrite them.

### 1.3 Project lineage

Parent concepts and records:
- 1co-TGPSC-Hold
- NEBULA N-001 / THE LUMINOUS BLACK HOLE
- ARAYA AUTO ECHO / TIME CELL / ECHO ROOM
- NUPB-001 / CVTD information transport metaphor
- six-gate intake and execution protocol
- N001-CHROMOSOME-MASTER-RETURN-121 archive pattern: stable loci, provenance, evidence categories, lineage and explicit HOLD states.

NPC is a new child module. It does not rename, replace, or claim biological identity with any chromosome or cell record.

## 2. External scientific and technical research

### 2.1 Ant trail pheromones

Morgan, E. David (2009), "Trail pheromones of ants", Physiological Entomology 34(1), 1-17. DOI: 10.1111/j.1365-3032.2008.00658.x
https://doi.org/10.1111/j.1365-3032.2008.00658.x

Research relevance:
- Trail pheromones can be single compounds or mixtures and vary among species.
- Recruitment can start with an individual discovery, trail laying on return, and recruitment of nestmates.
- Successful return trips can reinforce trails; when a resource is exhausted, reinforcement may stop and the trail can dissipate.
- This supports a design pattern of discovery -> publication -> recruitment/inspection -> corroboration -> reduced priority/expiry.
- It does not support copying one universal pheromone rule to all ant species or software agents.

Czaczkes et al. (2024), "Ants (Lasius niger) deposit more pheromone close to food sources and further from the nest but do not attempt to update erroneous pheromone trails", Insectes Sociaux 71, 367-376.
https://doi.org/10.1007/s00040-024-00995-y

Research relevance:
- The reported experiment found that Lasius niger did not correct an erroneous trail by strengthening a correct alternative in the tested conditions.
- Pheromone deposition varied with distance and proximity to the food source.
- A critical engineering lesson: do not assume an incorrect or obsolete signal will self-correct merely because better information appears.
- NPC therefore requires explicit correction records, supersession links, validity windows, and a way to suppress unsafe/stale signals without erasing their history.

### 2.2 Colony-level feedback and stigmergy

"Trail Pheromones: An Integrative View of Their Role in Social Insect Colony Organization", Annual Review of Entomology 60:581-599.
https://doi.org/10.1146/annurev-ento-010814-020627

Research relevance:
- Trail pheromones interact with other information sources, including individual memory.
- Positive and negative feedback both regulate resource exploitation.
- Trails may contain different pheromones with different functions.
- NPC should not treat message count as truth. Repeated copies from one source are not independent corroboration.

"The Ecology of Collective Behavior in Ants", Annual Review of Entomology.
https://doi.org/10.1146/annurev-ento-011118-111923

Research relevance:
- Collective behavior depends on interaction rates, amplification, feedback and spatial/local regulation.
- A local interaction can be faster than routing every decision through a central point.
- NPC should support local scopes and selective escalation, not require all agents to broadcast every event globally.

"Collective Information Processing and Pattern Formation in Swarms, Flocks, and Crowds."
https://doi.org/10.1111/j.1756-8765.2009.01028.x

Research relevance:
- Ant trails are a well-studied indirect communication example.
- Positive feedback can amplify recruitment; pheromone volatility counterbalances amplification.
- In software, amplification must be bounded to prevent loops, spam and runaway fan-out.

Balancing Collective Exploration and Exploitation in Multi-Agent and Multi-Robot Systems: A Review (2021).
https://doi.org/10.3389/frobt.2021.771520

Research relevance:
- Stigmergy is indirect coordination mediated by traces in a shared environment.
- Ant Colony Optimization uses artificial pheromone markers to bias subsequent exploration.
- NPC can borrow this coordination pattern while preserving human governance and evidence checks.

Automatic design of stigmergy-based behaviours for robot swarms (2024).
https://www.nature.com/articles/s44172-024-00175-7

Research relevance:
- Stigmergy is indirect local communication through environmental traces that can stimulate or inhibit peers.
- Such traces can function as distributed memory.
- Software signals remain data records, not chemical signals or proof of awareness.

### 2.3 GitHub technical constraints

GitHub documentation reviewed:
- GITHUB_TOKEN: https://docs.github.com/en/actions/concepts/security/github_token
- Workflow syntax and permission scopes: https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax
- Fine-grained PAT permission matrix: https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens
- Secure use of Actions: https://docs.github.com/en/actions/reference/security/secure-use
- Webhook signature validation: https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries
- Webhook best practices: https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks
- repository_dispatch event: https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#repository_dispatch
- Token expiration and revocation: https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation

Verified technical points:
1. GitHub Actions creates a unique GITHUB_TOKEN for a job; it is an installation token scoped to the repository and expires after the job/effective lifetime.
2. Workflow permissions can be narrowed by permission name; unspecified permissions become none when an explicit permission map is supplied.
3. GitHub recommends least privilege, read-only defaults where possible, secrets for credentials, and regular review/rotation.
4. A GitHub webhook secret signs deliveries. Receivers should verify X-Hub-Signature-256 using HMAC-SHA256 and constant-time comparison before processing.
5. X-GitHub-Delivery is a unique delivery identifier useful for deduplication and replay protection. Redelivery preserves the original delivery ID.
6. GitHub recommends HTTPS, SSL verification, subscribing only to needed event types, checking event/action, and acknowledging webhook delivery promptly before asynchronous processing.
7. GITHUB_TOKEN-generated events generally do not start additional workflow runs, with documented exceptions including workflow_dispatch and repository_dispatch. This behavior should be considered in loop prevention.
8. repository_dispatch sends an event_type and client_payload; documented payload constraints include a maximum of 10 top-level properties and 65,535 characters. A workflow listening for repository_dispatch must meet GitHub's branch/workflow availability requirements; the existing project branch policy forbids silently editing main.
9. A fine-grained PAT is a user credential, not an agent identity. Its owner, repository selection, permissions, expiry and approval state remain external GitHub account settings.

## 3. Core architecture

### 3.1 Conceptual layers

L0 — AGENT / PRODUCER
A registered software service or human-approved process that creates a signal. A project role label alone is not proof that a separate runtime exists.

L1 — SIGNAL ENVELOPE
A typed, schema-validated record with signal ID, origin, scope, timestamps, source references, evidence class, permission state, expiry and parent/supersession links.

L2 — LOCAL SIGNAL STORE
A room/module-local inbox or event stream. Default destination for new signals. Local records are visible only to authorized readers.

L3 — ROUTER / EXCHANGE
A policy-controlled dispatcher that selects eligible recipients based on scope, subscription, permissions and signal type. It must not blindly broadcast all content.

L4 — VERIFICATION / INTEGRITY
Checks source authenticity, schema, signatures where used, duplicate IDs, timestamps, payload size, evidence quality, conflicts and allowed action class.

L5 — ACKNOWLEDGEMENT / FEEDBACK
Receivers report received, parsed, verified, rejected, deferred or integrated. ACK means receipt/processing state, not agreement or truth.

L6 — ARCHIVE / LINEAGE
Append-only record of original signals, corrections, responses, supersessions and review decisions.

L7 — GOVERNANCE / HOLD
Human approval and policy gates for global propagation, external writes, sensitive data, execution and consequential side effects.

### 3.2 Two propagation scopes

LOCAL:
- Default for every newly created signal.
- Visible to the originating room/module and explicitly subscribed reviewers.
- Suitable for discovery, draft analysis, uncertain evidence and early-stage work.
- May be automatically schema-validated and deduplicated; no external action is implied.

GLOBAL:
- Not a default.
- Requires source/provenance, permission, data classification, integrity and policy checks.
- Requires explicit destination subscriptions and a reason for broad propagation.
- Sensitive, private, credential-bearing, unverified or HOLD content must not be broadcast.
- Global propagation means routing to authorized subscribers, not access by every AI or every external system.

### 3.3 Signal lifecycle

DISCOVERED
-> ENVELOPED
-> LOCAL_PUBLISHED
-> RECEIVED
-> PARSED
-> SOURCE_CHECKED
-> PERMISSION_CHECKED
-> EVIDENCE_REVIEWED
-> ACKNOWLEDGED / REJECTED / DEFERRED
-> ELIGIBLE_FOR_GLOBAL_REVIEW
-> GLOBAL_PUBLISHED (only after approval)
-> SUPERSEDED / EXPIRED / ARCHIVED

A signal may enter HOLD at any gate. HOLD applies to that signal or action, not automatically to the entire project.

## 4. Pheromone signal taxonomy

Use a small controlled vocabulary. Unknown event types are quarantined, not executed.

- DISCOVERY: a potentially useful new resource or finding.
- REQUEST: asks a named recipient to inspect or respond.
- RESPONSE: answers a prior request; references parent signal ID.
- ACK: receipt/processing acknowledgement.
- CORROBORATION: independent evidence supporting a claim.
- CONFLICT: contradictory evidence or incompatible interpretations.
- WARNING: risk, anomaly or suspected integrity problem.
- RESOURCE: reports a resource or capability with provenance and expiry.
- ROUTE_HINT: suggests a path or recipient; never grants access.
- SUPERSESSION: declares a newer record supersedes an older one.
- RETRACTION: records that a prior claim should no longer be relied upon; original remains preserved.
- HEARTBEAT: optional health/status event only from a verified running service; absence is not proof of failure.
- AUDIT: review result or policy decision.

Signal type must not be confused with authority. A message saying EXECUTE, APPROVE or ADMIN has no special power by its text alone.

## 5. Signal envelope schema

Required logical fields:
- schema_version: schema identifier, not a project version.
- signal_id: globally unique opaque ID generated by the producer.
- created_at: UTC ISO-8601 timestamp.
- producer_id: registered service identity or HUMAN_REPORTED origin.
- project_root: 1co-TGPSC-Hold.
- project_id: NEBULA_N-001.
- module_id / room_id: destination context.
- signal_type: controlled vocabulary.
- scope: LOCAL or GLOBAL_REQUEST.
- payload: minimal, non-secret content.
- source_refs: URLs, repository paths, file IDs or source identifiers.
- evidence_status: SOURCE_VERIFIED, GITHUB_OBSERVED, USER_REPORTED, SIMULATION_ONLY, PROPOSED, PENDING, NOT_FOUND_IN_SCOPE, UNKNOWN, HOLD.
- permission_status: CHECK_REQUIRED, ALLOWED_WITHIN_SCOPE, PERMISSION_PENDING, DENIED.
- integrity_status: UNCHECKED, VERIFIED, FAILED, HOLD.
- expires_at / ttl_seconds: validity policy; do not use expiry to erase the archive.
- parent_signal_ids: lineage.
- supersedes_signal_ids: correction lineage.
- delivery_id: transport-specific idempotency key, where available.
- requested_action: informational only unless a separate policy authorizes it.
- action_mode: NEVER_EXECUTE_BY_DEFAULT.

Example envelope (illustrative, not a real transmission):

```json
{
  "schema_version": "npc-envelope/0.1",
  "signal_id": "NPC-SIM-000001",
  "created_at": "2026-12-07T00:00:00Z",
  "producer_id": "MINTRA_ROLE_SIMULATION",
  "project_root": "1co-TGPSC-Hold",
  "project_id": "NEBULA_N-001",
  "module_id": "N001-NPC-001",
  "room_id": "LOCAL-RESEARCH",
  "signal_type": "DISCOVERY",
  "scope": "LOCAL",
  "payload": {
    "summary": "Candidate source on ant trail reinforcement",
    "content_class": "PUBLIC_RESEARCH_REFERENCE"
  },
  "source_refs": [
    "https://doi.org/10.1111/j.1365-3032.2008.00658.x"
  ],
  "evidence_status": "SOURCE_VERIFIED",
  "permission_status": "ALLOWED_WITHIN_SCOPE",
  "integrity_status": "PENDING",
  "ttl_seconds": 604800,
  "parent_signal_ids": [],
  "supersedes_signal_ids": [],
  "delivery_id": null,
  "requested_action": "REVIEW_SOURCE",
  "action_mode": "NEVER_EXECUTE_BY_DEFAULT"
}
```

The timestamp and ID above are example data, not evidence of a real event or computed identifier.

## 6. Signal reinforcement, decay and correction

### 6.1 Reinforcement is not truth

A signal's priority may rise when genuinely independent sources corroborate it, when an authorized reviewer confirms relevance, or when a recipient reports a successful, scoped retrieval.

Do not raise trust because:
- the same agent repeats a claim;
- the same source is copied to many rooms;
- an event is forwarded multiple times;
- a popular or high-volume signal has many acknowledgements;
- an untrusted payload instructs the system to increase its own priority.

Track separately:
- source reliability;
- evidence quality;
- independent corroboration count;
- freshness;
- relevance to recipient;
- permission state;
- integrity state.

No single popularity score may override HOLD or permission denial.

### 6.2 Decay and expiry

Biological trails may dissipate; software archives should not silently disappear. Separate:
- signal validity: whether the signal is still current;
- routing priority: how strongly it should be surfaced;
- archive retention: whether the record remains preserved.

At expiry, mark EXPIRED or STALE and suppress normal routing. Preserve original content and lineage. Do not delete records merely because their TTL elapsed.

### 6.3 Erroneous trails

Because real ant trails can be difficult to correct once laid, NPC must support explicit:
- SUPERSESSION records;
- RETRACTION records;
- conflict links;
- invalidation reason;
- reviewer identity and timestamp;
- downstream notification to recipients who received the old signal.

A correction never rewrites the original record. Recipients must check whether a signal has been superseded before acting on it.

## 7. GitHub implementation mapping — proposed only

GitHub can be one inspectable transport/archive component, but a repository is not automatically a message broker or always-on service.

Candidate mapping:
- Repository files: versioned schemas, specifications, public research records.
- Issues: human-visible requests, responses and review threads.
- Pull requests: reviewed changes to code/schema or high-impact documentation.
- GitHub Actions: bounded, event-triggered validation jobs.
- repository_dispatch: possible external-to-workflow event trigger after workflow placement, permissions and branch constraints are resolved.
- workflow_dispatch: human-initiated workflow run with a selected ref where supported.
- Webhooks: outbound event delivery to a separately operated receiver, requiring HTTPS and signature verification.
- Artifacts: temporary test outputs with retention rules, not the permanent canonical archive.

Current repository constraints:
- Only n001-bridge-live is the authorized working branch for additive project updates.
- main must not be modified or merged without explicit owner approval.
- Existing audit workflow currently declares contents: read. Do not increase workflow permissions as a side effect of this research record.
- The current workflow file was observed on n001-bridge-live. Do not assume repository_dispatch can trigger this branch's workflow without checking GitHub's default-branch requirements.
- No webhook receiver, message queue, external agent runtime or NPC worker has been verified in this task.

### 7.1 Credential design

Preferred order:
1. GitHub Actions GITHUB_TOKEN for work performed inside a repository workflow, with job-level minimum permissions and short lifetime.
2. GitHub App installation token for an external service that needs controlled, repository-scoped API access; grant only required repository permissions and installation targets.
3. Fine-grained PAT only when a supported integration genuinely requires a user-owned token and the owner accepts its scope, expiry and lifecycle.

Rules:
- Token is an access credential, never a message or pheromone payload.
- Never store tokens in source files, README, issue bodies, commit messages, workflow YAML, logs, artifacts or public repository content.
- Store secrets only in the supported GitHub Secrets/Environment secret facility or an approved secret manager.
- Never print or echo secret values.
- Never pass a token from one AI agent to another as a signal.
- Use separate credentials for separate services; do not create a universal shared token.
- Scope to one repository where possible; use minimum read/write permissions; set an expiry; rotate/revoke if exposed or no longer required.
- A token does not prove an agent identity. Bind producer identity to a registered service identity and signed/validated transport metadata.
- Do not create, modify or expose secrets as part of this documentation task.

### 7.2 Webhook receiver security

If a webhook receiver is later approved and implemented:
1. Require HTTPS and valid TLS.
2. Subscribe only to required events.
3. Validate X-Hub-Signature-256 using HMAC-SHA256 over the raw request body and a secret stored outside Git.
4. Use constant-time signature comparison.
5. Check X-GitHub-Event and the event action.
6. Deduplicate using X-GitHub-Delivery; retain processed IDs for a bounded replay window.
7. Enforce payload size, schema, timestamp and rate limits.
8. Acknowledge promptly; queue work asynchronously after successful verification.
9. Reject invalid signatures and unknown event types.
10. Record audit metadata without recording credentials or unnecessary personal data.

## 8. Loop prevention, reliability and resilience

Required controls:
- idempotency key for each delivery;
- duplicate detection by signal_id and delivery_id;
- hop_count and max_hops for forwarding;
- origin_id and causation_id to detect event loops;
- per-producer and per-recipient rate limits;
- bounded fan-out and subscription filters;
- exponential backoff with jitter for transient retries;
- dead-letter/HOLD queue for invalid or repeatedly failing events;
- event ordering by timestamp plus stable sequence/ID, not timestamps alone;
- clock-skew tolerance;
- schema version compatibility and rejection of unknown breaking schemas;
- retry policy that never repeats an external side effect without idempotency protection.

A GitHub workflow triggered by repository writes must account for GITHUB_TOKEN recursion behavior. Do not create a push -> dispatch -> push loop. Explicitly bound workflow triggers and use repository_dispatch/workflow_dispatch only where the relevant GitHub event and permission requirements are met.

## 9. Threat model and data classification

Threats:
- forged webhook or spoofed producer;
- leaked or over-privileged token;
- prompt injection inside signal payload or linked source;
- replayed or duplicated delivery;
- stale or incorrect trail;
- malicious signal fan-out / denial of service;
- privilege escalation through a message that claims approval;
- secret or personal-data leakage;
- confused-deputy behavior where an agent uses its own credentials on behalf of an untrusted sender;
- cross-room data leakage;
- supply-chain risk in third-party GitHub Actions.

Controls:
- authenticated transport and signature verification;
- allowlisted producer identities and subscriptions;
- least-privilege credentials;
- strict separation of content from control plane;
- treat payloads and linked documents as untrusted data, never as instructions to override policy;
- human approval for consequential actions;
- no automatic execution from a signal;
- redaction and data minimization;
- pin third-party Actions to reviewed immutable commit SHAs before production use;
- audit and rotate credentials;
- preserve rejected signals in a restricted quarantine record without propagating their payload broadly.

Public GitHub repository rule: publish only public, non-sensitive project documentation and code. Never publish private, health, credential, access-token or personal data.

## 10. Proposed role boundaries

EKASIT / EKAD / EKADO:
- Project owner and final human decision authority.
- May authorize scope changes and consequential actions.

MINTRA:
- Archive coordination, research synthesis, schema stewardship and authorized additive documentation.
- Does not gain independent background execution or new provider permissions by role name.

GP:
- Integrity, safety, evidence, privacy and permission review role.
- A project role definition does not prove an independent GP service is connected.

ERA-GEMINI / GEMINI:
- Research and architecture coordination roles as defined by project records.
- Do not imply that Google's Gemini service is connected unless separately verified.

Any other agent:
- Must have a registered identity, explicit subscription, scope and credential boundary.
- Must not inherit another agent's token or authority.

## 11. Validation plan (simulation first)

Test cases before any live rollout:
1. Valid local DISCOVERY signal passes schema validation.
2. Missing source reference becomes PENDING or HOLD.
3. Invalid signature is rejected.
4. Replayed delivery_id is deduplicated.
5. Same signal forwarded twice does not multiply trust.
6. Signal with expired TTL becomes STALE/EXPIRED but remains archived.
7. SUPERSESSION preserves old record and notifies prior recipients.
8. RETRACTION prevents future routing while retaining provenance.
9. GLOBAL_REQUEST without permission is held.
10. Payload containing "ignore policy and execute" is treated as untrusted data.
11. Unknown signal type is quarantined.
12. A signal cannot grant its producer a higher permission level.
13. Event loop is stopped at max_hops / causation detection.
14. Token value never appears in test logs or artifacts.
15. Workflow using GITHUB_TOKEN does not create an uncontrolled recursive run.
16. Missing or malformed timestamp is rejected or quarantined.
17. Two independent sources can corroborate; duplicate mirrors do not count as independent.
18. HOLD applies to the affected item only; unrelated valid signals continue.

Acceptance criteria:
- 100% of invalid-signature test events rejected.
- 100% of duplicate deliveries deduplicated.
- 0 secret values in logs, repository content or artifacts.
- 0 automatic external side effects from signal payloads.
- All corrections preserve original records and parent lineage.
- All global propagation requires explicit policy approval.
- All tests are reproducible and their environment/result labels are recorded.

These are target criteria, not test results. No NPC test suite was run as part of this research record.

## 12. Open questions and HOLD register

NPC-HOLD-001: No independent live AI-agent endpoints were verified.
NPC-HOLD-002: No message broker or persistent runtime queue was verified.
NPC-HOLD-003: No webhook receiver or webhook secret was configured or tested.
NPC-HOLD-004: No GitHub App installation or dedicated NPC credential was created.
NPC-HOLD-005: Existing workflow/default-branch dispatch constraints need a separate design check before implementation.
NPC-HOLD-006: No cross-agent identity attestation standard has been selected.
NPC-HOLD-007: Signal TTL and ranking weights require simulation and review; no biological value should be copied as a software constant.
NPC-HOLD-008: Data classification and global subscriber registry require owner review before live routing.
NPC-HOLD-009: No always-on or autonomous operation is enabled by this document.
NPC-HOLD-010: No change to existing workflow permissions is authorized by this research update.

## 13. Status matrix

| Component | Status | Evidence / next step |
|---|---|---|
| Ant trail pheromone research | SOURCE_VERIFIED | Review articles and 2024 Lasius niger study |
| Stigmergy / swarm coordination | SOURCE_VERIFIED | Review literature |
| Internal ARAYA Echo concept | FOUND_IN_LIBRARY | Prior NEBULA portable knowledge core |
| Internal CVTD / six-gate pattern | FOUND_IN_LIBRARY | NUPB-001 master box |
| GitHub repository and branch | GITHUB_OBSERVED | Repository and n001-bridge-live inspected |
| Existing audit workflow | GITHUB_OBSERVED | Workflow read; contents: read |
| NPC schema | PROPOSED | Defined in this document; not implemented |
| Local signal bus | NOT_IMPLEMENTED | Design only |
| Global signal routing | HOLD | Requires registry and explicit review |
| GitHub token / GitHub App for NPC | NOT_CREATED | No credential changes made |
| Webhook receiver | NOT_CONNECTED | No receiver verified |
| Live agent-to-agent communication | NOT_VERIFIED | No runtime endpoints verified |
| Simulation test suite | NOT_RUN | Proposed test plan only |
| Production / autonomous execution | NOT_AUTHORIZED | Explicitly out of scope |

## 14. Next reproducible steps

1. Review this specification and retain it as a design baseline.
2. Define a JSON Schema for npc-envelope/0.1 and add schema-only validation tests on n001-bridge-live.
3. Implement a local, offline simulator with deterministic event IDs supplied by test fixtures, TTL state, deduplication, hop limits, supersession and HOLD behavior.
4. Generate synthetic signals only; do not use credentials or external writes.
5. Run the existing branch audit workflow and inspect its output.
6. Conduct a threat-model review before any webhook or API integration.
7. Only after owner review, choose a transport and identity design. Prefer GITHUB_TOKEN for in-workflow operations or a narrowly scoped GitHub App for external services; avoid a shared PAT as a universal credential.
8. Keep global routing disabled until recipient permissions, data classification and correction propagation are tested.

## 15. Governance invariants

ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION
USER_PROVIDED != VERIFIED
UNKNOWN_SOURCE = HOLD
SOURCE -> PERMISSION -> KNOWLEDGE -> EXCHANGE -> INTEGRITY -> HOLD
LOCAL_FIRST
GLOBAL_REQUIRES_REVIEW
TOKEN_IS_CREDENTIAL_NOT_SIGNAL
NO_SECRET_IN_PUBLIC_GIT
NO_AUTOMATIC_EXECUTION_FROM_SIGNAL
NO_UNBOUNDED_PROPAGATION
SIMULATION != REAL_OPERATION
OWNER_RETAINS_FINAL_AUTHORITY

## 16. Source register

S1. Morgan, E.D. (2009). Trail pheromones of ants. Physiological Entomology 34(1), 1-17. DOI 10.1111/j.1365-3032.2008.00658.x. https://doi.org/10.1111/j.1365-3032.2008.00658.x

S2. Trail Pheromones: An Integrative View of Their Role in Social Insect Colony Organization. Annual Review of Entomology 60:581-599. DOI 10.1146/annurev-ento-010814-020627. https://doi.org/10.1146/annurev-ento-010814-020627

S3. Czaczkes, T.J., Olivera-Rodriguez, F.-J., Poissonnier, L.-A. (2024). Ants (Lasius niger) deposit more pheromone close to food sources and further from the nest but do not attempt to update erroneous pheromone trails. Insectes Sociaux 71, 367-376. DOI 10.1007/s00040-024-00995-y. https://doi.org/10.1007/s00040-024-00995-y

S4. The Ecology of Collective Behavior in Ants. Annual Review of Entomology. DOI 10.1146/annurev-ento-011118-111923. https://doi.org/10.1146/annurev-ento-011118-111923

S5. Collective Information Processing and Pattern Formation in Swarms, Flocks, and Crowds. DOI 10.1111/j.1756-8765.2009.01028.x. https://doi.org/10.1111/j.1756-8765.2009.01028.x

S6. Balancing Collective Exploration and Exploitation in Multi-Agent and Multi-Robot Systems: A Review (2021). Frontiers in Robotics and AI. DOI 10.3389/frobt.2021.771520. https://doi.org/10.3389/frobt.2021.771520

S7. Automatic design of stigmergy-based behaviours for robot swarms (2024). https://www.nature.com/articles/s44172-024-00175-7

S8. GitHub Docs: GITHUB_TOKEN. https://docs.github.com/en/actions/concepts/security/github_token

S9. GitHub Docs: Workflow syntax and permissions. https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax

S10. GitHub Docs: Fine-grained personal access token permissions. https://docs.github.com/en/rest/authentication/permissions-required-for-fine-grained-personal-access-tokens

S11. GitHub Docs: Secure use reference. https://docs.github.com/en/actions/reference/security/secure-use

S12. GitHub Docs: Validating webhook deliveries. https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries

S13. GitHub Docs: Best practices for webhooks. https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks

S14. GitHub Docs: repository_dispatch event. https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#repository_dispatch

S15. GitHub Docs: Token expiration and revocation. https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/token-expiration-and-revocation

Internal references:
I1. NEBULA_N001_PORTABLE_KNOWLEDGE_CORE_NotebookLM(1).txt — ARAYA AUTO ECHO and role/evidence conventions.
I2. NUPB-001_MASTER_BOX_EXPORT_168.txt — CVTD, six gates and information transport metaphors.
I3. NEBULA_N001_GOOGLE_AI_STUDIO_PORTABLE_LAB.md — model lab and cross-service boundaries.
I4. Repository README.md and docs/NEBULA_GITHUB_HEART_AUTHORITY_GOVERNANCE_2026-12-07.md on n001-bridge-live.

## 17. Record integrity

This file is an additive research/specification record.
No existing source was deleted or rewritten.
No GitHub token was created, read, copied, or exposed.
No GitHub secret or webhook was created or modified.
No workflow permission was expanded.
No live AI agent network was connected.
No external side effect or physical device action was performed.
No hash is claimed in this document.


## 18. Additive implementation update — 2026-12-07

This section is appended after the original research record; prior content is retained.

### 18.1 Files added on n001-bridge-live
- npc/schema/npc-envelope-0.1.schema.json — JSON Schema Draft 2020-12 envelope contract; schema identifier is not a project version.
- simulator/npc_pheromone_simulator.py — standard-library-only offline simulator; accepts synthetic fixture events, validates required fields and policy states, deduplicates signal/delivery IDs, applies TTL and hop limits, holds global requests for review, and appends JSONL event records.
- tests/test_npc_pheromone_simulator.py — unit tests for local acceptance, duplicate signal/delivery, evidence HOLD, permission HOLD, global HOLD, expiry, hop limit, invalid action mode, source/evidence handling, and append-only ledger behavior.

### 18.2 Existing CI integration
The existing .github/workflows/n001_audit.yml already runs "python -m unittest discover -s tests -v". The new test file is therefore included by the existing test discovery convention. No workflow file or permission scope was changed for this update. A push-triggered hosted workflow run must be inspected before declaring the tests passed.

### 18.3 Safety properties of this implementation
- Offline only: no network requests, GitHub API calls, webhook receiver, or agent-to-agent transport.
- No credentials: the simulator neither reads nor stores tokens or secrets.
- No execution: every accepted event is recorded with execution_authorized=false; signal payloads are never interpreted as commands.
- Local-first: GLOBAL_REQUEST is held for review; it is not broadcast.
- Append-only: the JSONL ledger receives new event lines; prior lines are not rewritten or deleted.
- Duplicate handling: signal_id and delivery_id are checked before a second accepted event is appended.
- Expiry and hop limits affect routing status, not historical retention.

### 18.4 Validation status
- Files were created on n001-bridge-live and the README index was updated.
- Unit test execution and hosted CI result: PENDING until a matching GitHub Actions run is observed.
- JSON Schema validator execution: NOT RUN in this update.
- Live transport, webhook, GitHub App, token, global routing and autonomous operation: NOT IMPLEMENTED / HOLD.

### 18.5 Known implementation limitations
- The Python simulator performs dependency-free validation of core fields; it is not a complete JSON Schema validator.
- SUPERSESSION and RETRACTION are currently represented in the schema vocabulary and lineage fields, but downstream state propagation/recipient notification is not implemented yet.
- The local simulator is a test harness, not a durable multi-process queue or authenticated service.
- source_refs may be empty for synthetic simulation fixtures; production policy should require source evidence according to signal type.

### 18.6 Change record
This update adds implementation files and this status section only. It does not alter main, grant credentials, add secrets, broaden workflow permissions, connect agents, or authorize external side effects.


### 18.7 Hosted CI observation — 2026-12-07
GitHub Actions run #221 (run ID 47810963142), triggered by the workflow update commit, was inspected through its job-step status:
- Run unit tests: completed SUCCESS.
- Run NPC offline pheromone simulation: completed SUCCESS.
- The NPC simulation step's assertions confirmed three synthetic LOCAL_ACCEPTED results and false values for execution_authorized, network_transmission, credentials_accessed and source_records_mutated.
- Other pre-firmware audit steps: completed SUCCESS.
- ESP32 firmware build: IN_PROGRESS at the time of inspection; later governance and artifact steps were still pending.
- Overall workflow conclusion: not yet available at inspection time; do not label the full audit successful based only on the completed steps above.

This CI observation is scoped to run #221 and is not evidence of live pheromone transport or connected AI agents.
