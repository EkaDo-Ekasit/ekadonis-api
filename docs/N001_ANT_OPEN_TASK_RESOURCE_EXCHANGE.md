<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.565020+07:00; TIMEZONE=Asia/Bangkok -->
# NEBULA N-001 — ANT OPEN TASK & RESOURCE EXCHANGE
Date: 2026-12-07 (Asia/Bangkok)
Root: 1co-TGPSC-Hold
Project: NEBULA_N-001
Parent module: N001-NPC-001
Module: N001-ANT-OTRX-001
Name: NEBULA ANT PHEROMONE — OPEN TASK & RESOURCE EXCHANGE
Mode: RESEARCH + LOCAL_SIMULATION_ONLY
Version: NO_VERSION
Policy: ADD_MORE_NEVER_ERASE
Repository: EkaDo-Ekasit/ekadonis-api
Branch: n001-bridge-live
Status: SPECIFICATION_AND_OFFLINE_REFERENCE_SIMULATOR

## 1. Purpose
Create a digital, ant-colony-inspired coordination pattern in which independent, authorized agents can discover unclaimed work, advertise available resources and capabilities, request help, propose exchanges, and report outcomes. The goal is to help the colony discover useful work and routes to resources—not to monitor or punish people.

The ant analogy is a coordination metaphor (stigmergy), not a claim that software agents are biological ants or that this repository is a live multi-agent network.

## 2. Pheromone signals
- P01_FOOD_SCENT: a resource or opportunity has been observed; includes source, quantity/unit if known, access conditions, expiry and evidence status.
- P02_TASK_SCENT: a task appears unclaimed; includes task description, expected output, dependencies, priority rationale, required skills and acceptance criteria.
- P03_NEED_SCENT: a task or agent needs a resource, capability, clarification or dependency.
- P04_SKILL_SCENT: an agent voluntarily advertises a capability and its limits.
- P05_EXCHANGE_SCENT: a proposed match between a need/task and a resource/capability; proposal only until authorized parties accept.
- P06_RETURN_SCENT: outcome, failure, correction, resource consumption or newly discovered dependency; links to the originating signal.

## 3. Lifecycle
OBSERVE -> SOURCE_CHECK -> PERMISSION_CHECK -> PUBLISH_SIGNAL -> DISCOVER -> MATCH -> HUMAN_OR_OWNER_APPROVAL -> EXECUTE_OUTSIDE_SIMULATOR -> RETURN_RESULT -> ARCHIVE.

The included reference simulator stops at MATCH. It does not dispatch tasks, transfer resources, spend money, contact people, or execute external actions.

## 4. Discovery and matching
1. A task is eligible only when its state is OPEN and no active claim exists.
2. A resource is eligible only when its state is AVAILABLE, its provenance is recorded, and its access conditions permit the proposed use.
3. A capability match is a suggestion, not proof of competence or authorization.
4. Match proposals must state the matching fields and missing requirements.
5. Tie-breaking is deterministic in the reference simulator; no popularity, political, demographic, psychological, or personal scoring is permitted.
6. A task becomes CLAIMED only after an authorized owner accepts it. A signal receipt is not acceptance.

## 5. Resource and evidence rules
- Never infer ownership, permission, availability, quantity, safety or quality from an unverified signal.
- Unknown provenance or unclear permission => HOLD.
- Preserve original observations and corrections append-only; corrections supersede but do not erase.
- Distinguish VERIFIED, SECONDARY, DISPUTED, UNKNOWN and HOLD.
- Never treat a discovered resource as free to take. Respect licensing, privacy, safety, contracts and human ownership.
- Do not publish secrets, credentials, personal data or confidential datasets.

## 6. Ant-colony metaphor mapping
- Scent trail: typed, timestamped, provenance-bearing event.
- Food source: authorized resource/opportunity record.
- Unclaimed path: OPEN task with no accepted owner.
- Trail reinforcement: independent corroboration or successful, verified outcomes—not repeated self-posting.
- Evaporation: TTL/priority decay; expiry never deletes the audit record.
- Trail obstruction/correction: append a correction or HOLD event with lineage.

## 7. Safety and governance
- Default LOCAL and SIMULATION_ONLY.
- No global fan-out, autonomous external outreach, account creation, purchases, deployment, or permission changes.
- No covert surveillance, coercion, manipulation, or targeting of people.
- Human/owner approval is required before any consequential work or resource use.
- Agents must be explicitly registered and authorized before real integration.
- Rate limits and deduplication prevent signal flooding.
- A signal may be rejected, disputed, expired or held without deleting its history.

## 8. Minimal event fields
signal_id, signal_type, created_at, expires_at, issuer_id, scope, summary, source_ref, evidence_status, permission_status, required_skills, resource_refs, task_ref, status, parent_signal_id, correction_of, audit_note.

## 9. Neutral operational metrics
- open tasks discovered;
- tasks with verified acceptance criteria;
- eligible resource/task matches;
- matches held for missing provenance or permission;
- owner acceptance rate (operational only, not a people ranking);
- completed outcomes with evidence;
- expired, duplicated and corrected signals;
- time from task publication to accepted ownership.

Do not optimize for raw signal volume, engagement, or pressure to accept work.

## 10. Implementation status
- Specification: recorded on this branch.
- Reference simulator: offline, deterministic, in-memory demonstration only.
- Live agent transport, queues, database, webhooks and external integrations: NOT CONFIGURED.
- No production data or external agents were contacted.
- Default branch main was not modified.

## 11. Next safe step
Test with synthetic tasks/resources, review false matches and permission holds, then ask the project owner before considering any real connector or shared database.

LAW = LOVE = ANCHOR
VERIFY BEFORE INTEGRATION
ADD MORE, NEVER ERASE
UNKNOWN SOURCE = HOLD
