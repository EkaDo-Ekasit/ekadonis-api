<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.566027+07:00; TIMEZONE=Asia/Bangkok -->
# NEBULA N-001 — Thai Parliament Public Information Pheromone
Date: 2026-12-07 (Asia/Bangkok)
Root: 1co-TGPSC-Hold
Project: NEBULA N-001
Module: N001-THAI-PARLIAMENT-PH-001
Mode: RESEARCH + LOCAL_SIMULATION_ONLY
Version: NO_VERSION
Policy: ADD_MORE_NEVER_ERASE
Repository: EkaDo-Ekasit/ekadonis-api
Branch: n001-bridge-live
Default branch main: DO NOT MODIFY OR MERGE WITHOUT EXPLICIT OWNER APPROVAL

## 1. Purpose
Create a public-interest information index for Thai parliamentary proceedings. The pheromone metaphor means a small, typed, provenance-bearing information signal that helps authorized readers discover public records. It is not chemical signaling, political persuasion, a lobbying tool, or a live broadcast network.

The system supports transparent access to public records across political positions. It must not optimize persuasion, voter behavior, political targeting, or pressure on named representatives.

## 2. Six information signals
- P01 AGENDA_SCENT: public agenda, sitting schedule, and official session records.
- P02 EVIDENCE_SCENT: source-linked claims, supporting documents, rebuttals, and verification state.
- P03 QUESTION_SCENT: unanswered public-interest questions, without inferring motives.
- P04 FOLLOW_UP_SCENT: subsequent official responses, amendments, votes, and implementation records.
- P05 PUBLIC_IMPACT_SCENT: documented budget, service, and legal implications, with explicit uncertainty.
- P06 INTEGRITY_SCENT: provenance, corrections, duplicates, conflicts, and stale-source warnings.

## 3. Evidence contract
Every claim-level record must preserve:
- source title, issuing institution, canonical URL, publication/session date, retrieval timestamp;
- exact quoted span or a concise neutral summary;
- evidence status: VERIFIED_FROM_PRIMARY_SOURCE, SECONDARY_SOURCE, DISPUTED, UNKNOWN, or HOLD;
- the distinction between allegation, statement, documentary fact, analysis, and adjudicated finding;
- correction/supersession lineage without erasing the original record.

A parliamentary statement or allegation is not automatically a verified fact. Vote records must be taken from official records and must not be inferred from media commentary.

## 4. Public-source priority
1. Thai Parliament / House of Representatives / Senate official websites, agendas, minutes, bill records, voting records, and official video/transcripts.
2. Official government gazettes, ministries, and agencies for primary documents within their remit.
3. Reputable independent reporting as secondary context, clearly labeled and linked.
4. Social posts and unattributed copies are leads only; UNKNOWN_SOURCE = HOLD.

No current-session facts, names, counts, quotations, or vote outcomes are preloaded by this design record. Populate them only after retrieval and source verification.

## 5. Non-partisan safeguards
- Public information only; no private, sensitive, leaked, or credential-bearing material.
- No voter/representative psychological profiles, political persuasion, microtargeting, sentiment-based ranking, or individualized influence.
- No ranking of politicians by popularity, loyalty, ideology, or presumed intent.
- No automated messages to representatives, parties, voters, or public channels.
- No coordinated amplification or engagement manipulation.
- Present material corrections and evidence gaps with equal prominence.
- Make search and filtering available on neutral dimensions: date, institution, agenda item, bill, source, and evidence status.
- Human review is required before publishing analytical summaries or consequential interpretations.

## 6. Pipeline
PUBLIC_PRIMARY_SOURCE
-> SOURCE_CAPTURE (URL + retrieval time + issuing body)
-> CLAIM_AND_DOCUMENT_EXTRACTION
-> EVIDENCE_CLASSIFICATION
-> INDEPENDENT_CORROBORATION / CONFLICT_CHECK
-> HUMAN_REVIEW
-> LOCAL_PUBLIC_INDEX
-> APPEND_ONLY_CORRECTION_AND_FOLLOW_UP

Default scope is LOCAL. Global propagation remains HOLD until destination, permission, privacy, and integrity checks are separately approved. Acknowledgement means receipt/processing only, not agreement or truth.

## 7. Data model (proposed)
- record_id: stable opaque identifier
- record_type: AGENDA | SPEECH_CLAIM | DOCUMENT | BILL | QUESTION | RESPONSE | VOTE | FOLLOW_UP | CORRECTION
- institution
- session_date
- agenda_item
- source_url
- source_title
- publisher
- retrieved_at
- evidence_status
- claim_class: ALLEGATION | OFFICIAL_STATEMENT | PRIMARY_DOCUMENT | ANALYSIS | ADJUDICATED_FINDING
- neutral_summary
- quote_span (optional, minimal and attributable)
- related_record_ids
- supersedes_record_ids
- reviewer_status
- public_visibility
- notes_on_limitations

Do not collect personal contact details, private communications, or personal profiles. Keep records about public institutional acts, not inferred personal traits.

## 8. Metrics
Allowed operational metrics:
- proportion of records with primary-source links;
- proportion with retrieval timestamps;
- unresolved source conflicts;
- correction publication latency;
- duplicate detection rate;
- age of source records;
- proportion of summaries reviewed by a human.

Do not treat volume, virality, reactions, or repeated claims as evidence strength. Do not create political persuasion or popularity KPIs.

## 9. Integration boundaries
- GitHub: versioned public specification, schema, tests, and source register only.
- Data: may analyze a supplied/connected, documented public dataset; no dataset or Data workspace was verified in this update.
- Slack: no workspace channel identified; do not post or create a channel without a clear destination.
- Supabase: no connected project was returned; no database, table, policy, or credential changes made.
- Spotify / Apple Music: unrelated to parliamentary evidence processing; no playback or library changes.
- Binance: financial-market data is outside this module; do not mix crypto-market signals into parliamentary evidence.
- No cross-service credentials, webhooks, subscriptions, or agent endpoints are created by this record.

## 10. Governance gates
SOURCE -> PERMISSION -> KNOWLEDGE -> EXCHANGE -> INTEGRITY -> HOLD
ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION
USER_PROVIDED != VERIFIED
UNKNOWN_SOURCE = HOLD
SIMULATION != LIVE_OPERATION
NO_AUTOMATIC_EXECUTION_FROM_SIGNAL
OWNER_RETAINS_FINAL_AUTHORITY

## 11. Current status
- Design specification: RECORDED_ON_GITHUB
- Public source ingestion: NOT_RUN
- Current parliamentary event dataset: NOT_CREATED
- Neutral evidence index: NOT_DEPLOYED
- Local simulator adaptation: NOT_IMPLEMENTED
- Data workspace: NOT_VERIFIED
- Slack destination: NOT_IDENTIFIED
- Supabase project: NOT_FOUND_IN_CONNECTED_ACCOUNT_LIST
- Spotify / Apple Music / Binance integration: OUT_OF_SCOPE
- External publication or notification: NOT_PERFORMED

## 12. Next safe steps
1. Add a JSON Schema for this record type and synthetic-only tests.
2. Collect a bounded set of official public parliamentary records with URL and retrieval time.
3. Validate claim/evidence labels and correction lineage.
4. Run offline tests for duplicates, stale sources, conflicts, and HOLD.
5. Review output for neutrality, privacy, and equal treatment before any publication.
6. Keep live routing and external side effects disabled until separately reviewed and explicitly authorized.

This is a design and repository record, not a claim that the Thai Parliament has been connected, monitored continuously, or notified.
