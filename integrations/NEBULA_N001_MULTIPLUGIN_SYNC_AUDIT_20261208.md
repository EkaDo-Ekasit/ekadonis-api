# NEBULA N-001 — Multi-plugin synchronization audit

- Project: NEBULA N-001
- Root: 1co-TGPSC-Hold
- Target branch: n001-bridge-live
- Mode: RESEARCH_ONLY / SIMULATION_ONLY / NO_VERSION
- Policy: ADD_MORE_NEVER_ERASE / VERIFY_BEFORE_INTEGRATION
- Event time: GitHub commit timestamp is authoritative; connector retrieval occurred on 2026-12-08 (Asia/Bangkok).
- Parent: NEBULA_N001_CHROMOSOME_CROSSLINK_REGISTRY (existing registry; see research/chromosome-crosslink/).

## Connector inventory

| Connector | Observed result | Write status | Decision |
|---|---|---|---|
| GitHub | Repository accessible; target branch n001-bridge-live exists; push permission available | Authorized for append-only documentation on this branch | Update this audit and linked evidence files only; never write main |
| Supabase | One organization is visible; project listing returned zero projects | No database target available | HOLD: do not create a project, schema, table, or migration |
| Gmail | Search surfaced Supabase OAuth approval and welcome messages; no project-specific NEBULA evidence established | Read/search only for this task | Treat OAuth approval as connector authorization, not proof of a configured database |
| Outlook Email | Search for NEBULA, N001, chromosome returned zero messages | No write performed | No evidence found; do not infer absence of records outside searched mailbox/query |
| Project board | Vercel team board identity verified; General board has a general channel and no existing threads | User requested board update; post a new audit thread | Board post is a status mirror, not a database or live synchronization service |

## External evidence added

1. NCBI Genome Assembly Report documents stable assembly accessions, organism metadata, assembly name, sequence-level and chromosome metadata:
   https://www.ncbi.nlm.nih.gov/datasets/docs/v2/reference-docs/data-reports/genome-assembly/
2. NCBI Genome Sequence Report exposes chromosome names, sequence accessions, molecule type, sequence length, assembly unit, unplaced and unlocalized sequence counts:
   https://www.ncbi.nlm.nih.gov/datasets/docs/v2/command-line-tools/using-dataformat/genome-data-reports/
3. NCBI Genome Reference Consortium FAQ distinguishes official assembly names from browser aliases and recommends accession-based identity:
   https://ncbi.nlm.nih.gov/grc/help/faq/
4. NCBI Genome assembly data model includes primary assembly and sequences not yet assigned to chromosomes:
   https://www.ncbi.nlm.nih.gov/datasets/docs/v2/policies-annotation/data-model/
5. Supabase breaking-change changelog: new public tables are not automatically exposed to Data API by default (effective enforcement from 2026-10-30); do not assume table exposure:
   https://supabase.com/changelog?types=breaking-change

## Cross-system and chromosome-room status

- Existing chromosome registry schema is present, but chromosome room inventory remains NOT_INVENTORIED_HOLD.
- No chromosome-room IDs, per-dataset species assignments, assembly accessions, source-file checksums, or feature coordinate records were available from the verified inventory in this audit.
- Therefore no biological cross-chromosome link is promoted to PASS.
- The companion matrix is a schema-only template; blank rows are intentional.
- Historical mm9 cardiac GEO audit values remain historical evidence only. The 1,004 JMJD3 MACS-only intervals remain HOLD; this update did not rerun that audit.
- BED intervals are 0-based half-open; GFF/GTF intervals are 1-based closed. Conversion requires explicit tested transforms and a declared assembly.

## Echo flow contract

1. DISCOVER: inspect existing repository, board, database, and mail connector results.
2. VERIFY: validate source identity, access, assembly, coordinate system, and lineage.
3. GAP: create only missing documentation/schema templates with unknowns held.
4. LINK: connect verified resources by stable IDs and exact file paths; never infer chromosome room identity.
5. ORDER: use source retrieval time when available and GitHub commit time as authoritative ingestion time. Do not fabricate sequential timestamps.
6. ECHO: mirror the audit summary to the project board and GitHub.
7. REVIEW: read back written files and board post; tests and workflows must be reported with their actual statuses.

## Explicit limits

- No Supabase project was visible; no Supabase database changes were made.
- No emails were sent, forwarded, moved, labeled, or deleted.
- No autonomous polling, cross-account synchronization, or all-room runtime activation is claimed.
- No biological experiment, cell synthesis, vesicle delivery, or hardware command occurred.
- No commit to main.
- Unknown or conflicting evidence remains HOLD.

## Related files

- research/chromosome-crosslink/NEBULA_N001_CHROMOSOME_CROSSLINK_REGISTRY.json
- research/chromosome-crosslink/CHROMOSOME_ROOM_TEMPLATE.txt
- research/chromosome-crosslink/CHROMOSOME_ROOM_CROSSLINK_MATRIX.tsv
- research/chromosome-crosslink/EXTERNAL_ASSEMBLY_METADATA_EVIDENCE_20261208.md
