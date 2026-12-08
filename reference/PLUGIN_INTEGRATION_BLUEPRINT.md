# N001 Provider Integration and Cross-Room Intake Blueprint

Date: 2026-12-08
Mode: SIMULATION_ONLY
Version: NO_VERSION
Rule: ADD_MORE_NEVER_ERASE
Branch: n001-bridge-live

## Goal
Provide one append-only intake and evidence workflow for all six Human–Cell–Time rooms and the GitHub discussion board. This repository commit creates the registry and integration contract; it does not provision missing external projects or authorize access to private account data.

## Data flow
1. **Internal discovery** — inspect existing repository files, room indexes, source manifests, prior evidence and open GitHub issues.
2. **External discovery** — use only provider tools actually available and public/authorized sources relevant to the research request.
3. **Permission gate** — default to read-only. Ask before sending messages, publishing content, creating calendar events, trading, booking, deploying, or changing external records.
4. **Source validation** — record origin, version/date, scope, method, limitations and reproducible identifiers.
5. **Normalization** — create a derivative record without changing the original.
6. **Evidence grading** — use VERIFIED / SUPPORTED_BUT_NOT_VERIFIED / USER_PROVIDED / DISPUTED / UNKNOWN_HOLD / NOT_RUN.
7. **Cross-room append** — add structural links to each relevant room; state why the link exists and do not imply causality.
8. **GitHub receipt** — append a discussion-board issue/comment and link the exact commit and files.

## Provider state
See `reference/PLUGIN_INTEGRATION_REGISTRY.json` for the authoritative machine-readable inventory.

| Provider | Current state | Scope |
|---|---|---|
| GitHub | Connected tool available | Repository, Actions, issues |
| Gmail | Connected tool available | Search/read/draft; send only on instruction |
| Outlook Email | Connected tool available | Search/read/draft; send only on instruction |
| Slack | Connected tool available | Search accessible workspace content |
| Google Calendar | Connected tool available | Search/availability; no event edits by default |
| Binance | Connected read-only tools | Public market data; no trading |
| Skyscanner | Connected tool available | Flight comparison; no booking |
| Flight Network | Connected tool available | Flight comparison; no booking |
| Data | Connected tool available | Dataset analysis and validation |
| Apple Music | Tool namespace available; service skeleton | Capability discovery only |
| Spotify | No matching action surfaced in current tool catalog | Reserved adapter; connection not verified |
| Supabase | Tools available; no connected project found | Scaffold only; no database provisioned |
| Vercel | Tools available; no project matching `ekadonis` found | Scaffold only; no deployment created |

## Supabase: scaffold-only plan
When a project is connected and explicitly selected:
- create migrations through the Supabase CLI workflow;
- use private schemas for internal evidence metadata;
- enable RLS on every exposed table;
- define least-privilege policies before granting API access;
- never put service-role/secret keys in Git or client code;
- verify schema and policies with a test query and security advisors.
Until then, do not fabricate a project ref, URL, schema deployment, or successful database write.

## Vercel: scaffold-only plan
When a project is connected and explicitly selected:
- link the repository and the intended branch only;
- configure build/output settings after inspecting the project;
- use encrypted environment variables through the Vercel project settings;
- deploy preview first, verify build and runtime logs, then request approval before production promotion.
Until then, no deployment URL or deployment status is claimed.

## GitHub discussion board
Use the issue linked from the integration registry as the shared discussion board. Each research intake should include:
- question and scope;
- internal files checked;
- external sources consulted;
- provider(s) used and permissions;
- evidence state and unresolved unknowns;
- target rooms and cross-links;
- reproducible next action.

## Safety and preservation
- `USER_PROVIDED != VERIFIED`
- `UNKNOWN_SOURCE = HOLD`
- `ADD_MORE_NEVER_ERASE`
- preserve original source and lineage; derivatives are separate;
- no automatic email, Slack, calendar, trading, booking, purchase or deployment actions;
- no credentials or private personal account payloads in repository;
- a cross-link is structural, not proof of mechanism or causation.

## Current execution boundary
This commit records the integration architecture and provider availability. It does not read private mailboxes, Slack messages, calendars, financial accounts or flight itineraries. It does not connect Spotify, create Supabase infrastructure, or deploy Vercel.
