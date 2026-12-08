# NEBULA N-001 retrospective integration architecture

STATUS: DESIGN_SPECIFICATION / SIMULATION_ONLY
VERSION: NO_VERSION | DATE: 2026-12-08 | POLICY: APPEND_ONLY

## Logical architecture
INPUT SOURCES (user records, public sources, published research, GitHub observations)
→ PROVENANCE GATE (identity, owner/issuer, publication/retrieval date, version)
→ CLAIM ATOMIZER (one falsifiable claim per record, exact wording, context, units)
→ EVIDENCE ENGINE (primary, peer-reviewed, preprint, secondary, user-reported)
→ PERMISSION / SAFETY GATE (privacy, authorization, destination, reversibility, risk)
→ ECHO EVENT ENVELOPE (event ID, parent ID, source ID, claim ID, X/Y/Z/T, timestamps)
→ ROOM ROUTER (C1–C6)
→ APPEND-ONLY ARCHIVE
→ VERIFICATION (read-back, static checks, CI and artifact receipts).

## Event envelope
event_id; parent_event_id; source_id; claim_id; original_id; event_time; published_at; retrieved_at; committed_at; timezone; x/y/z logical coordinates; t logical sequence; evidence_status; permission_status; action; lineage; integrity.
Only compute a hash from exact bytes using a reproducible tool. Do not treat X/Y/Z/T as physical coordinates unless measured. Preserve original timezone and add UTC as a separate normalized field.

## Evidence state machine
USER_REPORTED → SOURCE_LOCATED → SOURCE_CHECKED → CLAIM_SUPPORTED / PARTIAL / CONTRADICTED / NOT_ESTABLISHED.
UNKNOWN_SOURCE → HOLD. PERMISSION_PENDING → HOLD.
No promotion from search snippet to full-text verification; no promotion from simulation to VERIFIED_OPERATION.

## Room responsibilities
C1: intake, source wording and atomic claim extraction.
C2: public research discovery, source identity and retrieval metadata.
C3: compare independent sources, versions, units, methods and conflicts.
C4: methods, biomedical/legal safety, permission and risk.
C5: immutable archive, chronology, parent links and portable exports.
C6: GitHub commits, static validation, CI and artifact receipts.

## Research guardrails
Cardiac genomics: sample stage, species, genome build, assay, replicate and coordinate convention mandatory.
MDV/mitoEV: vesicle class, biogenesis, compartment, cargo and isolation method explicit.
Chemistry: compound identity, instrument, solvent, method, units and raw spectra required.
Legal: jurisdiction, statute version, court, case number, date and primary order required.
Public safety: issuing agency, alert type, affected area, time, threshold and CAP schema required.

## Non-goals
No biological life, consciousness, clinical product, wet-lab activity, physical vesicle synthesis, autonomous network, always-on process or external synchronization is asserted.
