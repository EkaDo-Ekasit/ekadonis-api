## TIME-CELL ECHO VESICLE — portable event capsule

- [Capsule specification and operator guide](vesicle/time-cell-echo/README.md) — versionless, SIMULATION_ONLY time-provenance envelope; default HOLD; no self-propagation or unauthorized external writes.
- [Build receipt and artifact digest](vesicle/time-cell-echo/BUILD_RECEIPT.md) — GitHub Actions run `47949207667` passed tests, ZIP packaging and upload.
- [Event JSON Schema](vesicle/time-cell-echo/schema/echo-event.schema.json)
- [Offline Python ledger and SHA-256 chain verifier](vesicle/time-cell-echo/time_cell_echo.py)
- [Integrity tests](vesicle/time-cell-echo/tests/test_time_cell_echo.py)
- [GitHub Actions test/package workflow](.github/workflows/time-cell-echo-vesicle.yml) — portable artifact `time-cell-echo-vesicle`, ID `16116339757`, SHA-256 `f12f083b9876677e5d4329c84169a27ba5537e5796c9f010dd1d012ef65c0fa1`.

## RUN033 live status — 2026-12-08

- Run #1 (`47948043764`) is INCOMPLETE: `chip_rep1` failed during ENA FASTQ download with curl exit 56 / TLS unexpected EOF for `SRR8558630.fastq.gz`, before checksum, alignment or peak-calling validation. No artifact was uploaded for that job.
- Run #8 (`47948336448`) had no jobs or artifacts visible at the latest check.
- [RUN033 execution receipt](echo/heart/isl1-epigenetic-regulatory-mechanism/symphony-run033/RESULTS_RUN033.md) records the failure and retry requirements. Raw-read reproduction remains NOT COMPLETED; no biological conclusion is drawn from this transport failure.


<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.532821+07:00; TIMEZONE=Asia/Bangkok -->
# NEBULA N-001 — GitHub Heart

**Canonical project repository:** `EkaDo-Ekasit/ekadonis-api`  
**Working branch:** `n001-bridge-live`  
**Default branch:** `main` — do not modify or merge without explicit owner approval.  
**Root:** `1co-TGPSC-Hold`  
**Version policy:** `NO_VERSION`  
**Change rule:** `ADD_MORE_NEVER_ERASE`

This repository is the canonical, inspectable project record for NEBULA N-001: research provenance, room/module/node registers, permission governance, specifications, source artifacts, tests, CI evidence and append-only history.

It is the project's architectural "heart"; it is not by itself an always-on runtime, an autonomous agent, a universal credential, or a bridge to every external service or physical device.

## Latest NEBULA board update

- [NEBULA N-001 Board Update — Cardiac Biology & Architecture (2026-12-08)](echo/heart/NEBULA_N001_BOARD_UPDATE_2026-12-08.md) — owner-submitted snapshot; 36-source list and gate claims remain pending independent audit.

## ISL1 Gao 2019 raw-read reproduction — RUN033

- [RUN033 protocol and provenance](echo/heart/isl1-epigenetic-regulatory-mechanism/symphony-run033/README_RUN033.md) — four-replicate FASTQ checksum, mm9 alignment, MACS14 peak calling, blacklist filtering, replicate consensus and coordinate-level audit. Raw reprocessing status is determined only by the GitHub Actions run and its artifacts; no forced 42% threshold.
- [RUN033 replicate manifest](echo/heart/isl1-epigenetic-regulatory-mechanism/symphony-run033/REPLICATE_MANIFEST_RUN033.json)
- [RUN033 workflow](.github/workflows/isl1-raw-reproduction-run033.yml)


- [G01 Echo Symphony Research Addendum (2026-12-08)](echo/heart/G01_ECHO_SYMPHONY_RESEARCH_ADDENDUM_2026-12-08.md) — external literature/public database review, repository reconciliation, and explicit HESTA/MELA verification holds.

## Start here

1. [NPC-ENGINE — versionless coordination and time provenance](docs/NPC_ENGINE_VERSIONLESS_TIME_PROVENANCE.md) — NO_VERSION policy, source/discovery/receipt timestamps, TTL, corroboration, supersession and retraction.
2. [Versionless room/time registry](npc/rooms/versionless-room-time-registry.json) — stable room labels, time-zone policy and explicit connection state.
3. [NPC Pheromone Communication Network — research and design specification](docs/N001_NEBULA_PHEROMONE_COMMUNICATION_NETWORK_2026-12-07.md) — ant-inspired stigmergy, local/global routing, security, feedback and lineage.
4. [NPC signal envelope schema](npc/schema/npc-envelope-0.1.schema.json) — retained compatibility artifact.
5. [NPC offline simulator](simulator/npc_pheromone_simulator.py) — deterministic, credential-free local processing.
6. [NPC versionless engine](simulator/npc_versionless_engine.py) — offline timestamp-aware event processing.
7. [NPC engine unit tests](tests/test_npc_versionless_engine.py) — time provenance, expiry, corroboration, relation lineage and HOLD checks.
8. [BDMS Heart Network × NPC Pheromone Flow Research](docs/BDMS_HEART_NETWORK_NPC_PHEROMONE_RESEARCH.md) — aggregate service-flow graph and stigmergy-inspired simulation research.
9. [BDMS Heart × NPC offline/online reconciliation](docs/BDMS_HEART_NPC_OFFLINE_ONLINE_RECONCILIATION.md) — offline capture, reconnect re-check, backfill, idempotency, provenance and HOLD rules.
10. [BDMS Heart Network Observatory](docs/BDMS_HEART_NETWORK_OBSERVATORY.md) — network-wide parallel public heart-center research across all BDMS brands.
11. [BDMS heart-center registry](research/bdms/heart_centers.json) — facility, department, public services and source provenance.
12. [BDMS heart snapshot archive](research/bdms/heart_snapshots.jsonl) — append-only facility-level observations.
13. [BDMS heart change ledger](research/bdms/heart_changes.jsonl) — append-only material facility-level changes.
14. [BDMS snapshot schema](research/bdms/heart_snapshot.schema.json) — data contract and room responsibilities.
15. [BDMS research data rules](research/bdms/README.md) — capture, evidence and privacy boundaries.
16. [BDMS-NPC Satellite & Geospatial Observatory](docs/BDMS_NPC_SATELLITE_GEO_OBSERVATORY.md) — satellite/geospatial context, approved aggregate clinic demand, source catalogue and privacy gates.
17. [Legacy physician-schedule research note](docs/BDMS_PHYSICIAN_SCHEDULE_RESEARCH.md) — retained historical scope note; superseded for the heart observatory by the facility-level policy.
18. [GitHub Heart & Delegated Authority Charter](docs/NEBULA_GITHUB_HEART_AUTHORITY_GOVERNANCE_2026-12-07.md) — owner authority, delegated scope, action permissions and safety invariants.
19. [G01 sLPM FOUND / NOT FOUND Research Update](docs/G01_sLPM_FOUND_NOT_FOUND_RESEARCH_UPDATE_2026-12-07.md) — internal/external search results and pending evidence.
20. [G01 sLPM PEtracer / HESTA record](docs/G01_sLPM_PEtracer_HESTA_2026-12-07.md) — lineage/spatial research record.
21. [G01 sLPM S2-S4 / HESTA crosswalk audit](docs/G01_sLPM_PEtracer_S2-S4_HESTA_CROSSWALK_AUDIT_2026-12-07.md) — crosswalk audit.
22. [G01 sLPM GATA6 addendum](docs/G01_sLPM_GATA6_CROSSWALK_ADDENDUM_2026-12-07.md) — GATA6 evidence boundaries.
23. [NPC × G01 Symphony research update](docs/NPC_G01_SYMPHONY_RESEARCH_UPDATE_2026-12-07.md) — internal/external research, HESTA, GATA6, stigmergy, evidence boundaries and next tasks.
24. [NPC × G01 public source register](research/npc/npc_g01_public_source_register.json) — machine-readable public references and verification states.

## Operating model

`SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD`

- Read and research only within available public/connected scopes.
- Routine additive documentation and reversible in-scope work may be committed to `n001-bridge-live` under the owner's standing delegation.
- External side effects, third-party writes, publishing, deployments, financial actions, device control and destructive operations require their own scoped authorization.
- Preserve original sources and lineage. Do not silently overwrite or delete.
- Never put secrets, access tokens, credentials, or sensitive personal data in this public repository.
- Label findings `SOURCE_VERIFIED`, `GITHUB_OBSERVED`, `USER_REPORTED`, `SIMULATION_ONLY`, `PENDING`, `NOT_FOUND_IN_SCOPE`, `NOT_QUERIED`, or `HOLD` as appropriate.

## Current integration boundaries

- GitHub branch access and CI are connected through the authorized GitHub integration.
- CI tests/builds run in hosted runners; a successful firmware build does not mean a physical device is connected or controlled.
- Gemini runtime, NotebookLM synchronization, Mintra archive synchronization and physical hardware operation must each be independently verified; do not infer them from source files or this repository.
- BDMS Heart Network Observatory has a facility-level baseline for Bangkok Heart Hospital, a room registry, snapshot schema and append-only snapshot/change ledgers. A daily flexible public-source review task is active in ChatGPT (approx. 08:00 Asia/Bangkok); it has not run yet and is not continuous monitoring. No live BDMS API or authenticated EPMS connection is configured. Legacy physician-schedule CSV ledgers remain separate and are not used as the heart observatory's data store.
- Legacy root `index.js` has a Python/Node runtime mismatch with `package.json` and is under HOLD pending isolated review. Do not run `npm start` until reviewed.

See the governance charter for the complete action matrix and current observed state.

## BDMS Observatory data packs

- [60-entry BDMS 3Q26 portfolio roster](research/bdms/bdms_network_facilities_3q2026.json) — issuer-listed numbered portfolio entries, ownership, structured beds and source reconciliation.
- [60-facility heart-service coverage worklist](research/bdms/heart_center_coverage_60.json) — facility-level verification queue; NOT_ASSESSED does not mean no service.
- [Facility geospatial enrichment queue](research/bdms/facility_geospatial_queue.json) — coordinate verification queue; no coordinates fabricated.
- [Clinic demand synthetic fixture](research/bdms/clinic_demand_synthetic_fixture.jsonl) — test data only, not actual patient or clinic volumes.
- [Satellite layer catalogue](research/bdms/satellite_layer_catalog.json) — documented GISTDA disaster data and NASA EOSDIS/HLS entry points.
- [BDMS network data audit](research/bdms/BDMS_NETWORK_DATA_AUDIT_2026-12-07.md) — internal/external evidence, unresolved count discrepancies and missing-data ledger.

## ISL1 temporal-context symphony — RUN030

- [RUN030 research and assay-context rules](echo/heart/isl1-epigenetic-regulatory-mechanism/symphony-run030/README_RUN030.md) — Day-5 CPC and Day-7 mESC cardiac EB separation, Wang 2016 evidence limits and coordinate rules.
- [RUN030 dataset context manifest](echo/heart/isl1-epigenetic-regulatory-mechanism/symphony-run030/DATASET_CONTEXT_MANIFEST_RUN030.tsv) — assay, stage, build and join constraints.
- [RUN030 time/data symphony](echo/heart/isl1-epigenetic-regulatory-mechanism/symphony-run030/TIME_DATA_SYMPHONY_RUN030.tzm) — portable lineage and evidence state.
- [RUN030 pipeline](echo/heart/isl1-epigenetic-regulatory-mechanism/symphony-run030/pipeline_run030.py) and [GitHub Actions workflow](.github/workflows/isl1-symphony-run030.yml) — public GEO download provenance, mm9 BED coordinate checks, within-Day-7 ChIP interval overlap and artifact generation.
- [RUN030 initial status](echo/heart/isl1-epigenetic-regulatory-mechanism/symphony-run030/STATUS_RUN030.txt) — execution and evidence holds; see Actions artifact for observed results.


## ISL1 Gao 2019 reproducibility RUN032
- Reconciliation and exact replicate reproduction gate: [RUN032 results](echo/heart/isl1-epigenetic-regulatory-mechanism/symphony-run032/RESULTS_RUN032.md)
- Reproducibility workflow: [ISL1 Gao 2019 RUN032](.github/workflows/isl1-reproducibility-run032.yml)
- Current status: published Fig. 6c benchmark reconciled; raw replicate reprocessing remains HOLD.


## G01 public data intake — 2026-12-08

- [G01 cardiac data intake room](echo/heart/data/README.md) — HESTA human spatial data, MELA mouse lineage, literature, manifests, validation tools and receipts.
- [Public dataset register](echo/heart/data/manifests/G01_PUBLIC_DATASET_REGISTER_2026-12-08.json) — GEO accessions, species, assay, sample metadata and download/verification state.
- [G01 Data Symphony research synthesis](echo/heart/data/literature/G01_DATA_SYMPHONY_RESEARCH_2026-12-08.md) — published HESTA, Isl1, FHF/SHF, lineage and GATA6 data resources.
- [HESTА H5AD intake/QC plan](echo/heart/data/hesta/README.md) and [MELA lineage intake/QC plan](echo/heart/data/mela/README.md).
- [Offline manifest validator](echo/heart/data/tools/validate_g01_manifest.py) and [manual GitHub Actions audit workflow](.github/workflows/g01-data-manifest-audit.yml). Metadata validation only; no dataset download.

## G01 HESTA–MELA–Maternal/Fetal Clock evidence capsule

- [Integrated evidence capsule](echo/heart/data/literature/G01_HESTA_MELA_MATERNAL_FETAL_CLOCK_2026-12-08.md) — append-only synthesis for HESTA SAN, MELA PEtracer lineage and maternal–fetal circadian timing.
- Archived on `n001-bridge-live`; `main` remains untouched. No raw biological payloads were downloaded or analyzed by this update.

## System-wide chromosome cross-link and temporal Echo — 2026-12-08
- [Cross-link Echo specification](docs/N001_SYSTEM_WIDE_CHROMOSOME_CROSS_LINK_ECHO_2026-12-08.md) — internal/external research intake, human/mouse species firewall, sLPM-to-cardiac/vascular cross-links, nucleotide-level feature validation gates, ordered append-only temporal events, service capability and permission matrix. Specification only; no claim of always-on runtime or autonomous synchronization.

## NEBULA Heart & Time Symphony — upgrade board (2026-12-08)
- [System upgrade board](echo/heart/NEBULA_HEART_TIME_SYMPHONY_UPGRADE_2026-12-08.md) — refreshed internal/external evidence, HESTA/MELA species firewall, sLPM-to-heart/vascular/maturation cross-links, nucleotide verification gates, Temporal Echo ordering and connector action receipts.
- [Proposed Supabase schema](supabase/schema/nebula_heart_echo_proposed.sql) — source, biological node, typed cross-link, genomic feature, temporal event and action receipt tables. Design only; not applied.


## Thai encyclopedia research crosswalk — 2026-12-08
- [Volume 4 / 16 / 21 crosswalk addendum](echo/heart/NEBULA_HEART_TIME_SYMPHONY_ENCYCLOPEDIA_CROSSWALK_2026-12-08.md) — educational and archival cross-links to the cardiac research ontology; species firewall and nucleotide-validation HOLD retained.


## NEBULA Heart & Time Symphony — assembled architecture (2026-12-08)
- [Assembly record](echo/heart/assembly/NEBULA_HEART_TIME_SYMPHONY_ASSEMBLED_2026-12-08.md) — six-layer research architecture and connector permission boundaries.
- [Machine-readable system manifest](echo/heart/assembly/NEBULA_HEART_TIME_SYMPHONY_SYSTEM_MANIFEST_2026-12-08.json) — rooms, species firewall, temporal order, evidence classes and capability snapshot.
- [Proposed species-firewall SQL addendum](supabase/schema/nebula_heart_echo_firewall_addendum_proposed.sql) — design only; not applied to Supabase.


## NEBULA Discovery & Synthesis — read-only first pass

- [Architecture, scope and connector matrix](docs/NEBULA_DISCOVERY_SYNTHESIS_V1.md)
- [Room inventory tool](tools/nebula_discovery.py) — inventories paths and file counts in the current checkout only.
- [Source register schema](schemas/nebula-source-register.schema.json) — provenance and evidence-state fields.
- [Official GitHub platform research](research/platform/github/NEBULA_GITHUB_PLATFORM_RESEARCH_2026-12-09.md) and [machine-readable source register](research/platform/github/NEBULA_GITHUB_PLATFORM_SOURCES_2026-12-09.json).
- [Observed connector capability register](integrations/connector-capability-register.json) — session-level evidence and per-provider limits; not a persistent integration claim.
- [Discovery tests](tests/test_nebula_discovery.py)
- [GitHub Actions workflow](.github/workflows/nebula-discovery.yml) — manual / pull-request run; uploads a read-only room inventory report.

Account-wide repository scanning and external-provider synchronization are NOT_CONNECTED until separately scoped read-only credentials and provider adapters are approved. No secrets, private message contents, personal records, or external writes are part of this workflow.


## DESI — Dark Energy Spectroscopic Instrument research system

- [DESI system specification](docs/DESI_SYSTEM_V1.md) — evidence pipeline, logical research rooms, privacy and reproducibility gates.
- [DESI research synthesis (2026-12-09)](research/desi/DESI_RESEARCH_SYNTHESIS_2026-12-09.md) — DR1/DR2 release distinctions, BAO, Lyman-alpha and Milky Way research tracks.
- [Official DESI source register](research/desi/DESI_SOURCE_REGISTER_2026-12-09.json).
- [DESI observation record schema](schemas/desi-observation-record.schema.json).
- [Read-only record audit tool](tools/desi_record_audit.py) and [tests](tests/test_desi_record_audit.py).
- [Manual / pull-request validation workflow](.github/workflows/desi-record-audit.yml).

The current contribution is documentation and metadata-validation scaffolding. No DESI spectra or catalog rows were downloaded; no paper was reproduced; no new scientific result is claimed. Account-wide repository content scans, GitHub Discussions enumeration and external board synchronization remain outside the verified scope.


## HIPPOCAMPUS — Memory & Learning Architecture

- [Hippocampus-inspired memory architecture](docs/HIPPOCAMPUS_MEMORY_ARCHITECTURE_V1.md) — append-only, provenance-first memory lifecycle, retrieval safeguards, privacy gates and logical research rooms.
- [Neuroscience research synthesis (2026-12-09)](research/hippocampus/HIPPOCAMPUS_RESEARCH_SYNTHESIS_2026-12-09.md) — episodic memory, DG pattern separation, CA3 pattern completion, CA1 comparison, context and consolidation.
- [Peer-reviewed source register](research/hippocampus/HIPPOCAMPUS_SOURCE_REGISTER_2026-12-09.json).
- [Memory record schema](schemas/hippocampus-memory-record.schema.json).
- [Read-only memory metadata validator](tools/hippocampus_memory_audit.py) and [unit tests](tests/test_hippocampus_memory_audit.py).
- [Manual / pull-request validation workflow](.github/workflows/hippocampus-memory-audit.yml).

This is a software knowledge-management analogy inspired by neuroscience, not a biological simulation or clinical system. Similarity-based retrieval is not proof; reconstructed details remain inferred until verified. No personal memory payloads or private account content were copied into this public repository.


## HIPPOCAMPUS — Cross-Provider Connectors

- [Cross-provider connector contract](connectors/hippocampus/CROSS_PROVIDER_CONNECTOR_CONTRACT.md) — privacy-first, provenance-first discovery and ingestion gates.
- [Connector capability snapshot](research/hippocampus/HIPPOCAMPUS_CONNECTOR_CAPABILITY_REGISTER_2026-12-09.json) — observed ChatGPT connector scope and limitations; not a live sync claim.
- [Ingest envelope schema](schemas/hippocampus-ingest-envelope.schema.json) — normalized, evidence-labelled source record contract.

Default mode is DISCOVERY_ONLY. No persistent cross-provider synchronization, scheduled ingestion, private payload export, or account-wide update is enabled by these files.

- [Connector protocol research](research/hippocampus/HIPPOCAMPUS_CONNECTOR_PROTOCOL_RESEARCH_2026-12-09.md) — official webhook and notification lifecycle/security references.

- [HIPPOCAMPUS room routing](docs/HIPPOCAMPUS_ROOM_ROUTING_2026-12-09.json) — conceptual M01–M06 mapping.
- [HIPPOCAMPUS account-wide integration scope](docs/HIPPOCAMPUS_ACCOUNT_WIDE_INTEGRATION_SCOPE_2026-12-09.md) — discovery status, limits and staged rollout.
- [HIPPOCAMPUS connector capability refresh](research/hippocampus/HIPPOCAMPUS_CONNECTOR_CAPABILITY_REFRESH_2026-12-09.json) — corrected provider observations.

- [HIPPOCAMPUS external research synthesis](research/hippocampus/HIPPOCAMPUS_EXTERNAL_RESEARCH_SYNTHESIS_2026-12-09.md) — neuroscience-informed memory design with W3C provenance requirements and explicit analogy boundaries.
