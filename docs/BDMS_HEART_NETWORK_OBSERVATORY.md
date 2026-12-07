# BDMS Heart Network Observatory

Status: INITIAL_PUBLIC_SOURCE_BASELINE
Project: NEBULA N-001
Branch: n001-bridge-live
Policy: ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION

## Purpose
Build a source-backed, facility-level research record of publicly disclosed BDMS
heart centers, clinic services, public physician-directory coverage, and changes
to those published pages. Begin with Bangkok Heart Hospital and expand one
facility at a time, then other departments.

## First facility
- Facility: Bangkok Heart Hospital
- Network operator: Bangkok Dusit Medical Services (BDMS)
- First unit: Cardiac Center / Cardiology Clinic
- Public clinic page:
  https://www.bangkokhospital.com/en/bangkok-heart/center-clinic/bht-cardiac-center/cardiology-clinic/overview
- Public physician directory:
  https://www.bangkokhospital.com/en/bangkok-heart/doctor?centerSlug=cardiology-clinic
- Network reference:
  https://investor.bdms.co.th/en/general/bdms-network

## Initial public observations (2026-12-07)
- BDMS investor network page reports 60 hospitals (network listing dated August 2026).
- BDMS identifies Cardiology as a Center of Excellence.
- Bangkok Heart Hospital publicly describes Cardiology Clinic, arrhythmia/AF,
  preventive heart and lipid services, cardiovascular clinics, cardiothoracic
  surgery, vascular/interventional radiology, and cardiac rehabilitation.
- Its public Cardiology Clinic page lists doctors with cardiology-related
  professional specialties. This record intentionally stores facility-level
  service and directory coverage, not a person-centric movement history.
- The hospital's Instant Booking explainer says real-time appointment slots are
  shown within its booking flow. That member-facing availability is not treated
  as public data and is not harvested.

## Collection rules
1. Use official BDMS / hospital pages and public corporate disclosures first.
2. Record source URL, source title, observed_at, source_published_at when shown,
   facility, department, and exact scope.
3. Compare a new public page observation with the prior facility-level snapshot.
4. Append a new snapshot only when a material public change is detected; never
   overwrite prior snapshots. Record unchanged checks separately if needed.
5. Do not infer that a listed doctor is physically present, currently working a
   shift, or available for consultation merely from a directory listing.
6. Do not compile cross-facility individual location histories, movement paths,
   private schedules, personal contact details, patient data, or member-only
   appointment availability.
7. Do not bypass logins, CAPTCHAs, access controls, or rate limits.
8. Mark inaccessible, ambiguous, or unverified facts HOLD. Distinguish
   source-published time from observed time.
9. Facility-level trends may include clinic/service coverage, public directory
   listing counts, published service hours, and changes in official contact
   channels. Avoid identifying individual staff movement.
10. Monitoring is not continuous or real-time. The configured daily review is
    a periodic public-page check; snapshots are created only after a verified
    difference is detected.

## Automation boundary
A daily scheduled review can revisit approved public pages and append a
facility-level change record to this branch when a verifiable change is found.
It cannot guarantee instant detection, continuous uptime, or automatic access
to pages that require authentication. No live BDMS API or EPMS integration is
configured by this record.

## Data model
- facility_id
- facility_name
- network_brand
- department
- service_categories
- public_directory_count (only where the page can be enumerated reliably)
- source_url
- source_title
- source_published_at
- observed_at
- change_type
- previous_snapshot_id
- evidence_note
- verification_status

Timezone for display: Asia/Bangkok. Store timestamps as timezone-aware ISO-8601.
