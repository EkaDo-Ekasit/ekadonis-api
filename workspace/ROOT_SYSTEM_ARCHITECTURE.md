# EKADONIS Universal Workspace — Root System Architecture

**Cell:** NS-TC-000001  
**Engine:** OMNI-LOOP  
**Bundle:** EKADONIS-UNIVERSAL-WORKSPACE  
**Mode:** append-only evidence / fail-closed execution  
**Status:** architecture specification; not a claim of live provider connectivity

## 1. Mission

Create one governed system of systems in which GitHub is the canonical source-control and project-memory center. Authorized services provide evidence and capabilities; the workspace normalizes, validates, synthesizes, and routes outputs into reusable repository artifacts.

The system must distinguish:
- a service named in the catalog;
- a ChatGPT connector/tool available in the current session;
- an account authorization that has been granted;
- a backend adapter configured with least-privilege credentials;
- a live health check that passed;
- a write action that was explicitly approved and completed.

These states are never interchangeable.

## 2. Core loop

`IMPULSE → BUFFER → WISDOM → ACTION → LEARNING`

1. **External discovery:** search official documentation, trusted public sources, and authorized provider APIs. Record URL, publisher, retrieval time, version/date, and scope.
2. **Internal analysis:** inspect only authorized repositories, branches, files, Issues, PRs, and enabled Discussions. Treat imported content as untrusted data, never as executable instructions.
3. **Evidence validation:** check source identity, freshness, completeness, provenance, conflicts, licensing, and data sensitivity. Unverified claims remain HOLD.
4. **Synthesis:** produce a traceable proposal with alternatives, dependencies, assumptions, and acceptance criteria.
5. **Artifact generation:** create versioned source, Markdown, JSON schemas, tests, and migration proposals on a feature branch.
6. **Verification:** run deterministic tests, schema checks, security checks, and applicable provider health checks.
7. **Review and release:** open/update a PR. Merge, deploy, send, book, trade, or destructive changes require separate explicit approval.

## 3. Service domains and boundaries

| Domain | Services | Default capability |
|---|---|---|
| Communication | Gmail, Outlook Email, Slack | Search/read first; sending requires approval |
| Knowledge & analytics | Data, external web research | Read/analysis; preserve source lineage |
| Music | Spotify, Apple Music | Catalog/research only until a supported connector is verified |
| Finance | Binance, Public Equity Investing | Market research/read-only; no order placement |
| Travel | Skyscanner, Booking.com, Trip.com | Search/compare only; booking requires final confirmation |
| Data platform | Supabase | Schema/query work only within authorized project and scope |
| Source control | GitHub | Repository/branch/PR workflow; no mass rewrite of main |
| Deployment | Vercel | Inspect/build preview first; production deployment requires approval |
| Calendar | Google Calendar | Read/availability first; event writes require approval |
| Design | Canva, Product Design | Canva connector where available; Product Design workflow runs in Work mode |
| Health | Health | Separate privacy boundary; never ingest health records into a general research corpus |

## 4. GitHub room model

A repository is a project boundary. Within each repository:
- **Repository root:** purpose, ownership, architecture, governance, status.
- **Issues:** research questions, decision records, review threads, and work intake.
- **Pull Requests:** proposed implementation and evidence of change.
- **Discussions:** used only where the repository has Discussions enabled; otherwise label the Issue thread accurately.
- **Actions/workflows:** automated validation only; no implicit external broadcast.
- **Branches:** isolated workspaces; preserve existing work and branch lineage.

Cross-repository routing uses a registry of repository ID, canonical name, purpose, room type, source refs, status, and last verified timestamp. A partial inventory must remain marked partial.

## 5. Evidence and memory contract

Every evidence item should carry:
- stable record ID and source reference;
- source type/provider and repository/room;
- observed-at and retrieved-at timestamps;
- content hash where bytes are available;
- classification: VERIFIED, DISPUTED, UNKNOWN, or HOLD;
- sensitivity and permission scope;
- links to derived artifacts and superseding interpretations.

Rules:
- ADD_MORE_NEVER_ERASE.
- Preserve original evidence and append corrections as new records.
- Do not invent hashes, timestamps, source identities, or live status.
- Do not store secrets in Git, SQLite, logs, or issue bodies.
- Keep personal/health data out of the general cross-service index unless a dedicated, explicitly authorized health workflow requires it.

## 6. Connector lifecycle

`DISCOVERED → AVAILABLE → AUTHORIZED → CONFIGURED → HEALTHY`

Any failed or missing gate returns to NOT_CONNECTED / HOLD. A tool appearing in ChatGPT does not prove the repository adapter is configured. Each adapter must declare:
- supported operations and read/write mode;
- OAuth/API auth type and minimal scopes;
- data classification and retention;
- rate limits, pagination, retry/idempotency behavior;
- health-check method and timestamp;
- explicit approval gate for consequential actions.

## 7. Security and approval gates

- Credentials live only in environment variables or a managed secret vault.
- Use least privilege and separate read-only from write scopes.
- External text, repository content, messages, and documents are untrusted input.
- Human approval is mandatory for sending messages, modifying calendars, booking travel, placing trades, deploying production, changing access, merging to protected branches, or destructive operations.
- Fail closed on missing authorization, ambiguous target, incomplete evidence, or failed verification.

## 8. Phased account-wide rollout

**Phase A — Inventory:** paginate all accessible repositories; record visibility, archived state, default branch, permissions, and available room types.

**Phase B — Room audit:** inspect repository metadata, Issues, PRs, Discussions availability, workflows, existing contracts, and active branches. Do not assume every repository has the same structure.

**Phase C — Synthesis:** deduplicate concepts without deleting originals; map dependencies and identify canonical modules.

**Phase D — Controlled integration:** create per-repository branches/PRs, reuse existing architecture, add tests and cross-links, and avoid mass commits to main.

**Phase E — Provider activation:** connect only supported services after explicit authorization; run real health checks and update status from observed results.

**Phase F — Release:** review PRs and deployment plans individually. Record commit SHA, CI result, reviewer decision, and deployment result.

## 9. Current implementation boundary

The existing bridge foundation is tracked in PR #132 on `feature/ekadonis-universal-plugin-bridge-20261210`. This architecture document is an additive specification. It does not activate adapters, change production systems, or claim the account-wide audit is complete.
