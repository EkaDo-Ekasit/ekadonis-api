<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.561266+07:00; TIMEZONE=Asia/Bangkok -->
# BDMS Physician Schedule Research

**Project root:** 1co-TGPSC-Hold  
**Project:** NEBULA_N-001  
**Module:** N001-BDMS-PHYSICIAN-SCHEDULE-RESEARCH  
**Version policy:** NO_VERSION  
**Mode:** RESEARCH_ONLY / PUBLIC_INFORMATION_ONLY  
**Working branch:** n001-bridge-live  
**Change rule:** ADD_MORE_NEVER_ERASE

## Purpose

Preserve the original physician-schedule research proposal as historical project lineage. The active BDMS Heart Network Observatory now uses a narrower facility-level public-source scope, beginning with heart centers and later expanding to other departments. This document is retained, not erased, but its person-centric collection proposal is superseded for current implementation by docs/BDMS_HEART_NETWORK_OBSERVATORY.md and research/bdms/README.md.

This is not a clinical decision system, appointment service, hospital directory guarantee or live BDMS integration.

## Initial source discovery

- BDMS EPMS user manual: https://epms.bdms.co.th/media/manuals/BDMS_EPMS_UserManual.pdf
  - The manual describes public doctor-profile information and schedule-search functions. This is evidence that the platform documents these features, not proof that every hospital, doctor or schedule is currently published or accessible.
- BDMS corporate website: https://www.bdms.co.th/
- BDMS investor information: https://investor.bdms.co.th/

Source state at module creation: SOURCE_LOCATED / LIVE_SCHEDULE_CAPTURE_NOT_YET_PERFORMED. No individual physician schedule, phone number or current appointment slot is asserted by this module.

## Scope and privacy boundary

Current active collection is facility-level only: hospital/facility name, official public location, heart-center or department names, publicly described services, publicly stated service hours, official public contact channels, aggregate public-directory coverage counts, source URL, observed time and evidence status.

Do not create person-centric cross-facility histories, staff movement/location timelines, inferred physical whereabouts, private schedules, patient information, appointment identities, personal contact details, credentials, access tokens, or records behind non-public access controls. A public professional directory may be used to understand that a facility publishes a directory, but individual names are not collected into the observatory.

## Data provenance and time

Every observation must distinguish:
- source_published_at: timestamp explicitly stated by the source, otherwise null;
- observed_at: time the researcher actually viewed or retrieved the source;
- recorded_at: time the observation was written into this archive;
- valid_for_date: date the schedule claims to apply to, where supplied.

Use ISO-8601 timestamps with timezone offsets. Preserve the source's original displayed date/time and timezone; normalize machine timestamps to UTC only as an additional field. Display Thai local time as Asia/Bangkok (+07:00). Never invent missing timestamps.

## Change detection

Each facility-level review records a dated observation. Compare it with the previous facility snapshot and append a change only when a material public facility-level difference is verified. A missing service label or page item is NOT proof of cancellation. Use NOT_FOUND_IN_SNAPSHOT until an authoritative source confirms the change. A periodic page review is not real-time monitoring.

## Evidence states

- SOURCE_VERIFIED: the cited official public source was directly inspected and the specific field is visible.
- GITHUB_OBSERVED: a record or file was read from this repository.
- USER_REPORTED: information supplied by the user but not independently checked.
- CHANGED: a difference between two dated observations; source confirmation may still be pending.
- NOT_FOUND_IN_SNAPSHOT: not present in the inspected snapshot; not a cancellation claim.
- NOT_QUERIED: no retrieval was performed.
- UNKNOWN: provenance or meaning is unclear.
- HOLD: permission, privacy, source integrity or interpretation requires review.

Do not promote a record to SOURCE_VERIFIED merely because a URL exists in the registry.

## Current research sequence

1. Verify BDMS network affiliation and official facility heart-center pages.
2. Complete the Bangkok Heart Hospital baseline first.
3. Add one additional BDMS facility at a time, only after its public source is verified.
4. Record observed_at and source_published_at separately.
5. Append facility-level snapshots and material changes without overwriting earlier evidence.
6. Expand to other departments after the heart-center workflow is validated.
7. Review source terms and access constraints before any automated retrieval.

## Current automation and integration state

- GitHub repository write: connected and used for this documentation update.
- Offline archive/data contracts: defined by the files in research/bdms/.
- Live BDMS API or EPMS authenticated integration: NOT_CONNECTED / NOT_VERIFIED.
- A daily flexible public-source review task is active in ChatGPT, with an approximate 08:00 Asia/Bangkok target; no run has completed yet.
- The scheduled task is not a continuous crawler and does not establish a live BDMS feed or guarantee that a GitHub write will occur on every run.
- Facility-level baseline and room/archive contracts are stored in docs/BDMS_HEART_NETWORK_OBSERVATORY.md, research/bdms/heart_centers.json, research/bdms/heart_snapshots.jsonl, research/bdms/heart_changes.jsonl and npc/rooms/bdms-heart-observatory-room.json.
- Actual individual physician schedules are outside the active observatory scope.

No claim is made that BDMS has granted API access or that external pages are being monitored continuously.

## Lineage and governing rules

This module extends the NEBULA N-001 research architecture. It does not replace earlier NPC, time-provenance or other research records.

ADD_MORE_NEVER_ERASE  
VERIFY_BEFORE_INTEGRATION  
USER_PROVIDED != VERIFIED  
UNKNOWN_SOURCE = HOLD  
PUBLIC_INFORMATION_ONLY  
NO_PATIENT_DATA  
NO_VERSION  
SIMULATION != REAL_OPERATION
