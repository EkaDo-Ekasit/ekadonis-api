# RAK KAEW TIME-TRACE
Status: SIMULATION_ONLY / OFFLINE RESEARCH PROTOTYPE / NO_VERSION
Project: NEBULA N-001
Policy: ADD_MORE_NEVER_ERASE · VERIFY_BEFORE_INTEGRATION
Default permission: HOLD

## Purpose
Track public-source event dates and times associated with Rakkaew Foundation pages, preserving the source claim, its precision, observation time, local display zone, evidence state, and append-only integrity chain. This is an independent research prototype, not a Foundation system and not an official record.

## Verified public-source scope
The official website describes the Rakkaew–Enactus program as experiential university learning and community development aligned with sustainable development goals. Its homepage exposes a News & Activities section with dated entries. Sources:
- https://www.rakkaew.org/
- https://www.rakkaew.org/our-project/
- https://www.rakkaew.org/category/news-activities/

A search-index snapshot showed an Enactus Thailand National Exposition 2026 entry dated 29/09/2026 15:11, while an opened homepage snapshot showed a 2025 news list including Enactus World Cup 2025 (29/09/2025 11:35), a donation announcement (07/08/2025 10:38), and a Chulalongkorn University result (27/06/2025 14:32). Treat these as separate observed snapshots until the source page is rechecked; do not overwrite one with the other. See `SOURCE_REGISTER.txt`.

## Time model
Each record separates:
- `source_time`: exact date/time string supplied by the source; nullable.
- `source_time_precision`: UNKNOWN, DATE, or DATETIME. Date-only records never receive an invented time.
- `source_time_utc`: normalized UTC only when the source supplied an explicit timezone offset.
- `observed_at_utc`: when the local tool observed the record.
- `recorded_at_utc`: when the record was appended.
- `display_timezone`: default Asia/Bangkok; the original source value is retained.

A timestamp is not proof of source identity or that an event occurred. Hash chaining detects edits to the local ledger but is not a digital signature.

## Time-number experiment
The earlier concept is preserved as a separate simulation:
- 180°: add 720 minutes modulo 1440 (+12 hours).
- 90°: add 360 minutes modulo 1440 (+6 hours).
- Reverse each offset and compare with the original HH:MM.
- Every output is labelled SIMULATION_ONLY.

These are arithmetic rotations of a 24-hour dial, not corrections to real source timestamps. They do not alter `source_time`. Color/letter encoding and the finite-field curve expression `y² = x³ + 7` remain HOLD until a complete, testable mapping is specified. They are not used as cryptographic authentication.

## Files
- `rakkaew_time_trace.py`: standard-library CLI, append-only JSONL ledger, timestamp normalization, time-number simulation, SHA-256 chain verification.
- `schema/record.schema.json`: record contract.
- `tests/test_rakkaew_time_trace.py`: deterministic tests.
- `SOURCE_REGISTER.txt`: external source observations and conflict notes.
- `TIME_NUMBER_RULES.tzm`: compact model contract.

## Run
```bash
python research/rakkaew_time_trace/rakkaew_time_trace.py simulate --time-number 15:11
python research/rakkaew_time_trace/rakkaew_time_trace.py record \\
  --ledger rakkaew-events.jsonl \\
  --source-url https://www.rakkaew.org/ \\
  --source-title "Rakkaew Foundation official homepage" \\
  --event-title "Sample event title" \\
  --source-time "2026-09-29T15:11:00+07:00" \\
  --evidence-status SOURCE_OBSERVED
python research/rakkaew_time_trace/rakkaew_time_trace.py verify --ledger rakkaew-events.jsonl
python -m unittest research.rakkaew_time_trace.tests.test_rakkaew_time_trace -v
```

No network crawling is performed. Records are manually sourced. Default permission is HOLD. No mail, calendar, finance, travel, media, or third-party system is contacted. No automatic writeback to the Foundation is permitted.

## Acceptance gates
1. Source URL and page identity recorded.
2. Exact source text/time and precision preserved.
3. Explicit timezone required for datetime normalization.
4. Conflicting snapshots remain separate and marked CONFLICT/HOLD.
5. Time-number round trips pass without changing source time.
6. Ledger sequence and SHA-256 chain verify.
7. Independent confirmation is required before CORROBORATED.
8. Any external integration requires explicit authorization from the relevant owner.

## Status
Implemented as an offline GitHub branch prototype. Not connected to Rakkaew Foundation, not a live monitor, not automatically crawling, not an official Foundation system, and not deployed.
