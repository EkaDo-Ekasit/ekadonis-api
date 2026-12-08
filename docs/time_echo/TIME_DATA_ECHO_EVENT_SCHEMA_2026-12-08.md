# Time / Data Echo event schema

RECORD_DATE=2026-12-08
POLICY=APPEND_ONLY
TGPSC_VERSION=NO_VERSION
MODE=SIMULATION_ONLY

## Timestamp semantics

- published_at: timestamp/date stated by the publisher.
- event_time: time the biological experiment or source event occurred, if supplied.
- retrieved_at: time this system fetched the source.
- processed_at: time a reproducible transformation actually ran.
- committed_at: Git commit timestamp returned by GitHub.
- workflow_started_at / workflow_completed_at: actual GitHub Actions timestamps.
- observed_at: when a status was observed by a tool.

These fields are not interchangeable. Preserve the original timezone and precision. If only a calendar date is known, store date precision; do not fabricate hours, minutes or seconds.

## Echo event record

event_id: stable local identifier
event_type: SOURCE_DISCOVERED | SOURCE_FETCHED | FILE_VALIDATED | COORDINATE_IMPORTED | ANALYSIS_EXECUTED | GITHUB_COMMITTED | WORKFLOW_COMPLETED
source_id: DOI / PMID / GEO / SRA / repository path
source_url: canonical URL
published_at: date/time/null
event_time: date/time/null
retrieved_at: date/time + timezone OR date-only precision
processed_at: date/time + timezone OR null
committed_at: GitHub-provided value OR null
workflow_run_id: GitHub run ID OR null
payload_sha256: computed checksum OR null
status: VERIFIED_METADATA | USER_REPORTED | PENDING | HOLD
limitations: explicit caveat

## Current update's time evidence

record_date=2026-12-08
retrieval_exact_timestamp=NOT_EXPOSED_IN_AVAILABLE_RECEIPTS
processing_timestamp=NOT_EXPOSED
GitHub_commit_timestamp=USE_GITHUB_COMMIT_METADATA_AFTER_WRITE
workflow_timestamps=USE_GITHUB_ACTIONS_RUN_METADATA_AFTER_RUN
No invented exact timestamp or hash is permitted.

## Simulation semantics

Echo is a provenance and event-ledger metaphor. It does not indicate physical vibration, autonomous biological activity, real-time continuous execution or a living cell.
