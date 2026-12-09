<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.665941+07:00; TIMEZONE=Asia/Bangkok -->
# BDMS Research Data

This archive is the facility-level public-source research layer for the BDMS Heart Network Observatory.

## Files and rooms
- `source_registry.json` — original source entry points for BDMS public research.
- `heart_centers.json` — facility-level heart-center registry.
- `heart_snapshots.jsonl` — append-only baseline and subsequent facility snapshots.
- `heart_changes.jsonl` — append-only material facility-level changes.
- `heart_snapshot.schema.json` — schema for new facility-level snapshots.
- `../npc/rooms/bdms-heart-observatory-room.json` — room labels, responsibilities and connection boundaries.
- `observations.csv` and `change_log.csv` — legacy physician-schedule research ledgers; do not confuse them with the facility-level heart observatory.

## Capture rules
1. Use official BDMS or hospital pages and public corporate disclosures first.
2. Record facility, department, exact source URL, observed_at, source_published_at only when explicitly shown, and verification state.
3. Append a snapshot when a material facility-level public-page change is verified. Preserve all previous rows.
4. A missing item on a page is NOT proof that a service or appointment was cancelled.
5. Never infer physical staff presence, active shifts, or real-time individual availability from directory listings.
6. Do not compile cross-facility individual movement/location histories, private schedules, patient data, personal contact details, or member-only appointment slots.
7. Do not bypass authentication, CAPTCHAs, access controls, or rate limits.
8. Use HOLD for ambiguous, inaccessible, private, or unverified information.
9. Aggregate only facility-level indicators, such as public service categories, publicly stated hours, and directory coverage counts.
10. Store timezone-aware ISO-8601 timestamps; display local time as Asia/Bangkok.

## Current state
- Network-wide baseline: 11 facilities with official public heart/cardiology pages identified in this pass; additional named facility candidates remain NOT_QUERIED.
- Initial facility snapshot exists in heart_snapshots.jsonl.
- The facility-level change ledger starts empty; this is not a claim that no changes exist.
- A daily flexible public-source review task is active in ChatGPT, with an approximate 08:00 Asia/Bangkok target. Its scope is all accessible BDMS facility heart pages in parallel. It has not run yet. This is periodic review, not continuous or real-time monitoring.
- No live BDMS API or authenticated EPMS integration is connected.
- No individual physician schedule or member-only appointment slot has been collected in the facility-level observatory.

## Governance
`ADD_MORE_NEVER_ERASE` · `VERIFY_BEFORE_INTEGRATION` · `USER_PROVIDED != VERIFIED` · `UNKNOWN_SOURCE = HOLD` · `PUBLIC_INFORMATION_ONLY` · `NO_PATIENT_DATA` · `NO_VERSION`

## Satellite and geospatial extension
- `satellite_sources.json` — public GISTDA, NASA and WHO geospatial source entry points; each product's terms must be checked individually.
- `satellite_geo_observations.schema.json` — source/provenance schema for environmental and satellite-derived context.
- `clinic_demand_aggregate.schema.json` — permission-gated aggregate facility/service demand only; no patient-level data.
- `../npc/rooms/bdms-satellite-geo-observatory-room.json` — satellite/geospatial room boundaries and connection state.
- `../docs/BDMS_NPC_SATELLITE_GEO_OBSERVATORY.md` — research scope, spatial/temporal design, offline/online reconciliation and privacy rules.

Current state: source catalogues are identified, but GISTDA/NASA connectors and geospatial processing are not connected or implemented. No BDMS clinic-demand dataset has been supplied.

## 60-facility portfolio and coverage build
- `bdms_network_facilities_3q2026.json` — numbered 60-entry hospital portfolio from the BDMS 3Q26 analyst presentation; ownership and structured beds retain source provenance.
- `heart_center_coverage_60.json` — 60-facility heart/cardiology verification worklist. `NOT_ASSESSED` is not evidence of service absence.
- `facility_geospatial_queue.json` — geocoding queue for all portfolio entries; coordinates intentionally null until verified.
- `clinic_demand_synthetic_fixture.jsonl` — synthetic-only schema/test fixture. Values are not actual BDMS visits or patient counts.
- `BDMS_NETWORK_DATA_AUDIT_2026-12-07.md` — internal baseline, external evidence, source discrepancies and missing-data ledger.

### Source reconciliation hold
BDMS's July 2026 investor page and 18 Nov 2026 analyst appendix both report a 60-hospital network, but their brand totals do not exactly align with a simple classification of the numbered appendix rows. Preserve both source statements and HOLD the reconciliation; do not force the totals to match.

- `satellite_layer_catalog.json` — documented GISTDA flood/fire/drought and NASA HLS/STAC layer entry points; connectors remain disconnected pending access review.


## Network-wide review — 2026-12-08

- The BDMS official network summary reports 60 hospitals as of August 2026. Brand denominator: Bangkok Hospital 32, Samitivej 7, Phyathai 8, Paolo 7, BNH 1, Royal International 2, Local 3.
- The 60-facility cardiac coverage worklist remains 13 confirmed public heart-service records, 1 partial cardiac-diagnostic record (BNH), and 46 not assessed. Not assessed is not absence.
- The 2026-12-08 parallel recheck re-observed six facility records (Bangkok Hospital Headquarter, Bangkok Hospital Pattaya, Phyathai 2, Phyathai Nawamin, Samitivej Sukhumvit and Srinakarin). No material service change was verified; these are observation records, not new facility counts.
- BDMS detailed portfolio disclosures and current brand aggregate counts have unresolved row/group differences. Preserve both and HOLD normalization.
- Sources: https://investor.bdms.co.th/en/general/bdms-network ; https://investor.bdms.co.th/storage/general-info/bdms-at-a-glance/20260226-bdms-healthcare-business-en.pdf ; https://www.bdms.co.th/find-hospital/


## BDMS integrated network synthesis — 2026-12-09

- `BDMS_NETWORK_SYNTHESIS_2026-12-09.md` — external-source-backed corporate/network synthesis, internal evidence boundaries, proposed KPIs and integration limits.
- `rooms/bdms-network-synthesis-room.json` — logical research room registry; logical rooms are specifications, not claims that separate hosted discussion rooms were provisioned.
- `bdms_network_facility.schema.json` — facility-level synthesis record schema, including public heart-service status states and source provenance.
- Research boundary: GitHub `n001-bridge-live` only; no `main` changes, no patient data, no private staff or member-only appointment data, no Supabase/Vercel deployment.
- Slack search found no accessible BDMS discussion channel/message in this run; no discussion post or channel was created.

## Account-wide review addendum — 2026-12-09

- `BDMS_NETWORK_SYNTHESIS_2026-12-09.md` now includes refreshed official-source evidence, source conflicts, and account-wide scope limits.
- `GITHUB_ACCOUNT_DISCOVERY_2026-12-09.md` records 100 accessible repositories discovered and the focused relevance triage performed.
- `BDMS_SOURCE_CONFLICTS_2026-12-09.md` preserves the 60-hospital IR roster versus older/differently scoped corporate pages and the current non-enumerable Find Hospital result as HOLD.
- No unrelated repository or `main` branch was changed. The 100-repository inventory is not a complete content/branch audit.
- Slack public search and Gmail/Outlook keyword searches returned no BDMS-related material in the accessible results. Private Slack search was not run pending explicit consent.
- No Slack post/channel, email, calendar event, Supabase schema, or Vercel deployment was created.