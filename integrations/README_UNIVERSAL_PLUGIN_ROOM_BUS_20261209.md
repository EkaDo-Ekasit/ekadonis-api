# N001 Universal Plugin ↔ Room Bus

**Date:** 2026-12-09  
**Mode:** SIMULATION_ONLY  
**Version:** NO_VERSION  
**Rule:** ADD_MORE_NEVER_ERASE  
**Status:** Integration blueprint committed to a feature branch; provider actions are not globally enabled.

## Purpose

Create a common, auditable adapter contract for the 19 registered provider IDs and the six currently defined Human Mito/Organ/Cell-Time Atlas rooms. This is a routing and governance blueprint, not a claim that every third-party account has been connected to GitHub or that every repository has been changed.

## Architecture

`room_event → policy/scope gate → provider adapter → external read or explicitly approved write → normalized result → provenance/audit → subscribed rooms`

- Default operation is read-only.
- Write actions are deny-by-default.
- Email is draft-first. Sending, Slack posting, calendar changes, bookings/purchases, financial actions, Supabase mutations, deployments and secret changes require explicit action-level approval.
- Only minimum necessary data and source references should enter GitHub. Do not mirror full private mailboxes, health records, financial account data, travel documents or personal messages into repositories.
- Never commit OAuth tokens, API keys, passwords, signing keys or private credentials.
- A ChatGPT connector is not the same as a server-side OAuth app, webhook, GitHub App or production integration. Those require separate provider-side setup.

## Provider registry

See `UNIVERSAL_PLUGIN_ROOM_BUS.json` for all 17 provider adapter contracts, observed connection/permission status, read/write capability class, risk and approval gate.

## Room routing

The six current Atlas rooms subscribe only to relevant topic domains. No indiscriminate all-to-all replication is enabled. Future rooms can register by appending a room ID, owner, topic list, data classification, source policy, retention rule and approved provider adapters.

## Observed connection-state caveats

Permission inspection showed recorded OAuth scopes for Gmail, Outlook, Spotify, Slack, Supabase, Google Calendar and Vercel. GitHub tools are available, but the permission probe returned no scopes. Binance, Skyscanner, Flight Network, Booking.com, Trip.com and Apple Music have relevant connector tools or app entries, but the permission probe did not provide a scope list. Data and Product Design appear in plugin catalog/skill discovery but permission inspection returned a not-installed/conflicting result. Public Equity Investing skill workflows are available, but no matching app connection was confirmed.

These statuses are deliberately conservative. A listed tool, catalog result or OAuth grant does not prove every action is authorized or operational.

## GitHub account coverage

Paginated GitHub repository search reconciles the account inventory at 176 unique repositories (170 private, 6 public, 0 archived; pages 100 / 76 / 0). An earlier list-endpoint call returned only 100 and offset 100 returned zero; this is preserved as an endpoint pagination limitation, not the account total. This pilot changes only this repository on a feature branch; the other 175 repositories remain pending exact-ID reconciliation, room mapping, permission review and per-repository validation. No mass fanout is performed.

## Governance

`SIMULATION_ONLY / NO_VERSION / ADD_MORE_NEVER_ERASE / VERIFY_BEFORE_INTEGRATION`.

No provider OAuth settings were changed, no messages were sent, no reservations/purchases or financial transactions were made, no Supabase schema or secrets were changed, no deployment occurred, and no PR was merged.


## User authorization: all rooms

On 2026-12-09 the user authorized all rooms to use all 17 registered provider adapters for external discovery/search, authorized reads, internal analysis, source-cited synthesis and approved knowledge routing. The JSON registry now grants this policy to every one of the six currently registered rooms and defines inheritance for future rooms.

This authorization does **not** expand provider OAuth scopes or override provider permissions. The connected account can only perform operations its existing connection allows. Writes remain approval-gated: sending messages, posting externally, calendar changes, travel bookings/payments, trades, production database mutations, secret access/export, deployments/promotions and OAuth/account setting changes require separate action-specific authorization.

Account-wide rollout is defined but not yet installed in every repository. Paginated GitHub repository search confirms 176 repositories; this change updates only `EkaDo-Ekasit/ekadonis-api`. The remaining 175 require exact-ID reconciliation, room inventory and per-repository adoption/validation. Unknown rooms are not assumed to exist or silently modified.


## Account-wide inventory reconciliation — 2026-12-09

The account total is 176 unique repositories (170 private, 6 public, 0 archived), confirmed by paginated repository search (100 + 76). The earlier 100-only listing is an endpoint limitation. Only `ekadonis-api` contains this Room Bus policy at present; 175 repositories remain pending individual review and adoption. See `GITHUB_ACCOUNT_REPOSITORY_INVENTORY_20261209.json` and Update-Hub Draft PR #25 for the L1–L4 audit context.


## Account audit depth — 2026-12-09

- **L1:** 176 repository identities reconciled (170 private, 6 public).
- **L2:** prior root-tree snapshot covers 176 repositories with zero listing failures; 173 were README-only and 3 had multiple root entries. Current targeted refresh records 30 repositories, including 26 generic AI Studio README cases.
- **L3:** content-level review remains targeted to 8 repositories; 15 prior findings (11 high, 4 medium) plus 2 additional high findings concerning duplicate/unregistered room directories and workflow permission/tag-pinning controls.
- **L4:** not ready for account-wide promotion; runtime/deployment and Drive app paths remain HOLD.

The corrected repository identity crosswalk contains 172 unique IDs in numbered batches plus 4 separately tracked core repositories = 176. This is not equivalent to 176 full source-code audits. Room Bus policy adoption remains 1 repository; 175 remain pending.


## Umbilical Cord — cross-room connective layer (2026-12-10)

The additive transport/routing specification is in [UMBILICAL_CORD_ARCHITECTURE_20261210.md](./UMBILICAL_CORD_ARCHITECTURE_20261210.md). It extends this canonical Room Bus; it does not create a second provider registry.

The cord defines a minimal event envelope, source provenance, room/topic subscriptions, sensitivity gates, idempotent delivery, replay/retry/dead-letter handling, loop prevention, and per-repository adoption. It also distinguishes Issues from native Discussions and requires a verified GraphQL Discussions capability before using the latter.

External design references:
- GitHub webhook signature validation: https://docs.github.com/en/webhooks/using-webhooks/validating-webhook-deliveries
- GitHub webhook best practices: https://docs.github.com/en/webhooks/using-webhooks/best-practices-for-using-webhooks
- GitHub Discussions GraphQL: https://docs.github.com/en/graphql/guides/using-the-graphql-api-for-discussions
- Supabase Database Webhooks: https://supabase.com/docs/guides/database/webhooks
- Supabase security guidance: https://supabase.com/docs/guides/security/product-security

This is an architecture artifact only. No webhook, new provider connection, Supabase project, or Vercel deployment was activated. The existing account-wide authorization and PR #102 review boundary remain in force.


## Account-wide connector reconciliation (2026-12-10)

See [ACCOUNT_WIDE_CONNECTOR_RECONCILIATION_20261210.md](./ACCOUNT_WIDE_CONNECTOR_RECONCILIATION_20261210.md) for the latest session-observed connector surface, historical repository-count reconciliation, known room coverage, Issues-versus-Discussions boundary, and staged account-wide rollout gates. This is an append-only observation, not proof of live synchronization or full account-wide adoption.


## Provider registry addendum — Canva and Health (2026-12-10)

The machine-readable registry now includes Canva and Health as appended provider IDs. Canva is included in the eligible general room provider list, subject to actual connector capability and workspace authorization. Health is registered separately as a restricted user-directed lane and is intentionally excluded from general room grants. No Health records were queried for this integration task, and no identifiable Health data may be copied into GitHub or general rooms.

See [PROVIDER_REGISTRY_ADDENDUM_CANVA_HEALTH_20261210.md](./PROVIDER_REGISTRY_ADDENDUM_CANVA_HEALTH_20261210.md). This is a feature-branch registry update only; no new provider OAuth scopes, server-side adapters, webhooks, or live synchronization were activated.
