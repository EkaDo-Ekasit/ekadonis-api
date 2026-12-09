# NEBULA Discovery & Synthesis — v1

Status: IMPLEMENTED (source files) / NOT YET CI-VERIFIED
Mode: READ_ONLY_DISCOVERY
Canonical repository: EkaDo-Ekasit/ekadonis-api
Base working branch: n001-bridge-live
Implementation branch: n001-discovery-synthesis-v1-20261209
Version policy: NO_VERSION for project canon; this component label is a workflow identifier only.
Policy: ADD_MORE_NEVER_ERASE

## 1. Purpose

Provide a repeatable, inspectable intake pipeline for discovering repository
rooms, recording source provenance, and preparing evidence-bounded synthesis.
The first implementation is deliberately read-only and repository-scoped.

Pipeline:

SOURCE -> PERMISSION -> DISCOVERY -> KNOWLEDGE -> SYNTHESIS -> INTEGRITY -> HOLD

## 2. Implemented in this branch

- `tools/nebula_discovery.py`: inventories directory-based rooms in the checked
  out repository and validates a supplied source register.
- `tests/test_nebula_discovery.py`: deterministic tests for room inventory,
  exclusions, provenance validation and evidence labels.
- `schemas/nebula-source-register.schema.json`: source-register data contract.
- `.github/workflows/nebula-discovery.yml`: manual and pull-request workflow;
  generates a JSON inventory artifact without external writes or credentials.

The scanner inventories paths and file counts. It does not read document
contents, execute project code, index secrets, or transmit repository content.
It excludes common generated/dependency directories.

## 3. Scope and connector matrix (observed 2026-12-09)

| Service | Current evidence | Pipeline status |
|---|---|---|
| GitHub | Connected; current repository readable/writable through authorized app | IMPLEMENTED only for checked-out repository |
| Gmail | Search action available; targeted search performed in this task | CONNECTOR_AVAILABLE; no sync/write |
| Outlook Email | Search action available; targeted search performed | CONNECTOR_AVAILABLE; no sync/write |
| Slack | Search action available; targeted board search performed | CONNECTOR_AVAILABLE; no sync/write |
| Google Calendar | Search action available; targeted search performed | CONNECTOR_AVAILABLE; no sync/write |
| Vercel Board | Board identity and channels readable; targeted search performed | CONNECTOR_AVAILABLE; no sync/write |
| Supabase | One organization visible; zero projects returned | NOT_CONFIGURED_FOR_PROJECT_DATA |
| Spotify | No Spotify action exposed in this session | NOT_AVAILABLE_IN_SESSION |
| Binance | Public market-data tools exposed | NOT_CONNECTED_TO_RESEARCH_PIPELINE |
| Skyscanner / Flight Network | Flight search tools exposed | NOT_CONNECTED_TO_RESEARCH_PIPELINE |
| Data | Data-analysis tools exposed | ANALYSIS_TOOL_AVAILABLE; no persistent sync |

This is a capability snapshot, not a claim that every service is continuously
connected. No OAuth scopes, API keys, webhooks, service tokens, or third-party
writes are configured by this component.

## 4. Account-wide discovery boundary

A GitHub Actions `GITHUB_TOKEN` with `contents: read` in this workflow is
scoped to this repository. It cannot be treated as permission to enumerate
every private repository in the account. Account-wide discovery requires a
separately configured GitHub App installation or fine-grained token with
explicit read-only repository selection and approved permissions.

Do not add a personal access token, OAuth secret, or third-party credential to
the public repository. Use repository/environment secrets only after a
separate security review and explicit scope selection. Until then, other
repositories are NOT_QUERIED by this workflow.

Likewise, the connected Gmail, Outlook, Slack, Calendar and Vercel search
actions are interactive tools; this workflow does not silently synchronize
their contents into GitHub. Private messages, health records, personal
relationships, credentials and financial account data must not be copied to
this public repository.

## 5. Evidence classes

- SOURCE_VERIFIED: a primary or authoritative source was independently checked.
- GITHUB_OBSERVED: a file/path/branch was directly inspected in a named repo.
- USER_REPORTED: supplied by the owner; not independently proven.
- INFERRED: a reasoned interpretation; must identify its basis.
- NOT_FOUND_IN_SCOPE: search returned no result in a stated scope.
- NOT_QUERIED: the relevant system or collection was not searched.
- HOLD: source, permission, privacy, or integrity is unresolved.

A source-register entry is not automatically verified merely because it has a
URL. The validator checks structure and provenance fields only; it does not
fetch or authenticate external content.

## 6. Execution

Run locally:

```bash
python tools/nebula_discovery.py --root . --output reports/nebula/room-inventory.json
python -m unittest tests.test_nebula_discovery -v
```

Run in GitHub Actions:
- Open Actions -> "NEBULA Discovery (read-only)" -> Run workflow.
- Pull requests touching the scanner, schema, tests, or workflow also run it.
- Download artifact `nebula-discovery-report`.

The workflow does not run on a schedule and does not post messages or mutate
source records. This avoids creating an unreviewed background agent.

## 7. Next integration gates

1. Add an approved GitHub App for account-wide repository metadata/content
   read access; test against a selected allowlist before widening scope.
2. Add per-provider read-only connectors through a separate adapter interface.
   Each adapter must publish supported scopes, freshness, pagination, limits,
   and provenance; unsupported services remain NOT_CONNECTED / HOLD.
3. Store source metadata and hashes only when actually computed; never copy
   sensitive payloads into this public repository.
4. Generate synthesis artifacts only from cited source records and preserve
   conflicting claims as separate evidence.
5. Add write-back only through a reviewed branch and pull request. No automatic
   merge, deployment, financial action, email, post, or device command.

## 8. Security invariants

- READ_ONLY_DISCOVERY by default.
- Least privilege; no secrets in source files or artifacts.
- No outbound network fetch in the inventory scanner.
- No document-content extraction in the first implementation.
- No public export of private or sensitive content.
- No writes to `main`.
- No claim of continuous operation from a workflow definition alone.
- ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION.

## External research record

- [Official GitHub platform research synthesis](../research/platform/github/NEBULA_GITHUB_PLATFORM_RESEARCH_2026-12-09.md).
- [Machine-readable official source register](../research/platform/github/NEBULA_GITHUB_PLATFORM_SOURCES_2026-12-09.json). The validator checks structure only; it does not fetch URLs.

- [Observed connector capability register](../integrations/connector-capability-register.json) — machine-readable session capability snapshot and integration boundaries.
