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


## G01 Echo Data Symphony — public H5AD/CSV source intake (2026-12-08)

- [G01 Cardiac Data Intake room](data/README.md)
- [HESTА human Stereo-seq H5AD intake/QC](data/hesta/README.md)
- [MELA mouse lineage and S2–S4 CSV intake/QC](data/mela/README.md)
- [Machine-readable public dataset register](data/manifests/G01_PUBLIC_DATASET_REGISTER_2026-12-08.json)
- [G01 Data Symphony literature synthesis](data/literature/G01_DATA_SYMPHONY_RESEARCH_2026-12-08.md)
- [Offline manifest validator](data/tools/validate_g01_manifest.py)
- [Manual GitHub Actions manifest audit](../../.github/workflows/g01-data-manifest-audit.yml)
- State: SOURCE DISCOVERY RECORDED; H5AD/CSV/GEF/FASTQ bytes not downloaded; SHA-256 not computed; biological reanalysis not run.

## G01 Echo Symphony — HESTA SAN × MELA × Maternal–Fetal Circadian Axis

- [Integrated evidence capsule](data/literature/G01_HESTA_MELA_MATERNAL_FETAL_CLOCK_2026-12-08.md) — HESTA CS17 SAN, zebrafish orthologue perturbation, MELA PEtracer and fetal clock evidence distinctions.
- [G01 source register](data/manifests/G01_PUBLIC_DATASET_REGISTER_2026-12-08.json) — appended MELA and maternal/fetal circadian literature resources.
- Evidence boundary: HESTA SAN functional CRISPR evidence is from zebrafish orthologues; MELA subtype IDs remain USER_REPORTED; fetal-heart transcript abundance is not proof of 24-hour oscillation.
- No raw data download, analysis execution or external synchronization claimed.


## Cardiac regulatory network append — G01-TC-017 / RUN017

- [Cardiac regulatory network evidence update](CARDIAC_REGULATORY_NETWORK_ISL1_NKX2_5_GATA4_BAF_RUN017_2026-12-09.md)
- [Heart Room System Upgrade receipt](HEART_ROOM_SYSTEM_UPGRADE_G01_TC_017_2026-12-09.md)
- New evidence ontology separates protein interaction, DNA occupancy, co-occupancy, chromatin accessibility, enhancer marks/function, RNA expression, perturbation response and lineage/fate.
- Reconciles ISL1/NKX2.5/GATA4 context-dependent co-occupancy with locus-specific ISL1/NKX2-5 competition; keeps BAF60C from being mislabeled as the obligatory ISL1–BRG1 bridge.
- RESEARCH_ONLY / SIMULATION_ONLY; no raw data download or reanalysis, experiment, clinical validation, live sync or deployment.


## Cardiac genome trace append — G01-TC-018 / RUN018

- [Cardiogenesis genome trace](CARDIOGENESIS_GENOME_TRACE_RUN018_2026-12-09.md)
- [Heart Room System Upgrade receipt](HEART_ROOM_SYSTEM_UPGRADE_G01_TC_018_2026-12-09.md)
- Adds staged tracking from gastrulation/TBXT-EOMES through MESP1, chromatin priming, FHF/SHF, heart tube, chamber and specialized cardiac lineages.
- Separates lineage ancestry, cell state, spatial location, chromatin, enhancer function and perturbation evidence.
- MELA lineage atlas and 2025 human fetal spatial atlas are complementary resources, not interchangeable evidence.
- RESEARCH_ONLY; no raw dataset download/reanalysis, clinical validation, live sync or deployment claimed.


## Cross-linked network append — G01-TC-019 / RUN019

- [Cross-linked cardiac genome–regulome–lineage–ATP network](CARDIAC_CROSSLINKED_GENOME_REGULOME_ATP_NETWORK_RUN019_2026-12-09.md)
- [System upgrade receipt](HEART_ROOM_SYSTEM_UPGRADE_G01_TC_019_2026-12-09.md)
- Adds typed edges across cis-regulation, chromatin, TFs, lineage, metabolism/ATP flux and organ phenotype.
- Distinguishes evidence classes and confidence per edge; separates biological ATP measurements from KERR-ATP-ENERGY simulation variables.
- Literature synthesis only; no raw omics/metabolomics analysis or computed graph claimed.


## Cardiogenesis System Map — G01-TC-020 / RUN020

- [System map source (Mermaid)](CARDIOGENESIS_SYSTEM_MAP_RUN020_2026-12-09.mmd)
- [Research synthesis and source ledger](CARDIOGENESIS_SYSTEM_MAP_RESEARCH_RUN020_2026-12-09.md)
- [System upgrade receipt](HEART_ROOM_SYSTEM_UPGRADE_G01_TC_020_2026-12-09.md)
- Map layers: genome/cis → chromatin → regulation → lineage/spatial niches → metabolism/ATP flux → cardiac structure/function.
- Adds 2026 human fetal multiomic and spatial evidence; keeps postnatal mouse and hiPSC model evidence separately labelled.
- Documentation/map source only; no raw-data graph computation or live sync.


## Expanded Cardiogenesis Research Atlas — G01-TC-021 / RUN021

- [Expanded 14-module research atlas](CARDIOGENESIS_EXPANDED_RESEARCH_ATLAS_RUN021_2026-12-09.md)
- [System upgrade receipt](HEART_ROOM_SYSTEM_UPGRADE_G01_TC_021_2026-12-09.md)
- Expands the initial four gene clusters into 14 research modules, including early human spatial multi-omics, fetal multiome niches, time-resolved CRISPR perturbation, valves, OFT, epicardium, coronary vasculature, conduction and bioenergetics.
- Literature synthesis only; raw datasets not downloaded/reprocessed; causal graph not yet validated.


## Whole-organism Symphony Audit — G01-TC-023 / RUN023

- [Organ-system symphony audit](ORGAN_SYSTEM_SYMPHONY_AUDIT_RUN023_2026-12-09.md)
- [Bidirectional organ-system map](ORGAN_SYSTEM_SYMPHONY_MAP_RUN023_2026-12-09.mmd)
- [System upgrade receipt](HEART_ROOM_SYSTEM_UPGRADE_G01_TC_023_2026-12-09.md)
- Extends the living-heart model to heart↔lung, kidney, brain, liver, gut, bone, muscle/adipose and immune/lymphatic axes, plus cardiac mitochondrial energy and ion homeostasis.
- Audit snapshot: global registry 263 nodes / 175 relationships / 135 sources; local six-room files 113 node entries / 263 edge records. Reconciliation gaps and stale audit scope are documented; no edge was deleted or auto-promoted.


## Whole-organism Symphony Audit — G01-TC-023 / RUN023

- [Organ-system symphony audit](ORGAN_SYSTEM_SYMPHONY_AUDIT_RUN023_2026-12-09.md)
- [Bidirectional organ-system map](ORGAN_SYSTEM_SYMPHONY_MAP_RUN023_2026-12-09.mmd)
- [System upgrade receipt](HEART_ROOM_SYSTEM_UPGRADE_G01_TC_023_2026-12-09.md)
- Extends the living-heart model to heart↔lung, kidney, brain, liver, gut, bone, muscle/adipose and immune/lymphatic axes, plus cardiac mitochondrial energy and ion homeostasis.
- Audit snapshot: global registry 263 nodes / 175 relationships / 135 sources; local six-room files 113 node entries / 263 edge records. Reconciliation gaps and stale audit scope are documented; no edge was deleted or auto-promoted.
