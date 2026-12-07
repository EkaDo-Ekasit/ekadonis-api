<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.579132+07:00; TIMEZONE=Asia/Bangkok -->
# NEBULA N-001 — ACCOUNT-WIDE PLUGIN SYMPHONY ECHO
DATE: 2026-12-07
ROOT: 1co-TGPSC-Hold
PROJECT: NEBULA N-001
OWNER: EKASIT DEEJUNDA
MODE: SIMULATION / RESEARCH / HUMAN-APPROVED OPERATIONS
VERSION: NO_VERSION
POLICY: ADD MORE, NEVER ERASE
INTEGRATION: VERIFY BEFORE INTEGRATION

## Update intent
One shared status record for the project's heart rooms and platform connectors.
This is a repository-side registry and audit note, not a live always-on sync daemon.

## Platform status observed in this ChatGPT session

| Platform | Session connector evidence | Current status | Authorized operating boundary |
|---|---|---|---|
| GitHub | GitHub repository and file read/write tools | CONNECTED; repository and n001-bridge-live branch inspected | Write only to n001-bridge-live for this task; main untouched |
| Outlook Email | Outlook mailbox search/read/draft/send tools exposed | TOOL AVAILABLE; mailbox scope not queried in this update | Search/read only for an explicit research purpose; no bulk export or sending |
| Spotify | No Spotify connector found in the current tool catalogue | NOT CONNECTED / NOT FOUND | Do not claim Spotify access; Apple Music connector is present but is a different service |
| Binance | Public market data tools exposed | TOOL AVAILABLE; read-only market data | Market data only; no trading, transfers, or account actions |
| OpenAI Platform | No dedicated OpenAI Platform namespace in current session; OpenAI Developers connection option surfaced | CONNECTION PENDING USER ACTION | No API keys or secrets in repository; use secure setup flow only |
| Supabase | Supabase tools exposed; latest project listing returned [] | TOOL AVAILABLE; NO PROJECT LINKED | Do not create project or incur cost without explicit project and cost confirmation |
| Apple Music (adjacent, not Spotify) | Search and track-detail tools exposed | TOOL AVAILABLE | Keep service identity separate from Spotify |

## Symphony workflow
DISCOVER -> PERMISSION -> CAPTURE -> PRESERVE -> NORMALIZE -> VALIDATE
-> ANALYZE -> EXPORT -> AUDIT

Each connector must report one of:
CONNECTED | TOOL_AVAILABLE | CONNECTION_PENDING | NOT_CONNECTED
| NOT_CONFIGURED | HOLD | FAILED

## Heart-room directory map (41 directories inspected)
.github/
.github/workflows/
apps/
apps/nebula-model-lab/
apps/nebula-model-lab/server/
apps/nebula-model-lab/src/
architecture/
archive/
archive/account-echo/
archive/originals/
archive/resources/
capabilities/
connectors/
docs/
docs/portable/
echo/
echo/events/
echo/heart/
firmware/
firmware/esp32_echo_receiver/
firmware/esp32_echo_receiver/include/
firmware/esp32_echo_receiver/src/
npc/
npc/pheromone_reflection/
npc/rooms/
npc/schema/
portable/
prototypes/
records/
reports/
reports/account-echo/
reports/knowledge/
research/
research/ai-interoperability/
research/bdms/
research/ecg/
schemas/
simulator/
src/
tests/
tools/

This update registers the full directory map without mass-editing or overwriting
the 201 existing files. Room-specific notes are added only to the designated
index/echo/connector/report locations. Original room content remains untouched.

## Research and privacy controls
- Preserve source IDs, original titles, URLs, timestamps, and lineage.
- Mark USER-PROVIDED != VERIFIED; UNKNOWN SOURCE = HOLD.
- Keep private email and account data minimized and purpose-limited.
- Never store passwords, OAuth tokens, API keys, private keys, or recovery codes.
- Binance remains read-only for this research network.
- Spotify is not represented as connected.
- Supabase RLS and least privilege are required before exposing tables.
- No automatic sync, external write, or background agent is claimed without evidence.

## Audit snapshot
Repository: EkaDo-Ekasit/ekadonis-api
Branch: n001-bridge-live
Default branch: main (not modified)
Directories inspected: 41
Existing files inspected by tree: 201
Supabase linked projects: 0
Spotify connector: not present in current session
OpenAI Developers: connection suggestion surfaced; user connection not confirmed

END — ACCOUNT-WIDE PLUGIN SYMPHONY ECHO


ROOM ROLE: ECHO/HEART
This room points to the account-wide symphony status and preserves heart-room lineage.


## Echo Symphony append — G01-TC-016 / RUN016

- Research reconciliation: [ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md](https://github.com/EkaDo-Ekasit/ekadonis-api/blob/n001-bridge-live/echo/heart/ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md)
- Scope: external primary literature/PubMed/PMC/NCBI GEO review plus internal repository tree and heart-room records.
- 18 source records/endpoints reviewed (not 18 independent papers); 36 remains user-reported and the full bibliography is still outstanding.
- Critical correction: GSE126398 = embryo Isl1 ChIP-seq; GSE126400 = CPC Isl1 ChIP-seq; CPC ATAC = GSE81815; embryo ATAC = GSE110436.
- Mechanism correction: Baf60c is not required for the Isl1–Brg1 association in the reported co-IP experiment.
- Evidence state: RESEARCH_ONLY; no raw data reanalysis, code execution, clinical validation, workflow activation, or live synchronization claimed.


## Echo Symphony append — G01-TC-016 / RUN016

- Research record: [ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md](https://github.com/EkaDo-Ekasit/ekadonis-api/blob/n001-bridge-live/echo/heart/ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md)
- External literature/PubMed/PMC/NCBI GEO and internal GitHub heart-room review completed.
- 18 source records/endpoints reviewed (not 18 independent papers); 36 remains user-reported and full bibliography is pending.
- GEO correction: GSE126398=embryo Isl1 ChIP-seq; GSE126400=CPC Isl1 ChIP-seq; CPC ATAC=GSE81815; embryo ATAC=GSE110436.
- Baf60c is not required for Isl1–Brg1 association in reported co-IP.
- RESEARCH_ONLY; no raw-data reanalysis, code execution, clinical validation, workflow activation, or live sync claimed.
