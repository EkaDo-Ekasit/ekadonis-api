<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.560568+07:00; TIMEZONE=Asia/Bangkok -->
# BDMS Heart Network Observatory — Network-wide baseline

**Project:** NEBULA N-001  
**Root:** 1co-TGPSC-Hold  
**Branch:** n001-bridge-live  
**Version policy:** NO_VERSION  
**Change rule:** ADD_MORE_NEVER_ERASE

## Scope correction
The research scope is network-wide and parallel, not a sequential one-hospital-at-a-time crawl. The baseline pass reviewed official public source entry points across BDMS brands and captured all facility-level heart-center pages found in this pass. Future scheduled reviews must check all accessible facility pages in parallel.

## Official network denominator
BDMS investor information (network data as of August 2026) reports 60 hospitals and 9,360 structured beds:
- Bangkok Hospital: 32
- Samitivej: 7
- Phyathai: 8
- Paolo: 7
- BNH: 1
- Royal International: 2
- Local hospitals: 3

This is a group-level denominator. It does not mean 60 distinct facility pages have all been inventoried or that every facility has a public heart-center page.

## Initial network-wide findings
Official public heart/cardiology pages were found for:
- Bangkok Heart Hospital
- Bangkok Hospital Headquarter
- Bangkok Hospital Hua Hin
- Bangkok Hospital Sanamchan
- Bangkok Hospital Pattaya
- Phyathai 1, Phyathai 2, Phyathai 3, Phyathai Nawamin, Phyathai Sriracha
- Samitivej Sukhumvit, Samitivej Srinakarin

These records are facility-level only. BNH is counted as cardiac diagnostic-service evidence, not as a separately verified dedicated Heart Center. No individual physician names or cross-facility staff histories are collected. Public service hours and official clinic contact channels are retained only when clearly displayed by the official page.

## Candidate directory coverage
The current Bangkok Hospital official network directory names additional facilities. They are registered as candidates in `research/bdms/heart_centers.json` with `NOT_QUERIED` status until a facility-specific heart page is directly inspected. A missing public heart page is not evidence that the hospital lacks cardiology services.

## Group-level discrepancies / limits
- BDMS investor data lists 8 Phyathai hospitals; the reviewed Phyathai medical-center page names 6 branches. HOLD for reconciliation; do not force the totals to match.
- BDMS lists 7 Samitivej hospitals; the reviewed Heart Center page names Sukhumvit and Srinakarin only. This is partial page coverage, not evidence that other Samitivej sites lack heart services.
- The full 60-facility roster has not yet been reconstructed from current official pages. The network denominator is verified, but the facility inventory remains partial.

## Data and snapshot policy
- `heart_centers.json`: facility registry and evidence status.
- `heart_snapshots.jsonl`: append-only network baseline observations. The initial Bangkok Heart Hospital baseline remains preserved; this network-wide baseline adds new facility observations.
- `heart_changes.jsonl`: append only material verified differences between later snapshots.
- `heart_snapshot.schema.json`: schema for facility snapshot records.
- Every snapshot separates `observed_at` from `source_published_at`; unknown source publication time remains null.
- No patient data, member-only appointment availability, private staff schedules, personal contact details, or individual location histories.

## Automation
The scheduled BDMS Heart Monitor is active with a daily flexible review target around 08:00 Asia/Bangkok. Its instructions have been changed to inspect all accessible official BDMS facility heart pages in parallel across the network. The task has not yet run. This is periodic checking, not continuous or guaranteed real-time monitoring. No BDMS API or authenticated EPMS integration is connected.

## Source entry points
- BDMS network: https://investor.bdms.co.th/en/general/bdms-network
- BDMS hospital finder: https://www.bdms.co.th/find-hospital/
- Bangkok Hospital directory: https://www.bangkokhospital.com/en/directory
- Samitivej Heart Center: https://www.samitivejhospitals.com/center/detail/Heart-Center
- Phyathai medical centers: https://www.phyathai.com/en/ppg/center?hospital=pyt2

## Governance
`ADD_MORE_NEVER_ERASE` · `VERIFY_BEFORE_INTEGRATION` · `USER_PROVIDED != VERIFIED` · `UNKNOWN_SOURCE = HOLD` · `PUBLIC_INFORMATION_ONLY` · `NO_PATIENT_DATA` · `NO_VERSION`


## Network-wide review — 2026-12-08 08:24 +07

The review was executed across official network-level entry points and facility heart pages in parallel, not sequentially. BDMS Investor Relations page currently states an August 2026 aggregate of 60 hospitals: Bangkok Hospital 32, Samitivej 7, Phyathai 8, Paolo 7, BNH 1, Royal International 2 and Local 3. The current page is the authoritative denominator for this pass: https://investor.bdms.co.th/en/general/bdms-network.

Official facility-level pages rechecked in this pass include Bangkok Hospital Headquarter Cardiology Clinic, Bangkok Hospital Pattaya Heart Center, Phyathai 2 Heart Center, Phyathai Nawamin Heart Center, and the shared Samitivej Heart Center page naming Sukhumvit and Srinakarin. These are re-observations of existing registry facilities, not six new hospitals. Public hours are retained only where legible on official pages; Bangkok Hospital Headquarter's closing-time text is corrupted and remains HOLD.

Additional source: BDMS 3Q26 Healthcare Business appendix (https://investor.bdms.co.th/storage/general-info/bdms-at-a-glance/20260226-bdms-healthcare-business-en.pdf) lists portfolio rows and an unnumbered Samitivej International Children row; its composition does not map cleanly to the current August 2026 brand totals. The BDMS hospital finder currently renders an empty result in the accessible page capture (https://www.bdms.co.th/find-hospital/), so it cannot be used as a complete machine-readable directory in this pass. Preserve the count/roster reconciliation as HOLD.

Coverage denominator remains 60. Existing worklist status is 13 CONFIRMED_PUBLIC_HEART_SERVICE, 1 partial cardiac-diagnostic evidence (BNH; not a dedicated Heart Center claim), and 46 NOT_ASSESSED. NOT_ASSESSED is not NO_PUBLIC_PAGE_FOUND and never implies no service. The registry has 14 detailed facility records plus 27 named candidates; this is not a complete 60-site facility-page audit. This pass found no verified material change in services/hours/contact; snapshots below record source re-observation only.

No individual doctor names, schedules, patient information, member-only appointment slots or movement data were collected. No BDMS API/EPMS access is connected. This is a dated public-source review, not continuous or real-time monitoring.


## Network-wide review — 2026-12-09 08:39 +07

The official BDMS Investor Relations network page was rechecked and still reports 60 hospitals as of August 2026: Bangkok Hospital 32, Samitivej 7, Phyathai 8, Paolo 7, BNH 1, Royal International 2 and Local 3. Source: https://investor.bdms.co.th/en/general/bdms-network. The August 2026 BDMS at a Glance PDF independently repeats the same brand totals: https://investor.bdms.co.th/storage/general-info/bdms-at-a-glance/20260814-bdms-at-glance.pdf.

A newly inspected official Phyathai Phaholyothin page explicitly lists a Heart center with catheterization, bypass surgery and cardiology: https://www.phyathai.com/en/ppg/center?hospital=pyt2. Its facility worklist status was promoted from NOT_ASSESSED to CONFIRMED_PUBLIC_HEART_SERVICE and a dated first-evidence snapshot was appended. The source did not state a publication date, hours or direct public center contact; these fields remain null.

Other fresh official pages re-confirm Phyathai 1 (https://www.phyathai.com/en/pyt1/center/pyt1-center-1), Phyathai 2 (https://www.phyathai.com/en/pyt2/center/pyt2-center-1), Phyathai 3 (https://www.phyathai.com/en/pyt3/center/pyt3-center-1), Phyathai Nawamin (https://www.phyathai.com/en/pytn/center/pytn-center-1), Phyathai Sriracha (https://www.phyathai.com/en/pyts/center/pyts-center-1), and Samitivej Sukhumvit/Srinakarin via https://www.samitivejhospitals.com/center/detail/Heart-Center. No verified service-hour/contact change was established in this review.

Current coverage worklist counts: 14 CONFIRMED_PUBLIC_HEART_SERVICE, 1 PARTIAL_CARDIAC_DIAGNOSTIC_EVIDENCE (BNH; not a dedicated Heart Center claim), 45 NOT_ASSESSED, denominator 60. The facility roster remains under HOLD reconciliation: the corporate group totals are clear, but the named inventory has duplicate campus/building entries and the BDMS public hospital finder rendered no usable facility listing in this capture. No NO_PUBLIC_PAGE_FOUND status was assigned merely from missing search results. This is not a completed 60-facility page audit.

No individual names, staff movements, private shifts, patient data, personal contacts or member-only booking slots were collected. No material service change was verified; only the new official evidence capture above was appended. This remains periodic public-source research, not continuous or real-time monitoring.
