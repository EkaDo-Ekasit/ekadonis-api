# NEBULA N-001 — Mintra Cross-System Plugin Orchestrator
VERSION=NO_VERSION
MODE=SIMULATION_ONLY
STATUS=ARCHITECTURE_ONLY
LIVE_SYNC=NOT_ENABLED
ACCOUNT_WIDE_WRITE=NOT_AUTHORIZED
DEFAULT_BRANCH_WRITE=PROHIBITED
AUTO_MERGE=PROHIBITED
DEPLOYMENT=NOT_AUTHORIZED

## Purpose
Coordinate research and evidence exchange across relevant connected services without assuming that an @mention proves connection, permission, data availability or write authority. GitHub remains the reviewable source-of-record for code and research artifacts. External systems remain independent sources; no persistent synchronization is implied.

## Pipeline
DISCOVER -> AUTHORIZE -> FETCH_MINIMUM -> NORMALIZE -> DEDUPLICATE
-> SOURCE_VERIFY -> ANALYZE -> CROSS_LINK -> HUMAN_REVIEW
-> APPEND_REFERENCE -> VALIDATE -> REPORT

Each record retains source ID, source timestamp, retrieval timestamp, scope,
owner/permission, content hash only when actually computed, evidence class,
uncertainty, reviewer and destination. Unknown values remain UNKNOWN/HOLD.

## Connector responsibility matrix
| Service | Intended role | Current boundary |
|---|---|---|
| GitHub | Repository inventory, source review, branch/PR artifacts, CI evidence | Use per-repository feature branches and Draft PRs; never write default branch or merge automatically |
| Slack | Project discussion search and review coordination | Four joined public channels observed; private channels/DMs excluded; no broadcast fanout |
| Vercel Boards | Work coordination, threads, tasks | Board channels observed: dev, general; reading does not imply deploy permission |
| Gmail / Outlook | Project-scoped email evidence search | No sending, forwarding, deleting or broad personal-mail export |
| Supabase | Database/project discovery and, only after review, schema/data work | Current connected project listing returned zero projects; no DB/schema/auth/key mutation |
| Data | Metrics, evidence analysis, reports and dashboards | No project dataset supplied; saved defaults: Pages reports, HTML dashboards, Regular chart density |
| Binance | Public market data for finance-specific work | Read-only market data; no order, transfer or trade |
| Public Equity Investing | Issuer/market research | Research only; no trade execution |
| Booking.com / Trip.com / Skyscanner / Flight Network | Travel discovery when a trip is requested | No booking, payment or passenger-data action |
| Spotify / Apple Music | Music discovery and playlist workflows when requested | Not evidence sources for biological research; no playlist changes |
| Vercel hosting | Deployment only when separately authorized | No deployment or production change |
| Product Design | UX research, audit, ideation and prototype workflow | Requires ChatGPT Work mode; standard chat does not run this plugin workflow |

## Research routing
For NEBULA biology, prioritize primary papers, curated scientific databases and
traceable source records. Gmail/Outlook, music, travel and financial connectors
are not default biological evidence sources. Do not search unrelated personal
content to fill research gaps. Never copy secrets, tokens, patient data, private
messages, payment identifiers or private attachments into GitHub.

## GitHub rollout state
The installed-repository search currently returned 178 repository identities
across pages 1 and 2 (100 + 78); page 3 returned zero. A separate repository-list
endpoint returned only 100 and is retained as a connector pagination discrepancy.
This is inventory coverage, not a complete source/security/code audit.
The current five-format capsule PR covers seven known canonical rooms in
EkaDo-Ekasit/ekadonis-api only. Do not fan out generic payloads to unreviewed
repositories. Inspect exact repository identity, purpose, default branch,
tree, ownership, security and existing room manifest before proposing a
repository-specific additive branch and Draft PR.

## Discussion surfaces
Slack joined public channels observed: #-ekad, #general, #random,
#n001-anomaly-validation. Vercel board channels observed: dev, general.
GitHub Discussions are disabled in ekadonis-api; Issues/PRs are its available
review surface. These are observed surfaces, not proof every board in every
workspace or repository has been enumerated. No private Slack/DM search and
no public broadcast are authorized by this architecture.

## State and evidence labels
VERIFIED = exact source/file/action read back and matched.
CI_PASS = successful workflow for the exact current commit SHA only.
CI_NOT_RUN = no exact-head workflow run observed.
SYNTHETIC = generated test fixture, never a real observation.
HOLD = source, permission, purpose, scope or validation unresolved.
PENDING = work discovered but not yet inspected.
Do not transfer CI_PASS across commits or infer clinical validity from code tests.

## Governance
ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION
USER_PROVIDED_NOT_VERIFIED
UNKNOWN_SOURCE_HOLD
PDPA_ZERO_STORE
NO_AUTOMATIC_MERGE
NO_DEFAULT_BRANCH_WRITES
NO_SECRETS_OR_PRIVATE_PAYLOAD_EXPORT
NO_EXTERNAL_POST_WITHOUT_REVIEW
NO_DATABASE_MUTATION
NO_TRADE_OR_BOOKING
NO_DEPLOYMENT
NO_LIVE_SYNC
