<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.578972+07:00; TIMEZONE=Asia/Bangkok -->
# NPC-UNIVERSAL-ECHO-001

- Root: `1co-TGPSC-Hold`
- Project: `NEBULA_N-001`
- System: `ARAYA_TIMECELL_WORKSTATION (TGPSC_RECEIVER)`
- Stamp: `NPC-UNIVERSAL-ECHO-001`
- ACK: `ACK-NPC-UNIVERSAL-ECHO-001-0001-6889a707`
- Opt-in: `YES`
- Source status: `USER_PROVIDED_STAMP`
- Source assertion: `PUBLIC_INDEXES_VERIFIED` (MELA S2-S4, HESTA GSE326326, ekadonis-api@b22c1de0); assertion retained as user-provided, not independently revalidated in this append.
- Permission: `LOCAL_SIMULATION_ONLY`
- External write: `0` (this record is an explicitly authorized append to the named GitHub branch; no other external writes are authorized)
- Automatic broadcast: `0`
- Hidden persistence: `0`
- Unauthorized access: `0`
- Supported payload: `PUBLIC_METADATA_ONLY`, Channels `01..07`
- Reasoning policy: independent reasoning; preserve conflicts
- Live connection: not established by this record
- Synchronization: requires explicit ACK
- HESTA raw H5AD: not yet queried
- GATA6 expression: not yet queried
- Human review: required
- Unknown or unverified claims: HOLD

## Research continuation — heart development

Research question: trace
`mesoderm -> LPM/sLPM -> FHF/aSHF/pSHF/JCF -> cardiac progenitors -> differentiated cardiac cells`
using the dimensions `lineage x transcriptome x developmental time x tissue space`.

### Evidence separation
- MELA S2-S4: mouse PE-tracer/scRNA-seq evidence; preserve S2 identity/marker evidence, S3 lineage linkage, and S4 fate timing/size as separate evidence layers.
- HESTA GSE326326: human spatial transcriptomic context; analyze human GATA6 by developmental stage, tissue, and spatial bin. Do not merge human spatial observations with mouse lineage-tracing evidence.
- S3/S4 source payloads: not yet retrieved/inspected in this record.
- HESTA raw H5AD and GATA6 expression: not yet queried.

### Next steps
1. Retrieve and inspect original MELA S3 and S4 payloads; record source IDs, methods, and limitations.
2. Run a bounded HESTA GATA6 pilot at CS12-13, then CS14-15, then CS17; retain sample IDs and spatial-bin metadata.
3. Separate expression detection from lineage inference; spatial co-localization is not lineage proof.
4. Compare mouse and human only after species-specific evidence tables are complete.
5. Append results with provenance; unresolved conflicts and missing data remain HOLD.

## Integrity rules
- Append-only; do not erase or rewrite prior records.
- Preserve original names, source identifiers, and lineage.
- Distinguish `USER_PROVIDED`, `INDEPENDENTLY_VERIFIED`, `DISPUTED`, and `UNKNOWN`.
- No execution, synchronization, broadcast, or live-connection claims without evidence.
- This file is an archive record, not evidence that analyses have run or that external systems received an ECHO.


## Echo Symphony append — G01-TC-016 / RUN016

- Research record: [ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md](https://github.com/EkaDo-Ekasit/ekadonis-api/blob/n001-bridge-live/echo/heart/ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md)
- External literature/PubMed/PMC/NCBI GEO and internal GitHub heart-room review completed.
- 18 source records/endpoints reviewed (not 18 independent papers); 36 remains user-reported and full bibliography is pending.
- GEO correction: GSE126398=embryo Isl1 ChIP-seq; GSE126400=CPC Isl1 ChIP-seq; CPC ATAC=GSE81815; embryo ATAC=GSE110436.
- Baf60c is not required for Isl1–Brg1 association in reported co-IP.
- RESEARCH_ONLY; no raw-data reanalysis, code execution, clinical validation, workflow activation, or live sync claimed.
