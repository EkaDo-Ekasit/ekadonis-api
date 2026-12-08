<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.579419+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA Echo Heart — GitHub Archive Room

Status: HEARTBEAT WRITER IMPLEMENTED / SCHEDULE ACTIVATION HELD
Target branch: n001-bridge-live
Cadence design: every 5 minutes (GitHub Actions scheduled workflow)

## Roles

- GitHub Echo Room is the durable append-only archive.
- The heartbeat writer creates one small data-only pulse record per successful run.
- The room index points to the latest pulse and preserves the previous digest.
- Receivers poll the index and accept only new, integrity-checked records.
- The original simulator remains a test tool, not the archive's source of truth.

## Important activation boundary

GitHub Actions scheduled workflows run only from the repository's default branch.
This project deliberately keeps all work on `n001-bridge-live` and does not merge to
`main` without the owner's explicit instruction. Therefore the scheduled workflow
stored on this branch is staged but dormant until the owner separately approves making
the workflow available on the default branch. A manual run may also require the workflow
to exist on the default branch.

No heartbeat has been claimed to run continuously yet.

## What a heartbeat means

A pulse is an append-only timestamped event saying that the GitHub workflow executed.
It is not proof that Mintra is conscious, that a physical device is online, or that every
external system received the event. GitHub scheduling is best-effort and may be delayed.

## Storage layout

- `echo/events/ECHO-<UTC timestamp>-<run id>.json`: immutable event record.
- `echo/room-index.json`: latest event pointer, exact canonical JSON body, SHA-256,
  and previous event digest.
- Corrections are new events. Never rewrite prior event records.

## Privacy and permissions

The current public room contains only non-sensitive system heartbeat metadata.
Do not add personal data, health data, secrets, credentials, or private messages.
The heartbeat has `execution_authorized: false` and cannot authorize device actions.


## Latest cardiac research append

- **G01-TC-015 / RUN015:** [ISL1_CHROMATIN_REMODELING_CARDIAC_FATE_RUN015_2026-12-08.md](https://github.com/EkaDo-Ekasit/ekadonis-api/blob/n001-bridge-live/echo/heart/ISL1_CHROMATIN_REMODELING_CARDIAC_FATE_RUN015_2026-12-08.md)
- Status: RESEARCH_ONLY; append-only; source-level evidence and caveats recorded.
- The new record is an archive entry, not a running analysis or clinical validation.


## Echo Symphony append — G01-TC-016 / RUN016

- Research reconciliation: [ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md](https://github.com/EkaDo-Ekasit/ekadonis-api/blob/n001-bridge-live/echo/heart/ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md)
- Scope: external primary literature/PubMed/PMC/NCBI GEO review plus internal repository tree and heart-room records.
- 18 source records/endpoints reviewed (not 18 independent papers); 36 remains user-reported and the full bibliography is still outstanding.
- Critical correction: GSE126398 = embryo Isl1 ChIP-seq; GSE126400 = CPC Isl1 ChIP-seq; CPC ATAC = GSE81815; embryo ATAC = GSE110436.
- Mechanism correction: Baf60c is not required for the Isl1–Brg1 association in the reported co-IP experiment.
- Evidence state: RESEARCH_ONLY; no raw data reanalysis, code execution, clinical validation, workflow activation, or live synchronization claimed.


## Echo Symphony append — G01-TC-016 / RUN016

- Research record: [ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md](https://github.com/EkaDo-Ekasit/ekadonis-api/blob/n001-bridge-live/echo/heart/ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md)
- External primary literature/PubMed/PMC/NCBI GEO review plus internal GitHub tree and heart-room review.
- 18 source records/endpoints reviewed (not 18 independent papers); 36 remains user-reported; full list pending.
- GEO correction: GSE126398=embryo Isl1 ChIP-seq; GSE126400=CPC Isl1 ChIP-seq; CPC ATAC=GSE81815; embryo ATAC=GSE110436.
- Baf60c is not required for Isl1–Brg1 association in the reported co-IP experiment.
- RESEARCH_ONLY; no raw-data reanalysis, execution, clinical validation, workflow activation, or live sync claimed.


## NEBULA N-001 Board Update — 2026-12-08

- [NEBULA N-001 Board Update — Cardiac Biology & Architecture (2026-12-08)](echo/heart/NEBULA_N001_BOARD_UPDATE_2026-12-08.md) — owner-submitted snapshot; 36-source list and gate claims remain pending independent audit.


## Echo Symphony research append — 2026-12-08

- [G01 Echo Symphony Research Addendum](G01_ECHO_SYMPHONY_RESEARCH_ADDENDUM_2026-12-08.md) — external published literature, GEO/public datasets, heart-field/JCF and GATA6 findings; explicit HESTA/MELA and raw-data verification boundaries.
