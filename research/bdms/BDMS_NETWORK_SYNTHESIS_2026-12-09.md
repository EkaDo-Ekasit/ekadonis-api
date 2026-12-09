# BDMS Network Synthesis — 2026-12-09

Project: NEBULA N-001
Module: BDMS_NETWORK_SYNTHESIS
Mode: RESEARCH_ONLY / PUBLIC_OFFICIAL_SOURCES
Repository: EkaDo-Ekasit/ekadonis-api
Branch: n001-bridge-live
Version policy: NO_VERSION
Change rule: ADD_MORE_NEVER_ERASE

## Executive synthesis

BDMS should be represented as an integrated healthcare network rather than a flat list of hospitals. Official corporate material describes a 60-hospital, 9,360-structured-bed network as of August 2026, with a hub-and-spoke model, patient referral system, Centers of Excellence, and a continuum spanning preventive, curative and rehabilitative care. BDMS also describes supporting businesses in laboratories, pharmaceuticals, medical equipment, pharmacies and technology services.

The proposed synthesis links (1) corporate roster and brand evidence, (2) facility identity and location, (3) publicly described service capability, (4) network-level quality and safety commitments, (5) digital and sustainability strategy, and (6) aggregate business context. These are separate evidence domains; they must not be collapsed into a claim that every facility offers every service or shares identical operating standards.

## Verified corporate facts

- BDMS investor network page states 60 hospitals and 9,360 structured beds as of August 2026: Bangkok Hospital 32; Samitivej 7; Phyathai 8; Paolo 7; BNH 1; Royal International 2; Local hospitals 3.
- BDMS describes its operating model as Hub and Spoke with an established patient referral system.
- BDMS corporate vision: medical hub of Asia Pacific, moving toward sustainable healthcare. Mission emphasizes innovative care integrated with Thai hospitality and health/wellness.
- BDMS sustainability material identifies four pillars: Beyond Excellence; Digital Intelligence Innovation; Meaningful toward a Low-Carbon Future; Societal Value.
- BDMS quality and patient-safety material describes value-based care, multidisciplinary expertise, standardized clinical practices, technology, continuous improvement, risk management and accreditation plans tailored to each hospital context.
- 9M26 analyst presentation reports operating income THB 86,638 million (+3% YoY) and hospital revenue THB 82,077 million (+2% YoY). Revenue mix is reported at 72% Thai / 28% international, 53% Bangkok / 47% outside Bangkok, and 50% IPD / 50% OPD. These are group-level figures, not facility-level performance.
- 3Q26 financial statements describe two reportable segments: hospital operations and supporting businesses (including laboratories, pharmaceuticals/medical equipment/saline, pharmacies, healthcare asset management, technology/information services, training and insurance brokerage).

## Evidence sources

1. BDMS Investor Relations network roster: https://investor.bdms.co.th/en/general/bdms-network
2. BDMS at a Glance, August 2026: https://investor.bdms.co.th/storage/general-info/bdms-at-a-glance/20260814-bdms-at-glance.pdf
3. BDMS corporate overview: https://investor.bdms.co.th/en/home/overview
4. BDMS sustainability: https://www.bdms.co.th/sustainability/
5. BDMS service quality and patient safety: https://investor.bdms.co.th/en/sustainability/governance-and-economic/service-quality-and-patient-safety
6. BDMS 9M26 analyst presentation: https://bdms.listedcompany.com/misc/PRESN/20261118-bdms-analyst-presentation-3q2026.pdf
7. BDMS 3Q26 financial statements: https://bdms.listedcompany.com/misc/FS/3q2026/20261117-bdms-fs-3q2026-en.pdf
8. BDMS official hospital finder: https://www.bdms.co.th/find-hospital/

## Proposed logical rooms

These are logical research rooms defined by this specification; they are not claims that separate hosted discussion rooms or deployments were provisioned.

| Room | Purpose | Primary evidence |
|---|---|---|
| BDMS-CORPORATE | Corporate identity, governance, strategy and network totals | BDMS IR / corporate |
| BDMS-ROSTER | One canonical facility record per named hospital | Official directories and IR |
| BDMS-SERVICE-MAP | Facility-level public specialty/service evidence | Official hospital pages |
| BDMS-HEART-OBSERVATORY | Existing heart/cardiology evidence and snapshots | Existing Observatory registry |
| BDMS-QUALITY-SAFETY | Network quality/safety policies and published accreditations | Official BDMS disclosures |
| BDMS-DIGITAL-INTELLIGENCE | Public digital/AI strategy and documented technology disclosures | Official BDMS disclosures |
| BDMS-SUSTAINABILITY | Environmental, workforce and societal pillars | Official sustainability reports |
| BDMS-ECONOMICS | Group aggregate operating/financial indicators | SET filings and BDMS IR |
| BDMS-SUPPLY-CHAIN | Labs, medicines, devices, pharmacy and supporting businesses | Official corporate disclosures |
| BDMS-EVIDENCE-HOLD | Conflicts, missing evidence, inaccessible pages and unresolved mappings | Source ledger |

## Data model and analytical rules

- Keep a single stable facility key per named hospital; preserve aliases and campus/building ambiguity as explicit alias or HOLD records rather than silently merging.
- Store source URL, source publisher, source type, observed_at, source_published_at (nullable), facility, brand, official region/location (nullable), evidence excerpt or service taxonomy, public hours/contact (only if explicitly public), directory availability/count (only if reliably enumerable), verification status and reviewer note.
- Facility service states: CONFIRMED_PUBLIC_HEART_SERVICE, NO_PUBLIC_PAGE_FOUND, NOT_QUERIED, HOLD. Do not use missing-page evidence to infer service absence.
- Corporate roster totals and enumerated facility names are different measurements. Keep the 60-hospital denominator while named facility reconciliation remains incomplete.
- Snapshot records are append-only. Add a change event only for a verified material facility-level difference; repeated observation without material difference is a snapshot, not a change.
- Group-level financial/operational indicators must never be allocated to individual hospitals without source evidence.
- No clinical quality ranking across hospitals without comparable definitions, risk adjustment, period alignment and public supporting data.

## Proposed analytical indicators

1. Facility roster reconciliation: named facilities with authoritative identity / target denominator (60).
2. Public service evidence coverage: confirmed public heart-service facilities / facilities queried.
3. Query completion: facilities queried / named facilities in the validated roster.
4. Public directory coverage: facilities with accessible official directories / facilities checked.
5. Evidence freshness: elapsed time since observed_at, separately from source_published_at.
6. Source conflict queue: unresolved identity, brand, location or total discrepancies.
7. Service taxonomy completeness: facilities with normalized, source-backed service categories / facilities with service pages.
8. Public operating-information completeness: explicit public hours/contact coverage; never infer a missing value.

## Integration boundary

- GitHub branch n001-bridge-live is the authorized durable project archive for this BDMS task.
- Data analysis may use official public aggregate sources; no patient-level or member-only data.
- Slack discussion search returned no accessible BDMS discussion channels/messages in this run; no message or channel was created.
- Gmail, Outlook, Calendar and Spotify are not needed for this public-source research task and were not accessed.
- Binance and flight-search services are unrelated and were not accessed.
- No Supabase schema, production database, Vercel project, deployment, secrets, or credentials were created or changed.
- The current GitHub repository listing returned 100 accessible repositories on the first page; account-wide completeness was not established. This task updates only the authorized repository and branch, not every repository in the account.

## Safety and governance

PUBLIC_INFORMATION_ONLY; NO_PATIENT_DATA; NO_INDIVIDUAL_DOCTOR_NAMES; NO_PRIVATE_SHIFTS; NO_CROSS_FACILITY_PERSONNEL_MOVEMENT; NO_PERSONAL_CONTACT_DETAILS; NO_MEMBER_ONLY_APPOINTMENT_AVAILABILITY; NO_AUTH_BYPASS; NO_CAPTCHA_BYPASS; NO_RATE_LIMIT_BYPASS.

ADD_MORE_NEVER_ERASE · VERIFY_BEFORE_INTEGRATION · USER_PROVIDED != VERIFIED · UNKNOWN_SOURCE = HOLD · NO_VERSION

## Implementation status

This commit adds the synthesis specification and logical room registry. It does not establish a live BDMS feed, continuous monitoring, a complete 60-facility page audit, or a production application. Any connector, database, deployment or discussion-board publication must be separately verified before being described as active.
## Addendum — account-wide discovery and source reconciliation (2026-12-09)

### Refreshed official corporate evidence

- The current BDMS Investor Relations network page identifies 60 hospitals and 9,360 structured beds as of August 2026, with the requested brand counts: Bangkok Hospital 32; Samitivej 7; Phyathai 8; Paolo 7; BNH 1; Royal International Hospital 2; Local Hospital 3. This is the controlling corporate denominator for this review.
- BDMS corporate quality and patient-safety disclosure describes value-based care, multidisciplinary expertise, standardized clinical practices, continuous improvement, risk management and hospital-context-specific accreditation plans. The page reports 12 hospitals participating in JCI evaluation, 14 EMS centers certified by CAMTS Global, and 100% of hospitals certified or in re-accreditation under JCI, HA or Advanced HA standards. Treat these as BDMS-published corporate claims, not independently audited facility-level ratings.
- BDMS sustainability disclosure identifies four pillars: Beyond Excellence; Digital Intelligence Innovation; Meaningful toward a Low-Carbon Future; Societal Value.
- BDMS 2025 MD&A describes the 2026 strategic focus on business efficiency, resource utilization, hospital collaboration/referrals, cost management, supply-chain and inventory management.

### Source discrepancy register

| Source | Public statement observed | Treatment |
|---|---|---|
| BDMS Investor Relations network roster | 60 hospitals; 9,360 structured beds; brand-level counts sum to 60 | PRIMARY_ROSTER_SOURCE |
| BDMS corporate BDMS Story | 56 hospitals in Thailand and 2 in Cambodia | HOLD — page may be stale or use a different scope; do not overwrite the current IR roster |
| BDMS Find Hospital page, current public crawl | Directory interface loaded but reported “No hospitals found” in the captured result | HOLD — directory listing is not reliably enumerable from this observation; this is not evidence that facilities do not exist |
| BDMS IR Overview | “50+ hospitals” in Thailand and Cambodia | GENERAL_OVERVIEW — less precise than the dated 60-hospital roster |

### Account-wide GitHub discovery

- Repository discovery for owner EkaDo-Ekasit returned 100 repositories at page offset 0 and zero at page offset 100. This is the accessible account inventory returned by the connector in this run; it is not a guarantee about repositories hidden from the connected authorization.
- The authorized `EkaDo-Ekasit/ekadonis-api` repository exposes the `n001-bridge-live` branch. This is the only branch modified for this BDMS task.
- Code/file search for BDMS and cardiology within the connected account did not return indexed matches. A BDMS issue search explicitly scoped to `EkaDo-Ekasit/ekadonis-api` returned no issues.
- A focused README spot-check was performed on 10 candidate repositories: `aellergy-mf-communications-system`, `Peanya.ekadonis`, `Emergency-log`, `Ekadonis-v7`, `Master-nexus`, `Omnistudio`, `TGPSC_HD_CC`, `Ekadonis-clinical-LIS`, `WHO`, and `Cancer`. The inspected README files were generic starter boilerplate except the AELLERGY communications repository, whose stated scope is unrelated to BDMS. This is a triage sample, not a full content audit of all 100 repositories or all branches.
- No unrelated repository was edited. Repositories whose names suggest clinical, cancer, WHO or other health-related topics remain candidates for separate scope review; names alone are not proof of BDMS integration relevance.

### Discussion-board and connector status

- Slack public-channel search for BDMS and heart/cardiology terms returned no accessible matching messages or channels in this run. Private channels, group DMs and DMs were not searched because that connector action requires explicit user consent. No Slack message or channel was created.
- Gmail, Outlook, Google Calendar and Spotify were not accessed because they are not required for this public-source BDMS synthesis. Binance and flight-search connectors are unrelated to this research scope.
- Supabase was not provisioned or changed; Vercel was not deployed or changed. No BDMS API, EPMS authenticated integration, scheduled polling or live feed was configured.

### Account-wide mutation policy

- “Account-wide review” means discovery and relevance triage across accessible repositories, not mass-writing BDMS files into unrelated projects.
- Any additional repository integration requires a confirmed relationship to BDMS and an authorized non-main branch. Never write to `main` by default.
- Preserve originals and lineage; append verified material only; unknown or conflicting facts remain HOLD.

Sources: https://investor.bdms.co.th/en/general/bdms-network ; https://investor.bdms.co.th/en/sustainability/governance-and-economic/service-quality-and-patient-safety ; https://www.bdms.co.th/sustainability/ ; https://bdms.listedcompany.com/misc/mdna/26022026-bdms-mdna-fy2025-en.pdf ; https://www.bdms.co.th/discover-bdms/bdms-story/ ; https://www.bdms.co.th/find-hospital/ ; https://investor.bdms.co.th/en/home/overview