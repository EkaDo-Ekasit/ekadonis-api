<!-- ECHO_TIMESTAMP_EVENT=RUN034-RUN035-NUCLEOTIDE-ARTIFACT-READBACK; ECHO_TIMESTAMP=2026-12-08T18:24:12+07:00; TIMEZONE=Asia/Bangkok -->
# NEBULA N-001 — RUN034 / RUN035 nucleotide artifact readback

- Branch: `n001-bridge-live`
- Mode: RESEARCH_ONLY / SIMULATION_ONLY / NO_VERSION
- Policy: ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION
- Species firewall: Mus musculus and Homo sapiens remain separate; no cross-species coordinate joins or liftover.

## Mouse mm9 — RUN034 enhanced result

GitHub Actions run: [RUN034 #9 / 48047050790](https://github.com/EkaDo-Ekasit/ekadonis-api/actions/runs/48047050790) — SUCCESS.
Artifact: [n001-nucleotide-audit-run034](https://github.com/EkaDo-Ekasit/ekadonis-api/actions/runs/48047050790/artifacts/16162886927)
Artifact ZIP digest: `sha256:86e51337b8192315f5fbb300a0c037256dcc27b7916dbe5763f58612f6e149ea`.
Reference: Mus musculus, mm9 / NCBI37 / MGSCv37, `GCF_000001635.18`; 305 sequence accessions verified against the reference FASTA.

| Feature class | Audited | Exact reference-slice PASS | HOLD |
|---|---:|---:|---:|
| BED peaks | 41,063 | 41,063 | 0 |
| NCBI GFF3 gene intervals | 26,812 | 26,812 | 0 |
| FANTOM5 mm9 GRanges enhancers | 44,459 | 44,459 | 0 |

Additional positional results:
- Peak-to-FANTOM5 enhancer overlaps: 4,194 calculated positional overlaps.
- FOCS candidate enhancer-promoter rows: 47,971; exact enhancer-ID matches to the validated FANTOM5 IDs: 0. Keep these candidate links HOLD for integration; they are not sequence-validated target links.
- FANTOM5 enhancer sequence audit used GRanges native 1-based closed coordinates, converted explicitly to 0-based half-open intervals for reference slicing.
- FOCS raw interaction coordinates were not used for sequence slicing because the source README did not specify a safe coordinate convention.
- Peak/enhancer overlap is positional only; it does not prove enhancer activity, target-gene identity, or causality.
- Day5 CPC and Day7 EB contexts remain separate.
- GSE126400 Day5 CPC ISL1 ChIP remains HOLD: coordinate convention unresolved; zero coordinates interpreted.
- Historical 1,004 JMJD3 MACS-only intervals remain HOLD pending reconciliation.

## Human HESTA — RUN035 readback

GitHub Actions run: [RUN035 #1 / 48048390929](https://github.com/EkaDo-Ekasit/ekadonis-api/actions/runs/48048390929) — FAILURE because the audit intentionally exits non-zero when HOLD features exist; the artifact uploaded successfully.
Artifact: [n001-hesta-human-nucleotide-audit-run035](https://github.com/EkaDo-Ekasit/ekadonis-api/actions/runs/48048390929/artifacts/16162616795).
Reference: Homo sapiens, GRCh38.p12, `GCF_000001405.38`; dataset GSE326326, sample GSM9629291 (CS12-13, Embryo1, Section2). H5AD SHA-256: `318126a2af41ee9ff9830a81fc9551084e3b6a52a2d72aabb2089160dca60146`. NCBI GFF3 SHA-256: `a63e228d8b4746fbddd69bb93b98b55e6fb423f10221e5f1f5a6b5438ce7c773`. FASTA SHA-256: `b852310a1af86e1a525112a05bc574e732cc7288bbd6cdf13d65a6d9ccaaee92`.

| Feature class | Count |
|---|---:|
| H5AD features | 35,421 |
| Exact unambiguous feature-to-gene matches | 19,236 |
| Exact gene intervals verified against GRCh38.p12 | 19,236 |
| Unmatched or ambiguous features | 16,185 — HOLD |
| Reference sequence accessions | 594 |

This pipeline validates feature-ID-to-gene-annotation intervals only. HESTA spatial RNA provides no enhancer/ATAC/ChIP peak coordinates in this sample; no enhancer or peak coordinates were inferred. Unmatched/ambiguous identifiers were not promoted.

RUN035 #2 / 48048398751 was IN_PROGRESS at the 18:24:12 +07 snapshot; re-check before treating the human audit as finalized.

## Chromosome-level linking contract

The audited coordinate anchor is the assembly-specific RefSeq sequence accession (including chromosome and scaffold records), not an inferred room ID. The artifact contains per-feature sequence accession, interval, source line, coordinate convention, exact-slice status, and sequence SHA-256. Existing repository path inventory is not equivalent to chromosome-room IDs. `room_ids` remain NOT_INVENTORIED; do not invent them.

## Current holds and next steps

1. Reconcile GSE126400 coordinate convention from its primary source before parsing.
2. Resolve the 16,185 HESTA unmatched/ambiguous features with an explicitly justified identifier crosswalk; ambiguous matches stay HOLD.
3. Reconcile the 1,004 JMJD3 MACS-only intervals.
4. Resolve FOCS-to-FANTOM5 identifier mapping before accepting any candidate enhancer-promoter edge.
5. Build durable chromosome accession cross-link rows from artifact tables; preserve source IDs, file hashes, sample context and review receipts.
6. Keep all mouse and human streams isolated; no liftover or cross-species joins.

Artifact sequence hashes and interval-to-reference checks verify coordinate consistency, not biological function or causality. No wet-lab action, biological activation, autonomous runtime, or deployment is implied.


## RUN035 retry #2 final readback — 2026-12-08T18:27:57+07:00
- GitHub Actions [RUN035 #2 / 48048398751](https://github.com/EkaDo-Ekasit/ekadonis-api/actions/runs/48048398751) concluded FAILURE for the same explicit HOLD condition; artifact [16161009148](https://github.com/EkaDo-Ekasit/ekadonis-api/actions/runs/48048398751/artifacts/16161009148) uploaded successfully (ZIP digest `sha256:5a7fd974ba7c0d2d8f924a9c7117125726271f923ddbf6bfb4eb0ad6bb89e7ab`).
- Artifact JSON reproduces the same counts as #1: 35,421 H5AD features; 19,236 exact unambiguous feature-to-gene matches and exact GRCh38.p12 reference-slice PASS; 16,185 unmatched/ambiguous features remain HOLD; 594 reference sequence accessions. The retry does not clear any HOLD.
- Therefore RUN035 is reproducibly partial, not a clean full PASS. The nonzero workflow exit is an intentional guard against silently promoting unresolved feature IDs.
