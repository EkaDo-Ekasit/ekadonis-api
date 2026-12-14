# 1981 Soul & Sold — NEBULA Research & Integration Record

- Record ID: NS-NEBULA-RESEARCH-1981-SOUL-SOLD-0001
- Created: 2026-12-14
- Project: NEBULA / NS-TC-000001
- Research subject: 1981 Soul & Sold, Ramkhamhaeng Soi 15, Bangkok, Thailand
- Mode: RESEARCH_AND_DESIGN_ONLY
- Evidence policy: NO_FABRICATED_DATA
- Storage policy: ADDITIVE / APPEND_ONLY
- Execution policy: READ_ONLY; no external writes or deployment
- Status: INITIAL_RESEARCH_COMPLETE / IMPLEMENTATION_PENDING_REVIEW

## 1. Entity resolution

The phrase "1981 soul รามคำแหง" resolves to **1981 Soul & Sold**, a lifestyle, vintage-retail and cultural community at 49 Ramkhamhaeng Road, Soi 15, Bangkok, on the former The Mall Ramkhamhaeng site. Public descriptions position it around "Newstalgia": combining analogue-era cultural references with contemporary creative activity.

This is a cultural/retail venue, not evidence of 1,981 individual souls, people, biological entities, or a spiritual dataset. Do not reinterpret the name as a count or identity registry without new evidence.

## 2. Evidence register

### VERIFIED_FROM_PUBLIC_REPORTING
- The project is located at Ramkhamhaeng Soi 15, Bangkok.
- Its stated scope includes vintage fashion, music, art, collectibles, food, creative businesses and community/event space.
- Public reporting describes a multi-floor concept and a live/event hall.
- The concept is described as "Newstalgia", connecting nostalgia/analogue culture with contemporary lifestyle and creative community.

### SOURCE_DETAILS_TO_RECHECK_BEFORE_COMMERCIAL_DECISIONS
- Store counts, tenant counts, floor areas, investment totals, attendance, sales, occupancy, event schedules and opening hours vary by publication or may change. Treat these as time-sensitive and do not use them as current facts without direct confirmation.
- No verified partnership, sponsorship, tenancy, data-sharing agreement, API access, or authorization from The Mall Group / 1981 Soul & Sold is established by this research record.
- No private customer, employee, vendor, or visitor data was collected.

## 3. Research sources

1. Nation Thailand, "1981 Soul & Sold Opens on Ramkhamhaeng Soi 15" — https://www.nationthailand.com/pr-news/pr-news/40068202
2. Thairath, "Discovering 1981 Soul & Sold" — https://en.thairath.co.th/lifestyle/life/2943808
3. Ananda / Urban Addict, "1981 Soul & Sold จากตึกเก่ารามคำแหง สู่พิกัดใหม่ของคนรักวินเทจ" — https://www.ananda.co.th/blog/urban-addict/urban-guide/1981-soul-sold/
4. Workpoint News video introduction — https://www.youtube.com/watch?v=3sy-vSLWdtI

## 4. Internal GitHub inspection

Repository inspected: `EkaDo-Ekasit/ekadonis-api` (default branch `main`).

Relevant existing structure observed:
- `NEBULA/` and `NS-TC-000001/` project directories.
- `plugin_bridge/` contains a provider registry, permission gate, event store, and GitHub Discussions adapter.
- `plugin_bridge/github_discussions.py` is explicitly READ-ONLY and supports listing categories/discussions only.
- `plugin_bridge/README.md` states that ChatGPT-connected apps are not automatically callable by the backend; each provider requires its own adapter, credentials, scopes and health check.
- `NEBULA/RUN096_INTEGRATION_MAP.json` marks account-wide inventory incomplete and external connectors not configured by that run.
- `ACCOUNT_INTEGRATION/PROJECT_AUDIT.md` records unresolved runtime mismatch and unverified CI for the audited snapshot.

No evidence from the inspected files establishes a live 1981 Soul & Sold integration or permission to post to its channels. A GitHub account-wide audit is not complete.

## 5. Proposed NEBULA research pipeline

1. CONTEXT_READ — load project context and prior evidence without mutating source records.
2. EXTERNAL_DISCOVERY — collect public sources with URL, publisher, publication date, retrieval timestamp and topic tags.
3. INTERNAL_RETRIEVAL — search authorized repositories, issues and discussions; distinguish inaccessible from empty.
4. EVIDENCE_NORMALIZATION — preserve source text/reference, normalize entities and dates, deduplicate by canonical URL/content hash.
5. CLAIM_REVIEW — label each claim VERIFIED, REPORTED, INFERRED, SIMULATED, CONFLICTED or UNVERIFIED.
6. SYNTHESIS — create research summaries, product/design hypotheses and implementation proposals with traceable citations.
7. VALIDATION — schema checks, source checks, privacy review, dependency/security review and tests.
8. HUMAN_APPROVAL — require explicit owner review before posting, merging, deploying, contacting providers, purchasing, booking or trading.
9. APPEND_ONLY_PUBLISH — add new files or reviewed pull requests; preserve original files and record commit/PR references.

## 6. Product Design hypotheses (not established facts)

- A public-facing cultural directory organized by fashion, music/media, analogue technology, art/craft, collectibles, lifestyle services, food and community events.
- A provenance-aware event and shop index with official-source links and last-checked timestamps.
- A creator/vendor submission workflow that requires consent and moderation.
- A research dashboard that separates verified public facts from editorial interpretation and community submissions.

These are design hypotheses only. They do not imply endorsement or affiliation by the venue.

## 7. Connector and permission matrix

| System | Proposed use | Current evidence/status |
|---|---|---|
| GitHub | Source repository, issues, PRs, reviewed research artifacts | Connected account inspected; account-wide audit incomplete |
| GitHub Discussions | Read authorized categories/discussions; write only after a separately reviewed adapter and approval | Existing adapter is read-only |
| Gmail / Outlook | Search only explicitly relevant correspondence after connector authorization | Not inspected for this research |
| Slack | Search only authorized relevant workspace content | Not inspected for this research |
| Data | Analyze supplied/authorized datasets | No venue dataset supplied |
| Supabase | Optional structured evidence store | No venue database or credentials established |
| Vercel | Preview deployment after review | No deployment performed |
| Spotify / Apple Music | Public artist/playlist metadata only if permitted by provider terms | No integration performed |
| Booking.com / Trip.com / Skyscanner | Travel research only when a travel task is requested | Not needed for venue entity resolution |
| Binance / Public Equity Investing | Not relevant to this venue research | No financial action |

## 8. Safety, privacy and operational limits

- Never scrape private accounts, bypass access controls, harvest personal data, or infer consent.
- Do not store tokens, OAuth credentials, passwords, or private customer records in Git.
- Do not claim that MINTRA or another agent has autonomous access to all connected apps.
- Do not treat a plugin appearing in a ChatGPT account as backend credentials or an active adapter.
- Do not write to every repository indiscriminately. Select repositories by functional relevance and preserve unrelated projects.
- No external messages, discussion posts, purchases, bookings, trades, production deployments or merges are authorized by this research record.
- The supplied Electron Reader is a context-recording design; it does not itself connect to NOAA or any provider and does not automatically execute before every ChatGPT response.

## 9. Next review gates

- Confirm target repository and branch for any executable implementation.
- Review the existing plugin bridge and resolve its documented runtime mismatch separately.
- Implement provider-specific read adapters only for sources the owner authorizes.
- Add tests for source provenance, append-only behavior, duplicate detection, access-denied handling and simulated-vs-real labeling.
- Inspect GitHub Discussions availability per repository; do not interpret an access error as zero discussions.
- Open a pull request for review before merging or deployment.

**Current outcome:** public entity resolved; initial public research recorded; relevant GitHub architecture inspected; no venue affiliation or live external connector established; no production changes performed.
