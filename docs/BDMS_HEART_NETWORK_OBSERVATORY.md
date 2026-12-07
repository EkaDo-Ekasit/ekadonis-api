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
