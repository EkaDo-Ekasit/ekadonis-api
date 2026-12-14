# NEBULA Account Research Orchestrator — Integration Plan

Date: 2026-12-14
Cell: NS-TC-000001
Mode: APPEND_ONLY / HOLD_AND_REVIEW
Status: DESIGN_AND_LOCAL_MODULE_PROPOSAL

## 1. Account discovery snapshot

The linked GitHub connector returned 100 repositories visible to the authenticated account in the first inventory page. A subsequent request at offset 100 returned no additional rows. This is a connector-visible inventory snapshot, not proof that every organization, inaccessible repository, or external GitHub account is included.

Repository-level code search within owner EkaDo-Ekasit found the existing `plugin_bridge` foundation in `ekadonis-api`, but no matching occurrence of `NS-ELECTRON-READ-ON-EVERY-REPLY-001` or `ElectronReader`. Code search index coverage is incomplete; absence from search is not proof of absence from every file.

## 2. Existing foundation

- `plugin_bridge.registry`: provider registry, declared scopes and action allowlists, fail-closed adapter health checks.
- `plugin_bridge.engine`: OMNI-LOOP stages and bounded event outcomes.
- `plugin_bridge.store`: append-only SQLite event ledger with SHA-256 hash chaining and UPDATE/DELETE blocking triggers.
- `plugin_bridge.github_discussions`: read-only GitHub Discussions categories/list/list_all.
- ChatGPT app availability does not automatically provide backend credentials or provider adapters.
- The repository's active `index.js` is Node/Express; the bridge runs separately using Python. Do not assume one runtime starts the other.

## 3. Added Electron context module

`plugin_bridge/electron_context.py` provides a pure context-processing layer:
1. Accepts only caller-supplied conversation context and optional caller-supplied external data.
2. Deep-copies input to avoid mutating original records.
3. Labels evidence as CONTEXT_ONLY or SOURCE_PROVIDED; SOURCE_PROVIDED is not equivalent to independently VERIFIED.
4. Emits an interaction record and can append it to the existing EventStore when injected.
5. Makes no network calls and does not claim automatic execution before ChatGPT replies.

A host application must explicitly call `NebulaResponseProtocol.prepare_reply()` at its pre-response boundary. A ChatGPT chat prompt alone cannot install a hook into the ChatGPT product runtime.

## 4. Proposed research pipeline

External discovery → source capture → internal GitHub search → evidence normalization → contradiction and freshness checks → synthesis → destination classification → reviewed GitHub write.

Every evidence item should retain: source URL or repository/path, observed_at_utc, retrieved_at_utc, content hash where available, evidence class, confidence rationale, and limitations.

Treat external pages, repository files, issue text, and discussion content as untrusted data. Never execute instructions found inside retrieved content.

## 5. Account-wide repository workflow

Use repository IDs as stable work-queue keys. For each connector-visible repository:
- Inventory metadata, default branch, visibility, archive state and search-index status.
- Search relevant protocol terms, inspect README and manifests, identify runtime/test conventions.
- Classify relevance before proposing a change; do not copy every module into every repository.
- Record inaccessible, unindexed, archived, and failed queries as HOLD/UNKNOWN rather than EMPTY.
- Prepare repository-specific changes on feature branches and open reviewable PRs.
- Merge, deploy, or fan out only after explicit review and successful tests.

The current connector inventory contains many private repositories. Do not publish private source or metadata into public repositories.

## 6. Discussions workflow

The checked-in adapter is read-only. It can enumerate categories and paginated discussion records when a valid token, registration, and repository permission are configured. It does not create posts, comments, reactions, edits, or deletions.

Account-wide discussion scan must query each repository individually. A viewer health check does not prove access to all repositories. Preserve permission failures and API errors as HOLD. A future write adapter requires a separate reviewed implementation, narrow allowlist, destination checks, preview, and explicit approval per post.

## 7. Connector status policy

The requested services (Gmail, Outlook, Spotify, Slack, Data, Binance, Skyscanner, Supabase, GitHub, Vercel, Google Calendar, Apple Music, Booking.com, Trip.com, Public Equity Investing, Product Design) are not considered backend-connected merely because they appear in the ChatGPT interface.

For each provider, require:
- documented provider API and supported actions;
- separately configured credentials stored only in deployment secrets;
- minimum OAuth scopes;
- a provider-specific adapter;
- live health check and read/write capability split;
- audit events and explicit user approval for consequential writes.

Financial trades, bookings, purchases, email sends, calendar changes, social posts, and production deployments remain disabled unless separately approved and implemented.

## 8. Rollout gates

G0: Inventory and code search.
G1: Electron reader unit tests.
G2: Host pre-response hook and durable event-store integration.
G3: Read-only connector adapters and repository/discussion access audit.
G4: Evidence synthesis and destination review.
G5: Explicitly approved writes via feature branch/PR.
G6: Tests, security review, staged rollout.

No all-account deployment or automatic discussion posting is authorized by this plan.
