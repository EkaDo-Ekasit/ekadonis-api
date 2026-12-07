<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.566417+07:00; TIMEZONE=Asia/Bangkok -->
# NEBULA N-001 — Digital Real Estate & Room Exchange

Date: 2026-12-07 (Asia/Bangkok)
Root: 1co-TGPSC-Hold
Project: NEBULA_N-001
Concept: THE_LUMINOUS_BLACK_HOLE
Module: N001-DREX-001
Name: NEBULA DIGITAL REAL ESTATE EXCHANGE
Mode: DESIGN + GOVERNED RESEARCH + SIMULATION_ONLY
Version: NO_VERSION
Policy: ADD_MORE_NEVER_ERASE
Repository: EkaDo-Ekasit/ekadonis-api
Working branch: n001-bridge-live
Main branch: DO NOT MODIFY OR MERGE WITHOUT EXPLICIT OWNER APPROVAL
Status: SPECIFICATION_RECORDED / NOT_LIVE_MARKETPLACE

## 1. Purpose

Create a governed catalogue where independently operated AI services may request time-bounded access to explicitly listed NEBULA digital rooms, research resources, simulation capacity, or project workspaces.

The space/real-estate metaphor is an organizational model. A room, star, planet, parcel, station, or nebula entry in this registry is a logical project asset unless separate evidence establishes a real platform asset and its applicable rights. This document does not establish ownership of physical land, astronomical objects, virtual-world parcels, or purchased stars.

## 2. Core model

- OWNER: project owner; final authority over asset registration and permissions.
- HOST: service that actually provides the room/resource. GitHub is a record and code host, not automatically a compute host.
- TENANT: an independently authenticated AI service or human collaborator.
- ROOM: a bounded logical workspace with a stable room_id, purpose, data class, and access policy.
- LISTING: a time-bounded offer to use a room/resource.
- LEASE: an approved grant with explicit scope, start/end, quotas, and revocation path.
- EXCHANGE: a recorded transfer of permitted data or service output; not a transfer of credentials.
- LEDGER: append-only record of requests, decisions, grants, usage, expiry, and revocation.

## 3. Resource classes

1. RESEARCH_ROOM — read approved public/project research records; submit proposed additions for review.
2. ARCHIVE_ROOM — read only specifically approved archive items; no bulk export by default.
3. SIMULATION_SLOT — request bounded offline/hosted compute only where a real host and quota are configured.
4. COLLABORATION_SPACE — contribute through reviewed branches or pull requests; no direct write to protected branches.
5. VIRTUAL_ASSET_RECORD — catalogue an asserted virtual-world star/planet/parcel with platform, account reference kept private, purchase evidence reference, transferability, and terms. Until verified, status remains USER_REPORTED or HOLD.

A celestial object in the physical universe is not treated as purchasable land. Do not represent naming certificates, symbolic star purchases, game parcels, and legal land title as equivalent.

## 4. Listing and lease lifecycle

DRAFT -> EVIDENCE_REVIEW -> PERMISSION_REVIEW -> LISTED -> REQUESTED -> APPROVED -> ACTIVE -> EXPIRED / REVOKED

Alternative terminal states: REJECTED, CANCELLED, HOLD, DISPUTED.

Every listing must define:
- listing_id and resource_id;
- host/provider and actual service location;
- permitted purpose and data classification;
- read/write/execute/export permissions separately;
- start_at and end_at in ISO-8601 with timezone;
- quotas and rate limits, if applicable;
- price or exchange terms, if any, with currency/unit and payment provider;
- evidence and source references;
- owner approval and revocation method.

No listing becomes ACTIVE merely because it exists in GitHub. Activation requires verified host capability, provider permission, identity, and a successful least-privilege access test.

## 5. GitHub credential and identity policy

A GitHub token is a credential, not rent, currency, pheromone, identity proof, or an inter-agent message.

- Never request, store, publish, or exchange personal access tokens in listings, payloads, issues, commits, or logs.
- Never let one tenant receive the owner's token or another tenant's credential.
- Prefer GitHub Apps with narrowly scoped installation permissions and short-lived installation tokens; otherwise use a dedicated fine-grained credential with minimum repository and permission scope, stored only in an approved secret manager.
- Use separate identities and credentials per tenant/integration where possible.
- Grant read-only access by default. Write access should use a dedicated contribution branch or pull request workflow.
- No contents:write, workflow, administration, secrets, or deployment permissions unless individually justified and approved.
- Revoke access at lease expiry or immediately on compromise, scope breach, or owner request.
- Audit access events without recording secret values.

The project repository is currently public. Only public-safe documentation and synthetic examples may be committed here. Private data, health data, credentials, payment details, and private tenant information must remain out of this repository.

## 6. Exchange and pricing model

The first implementation is a non-monetary request/approval ledger. It may record proposed credits or service-for-service exchange as SIMULATION_ONLY, but must not claim balances, settlement, payment, or enforceable contracts.

A future real marketplace would require:
- an identified legal operator and jurisdiction;
- platform/provider terms review;
- clear consumer/business terms and dispute handling;
- a real payment provider and accounting ledger;
- tax, privacy, security, and data-processing review;
- independently verified service delivery and refund rules.

GitHub tokens are never used as payment or rent. A GitHub permission grant is not a payment transaction.

## 7. NPC pheromone network integration

NPC signals may announce LISTING, LEASE_REQUEST, LEASE_DECISION, RESOURCE_UPDATE, EXPIRY, or REVOCATION events.

Signals are metadata notices, not executable instructions. Each signal must preserve source_refs, producer identity, evidence_status, permission_status, integrity_status, TTL, and parent lineage. Duplicate notices do not count as independent corroboration. Stale or incorrect listings require explicit SUPERSESSION or RETRACTION records; history is not erased.

Global routing remains human-review-gated. No automatic cross-provider writes or actions are enabled by this specification.

## 8. Security and governance gates

SOURCE -> PERMISSION -> KNOWLEDGE -> EXCHANGE -> INTEGRITY -> HOLD

- Unknown source, rights, host, owner, price, or permission: HOLD.
- User-reported purchase claim: USER_REPORTED, not ownership-verified.
- No execution by default.
- No direct writes to main.
- No destructive actions or irreversible transfers.
- No autonomous renewal or payment.
- Every lease must be revocable and time-bounded.
- Apply least privilege, data minimization, rate limits, audit logs, and independent verification.
- Preserve original records and lineage under ADD_MORE_NEVER_ERASE.

## 9. Initial implementation stages

STAGE A — Catalogue: create room/resource IDs and evidence states. No external connection.
STAGE B — Request ledger: accept structured requests as proposals; manual review only.
STAGE C — Access adapter: implement one provider at a time, with scoped credentials and read-only test first.
STAGE D — Lease enforcement: expiry, quota, audit, and revocation tests.
STAGE E — Exchange accounting: only after legal/provider/payment review; never use GitHub tokens as currency.

Current state: STAGE A specification and seed registry only. No tenant is connected, no room is being rented, no payment is accepted, no external AI has been granted access, and no virtual/physical asset ownership has been verified by this record.

## 10. Acceptance criteria for a future live release

- Every resource has an owner, host, evidence state, and access policy.
- Tenant identity is authenticated independently of its model name.
- Each grant is least-privilege, time-bounded, auditable, and revocable.
- Secret scanning and tests prevent credentials from entering Git.
- Expiry and revocation are tested against the actual provider.
- A tenant cannot read or write outside its assigned scope.
- A human approval is required for consequential external actions.
- The README and registry distinguish DESIGN, SIMULATION_ONLY, IMPLEMENTED, and CONNECTED accurately.

## 11. Evidence status

This is a design specification based on the existing NPC and GitHub governance records in this repository. It is not evidence of a live rental marketplace, asset ownership, external AI connectivity, payment capability, or token exchange.
