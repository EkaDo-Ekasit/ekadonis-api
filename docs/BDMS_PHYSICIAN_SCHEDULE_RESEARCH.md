# BDMS Physician Schedule Research

**Project root:** 1co-TGPSC-Hold  
**Project:** NEBULA_N-001  
**Module:** N001-BDMS-PHYSICIAN-SCHEDULE-RESEARCH  
**Version policy:** NO_VERSION  
**Mode:** RESEARCH_ONLY / PUBLIC_INFORMATION_ONLY  
**Working branch:** n001-bridge-live  
**Change rule:** ADD_MORE_NEVER_ERASE

## Purpose

Create a provenance-first research archive for publicly available BDMS hospital physician profiles, specialty departments and outpatient appointment schedules. Cardiology is the first priority; the data model is designed to expand to other departments and BDMS facilities without changing or deleting earlier observations.

This module is a research index, not a clinical decision system, appointment service, hospital directory guarantee or live BDMS integration.

## Initial source discovery

- BDMS EPMS user manual: https://epms.bdms.co.th/media/manuals/BDMS_EPMS_UserManual.pdf
  - The manual describes public doctor-profile information and schedule-search functions. This is evidence that the platform documents these features, not proof that every hospital, doctor or schedule is currently published or accessible.
- BDMS corporate website: https://www.bdms.co.th/
- BDMS investor information: https://investor.bdms.co.th/

Source state at module creation: SOURCE_LOCATED / LIVE_SCHEDULE_CAPTURE_NOT_YET_PERFORMED. No individual physician schedule, phone number or current appointment slot is asserted by this module.

## Scope and privacy boundary

Collect only information intentionally made public for professional discovery or appointment booking:
- hospital/facility name and public location;
- department, clinic and specialty labels;
- physician public professional name, public specialty and public profile URL;
- publicly displayed appointment date, weekday, start/end time and facility/clinic;
- official hospital switchboard or appointment contact channel;
- source URL, retrieval time, source update time when explicitly displayed, and evidence status.

Do not collect or publish patient information, medical records, appointment identities, private staff contact details, personal phone numbers, private profile fields, credentials, access tokens, or information behind non-public access controls. Do not infer a doctor's availability from an old schedule.

## Data provenance and time

Every observation must distinguish:
- source_published_at: timestamp explicitly stated by the source, otherwise null;
- observed_at: time the researcher actually viewed or retrieved the source;
- recorded_at: time the observation was written into this archive;
- valid_for_date: date the schedule claims to apply to, where supplied.

Use ISO-8601 timestamps with timezone offsets. Preserve the source's original displayed date/time and timezone; normalize machine timestamps to UTC only as an additional field. Display Thai local time as Asia/Bangkok (+07:00). Never invent missing timestamps.

## Change detection

Each retrieval creates a new immutable observation. Compare it with the previous observation using stable facility, department, physician-public-profile, clinic and schedule-date identifiers. Record additions, changes, cancellations, removals from the public page, and unknown differences in a separate append-only change log.

A missing item on a later page is NOT proof of cancellation. Use NOT_FOUND_IN_SNAPSHOT until an authoritative source confirms cancellation. A change is not considered real-time unless the source explicitly provides a real-time status and the capture time is recorded.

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

## Suggested research sequence

1. Inventory official BDMS hospitals and their official public appointment/profile entry points.
2. Capture Cardiology / Heart Center pages first.
3. Capture only publicly visible physician and schedule fields.
4. Record the source URL and actual observed_at timestamp for every capture.
5. Compare dated snapshots and append changes without overwriting prior records.
6. Expand to other departments after the cardiology capture workflow is validated.
7. Review source terms, robots/access constraints and any applicable permission before automating repeated retrieval.

## Current automation and integration state

- GitHub repository write: connected and used for this documentation update.
- Offline archive/data contracts: defined by the files in research/bdms/.
- Live BDMS API or EPMS authenticated integration: NOT_CONNECTED / NOT_VERIFIED.
- Scheduled crawling or background polling: NOT_CONFIGURED.
- Automatic updates in a separate offline system: NOT_CONNECTED.
- Actual current physician schedules: NOT_QUERIED in this commit.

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
