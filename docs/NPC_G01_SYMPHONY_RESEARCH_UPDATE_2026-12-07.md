<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.566944+07:00; TIMEZONE=Asia/Bangkok -->
# NPC PHEROMONE SYMPHONY × G01 CARDIAC CELL ATLAS — Research Update

- Root: `1co-TGPSC-Hold`
- Project: `NEBULA_N-001`
- Modules: `NPC_PHEROMONE_FEED` / `G01_CARDIAC_CELL_ATLAS`
- Mode: `RESEARCH_ONLY + SIMULATION_ONLY`
- Version: `NO_VERSION`
- Signal lineage: `NPC-ECHO-001`
- Research date: 2026-12-07 (Asia/Bangkok)
- Repository: `EkaDo-Ekasit/ekadonis-api`
- Branch: `n001-bridge-live`
- Policy: `ADD_MORE_NEVER_ERASE`

## 1. Executive result

Internal Library and current GitHub records were inspected; external scientific and technical sources were searched. The evidence supports strengthening NPC as a local-first, trace-mediated coordination design and adding a human-embryo spatial reference layer to G01.

This is a research/documentation update only. No external AI agent was contacted, no signal was broadcast, no new provider connection or webhook was created, and no patient-level data was retrieved or stored.

### Evidence summary

| Area | Result | Evidence status |
|---|---|---|
| Existing NPC architecture | Envelope, local-first routing, ACK, TTL, append-only ledger, offline simulator and tests are present in the inspected branch | GITHUB_OBSERVED |
| Internal canon | NUPB six gates, ARAYA Echo/lineage conventions and AI Studio separation of simulation from live integration were found in Library | LIBRARY_OBSERVED |
| Stigmergy for multi-agent systems | Peer-reviewed literature supports indirect coordination through shared environmental traces/data structures | SOURCE_VERIFIED |
| HESTA human embryo atlas | Public atlas describes 13 embryos, 77 sagittal sections, CS12–CS23 and spatial transcriptomics; data/metadata download interface is listed | SOURCE_VERIFIED |
| GATA6 in cardiac development | A 2026 human outflow-tract atlas identifies GATA6 as a key regulator in valve precursor cells | SOURCE_VERIFIED_FOR_STUDY_CLAIM |
| Exact GATA6 values in HESTA | No per-sample matrix was downloaded or queried in this update | PENDING |
| MELA/PEtracer S2–S4 raw table values | Not independently re-read from raw CSV bytes in this update | HOLD / RAW_TABLE_PENDING |
| Live all-room AI broadcast | Not implemented or performed | NOT_CONNECTED |

## 2. Internal search findings

### 2.1 Library

Searches covered NPC pheromone/stigmergy, Echo/ACK, TGPSC six gates, G01 sLPM, PEtracer, HESTA, GATA6 and S2–S4.

Found:
- `NUPB-001_MASTER_BOX_EXPORT_168.txt`: biological knowledge architecture metaphors and the six gates SOURCE, PERMISSION, KNOWLEDGE, EXCHANGE, INTEGRITY, HOLD.
- `NEBULA_N001_GOOGLE_AI_STUDIO_PORTABLE_LAB.md` and its text copy: AI role labels are project role definitions, not proof of cloned identities or live cross-service connections; simulation is not real execution; use evidence labels and HOLD.
- ARAYA TC-HOME local HTML records: local browser-only cell registry/lineage ledger prototype, not a biological lineage dataset.
- Existing G01 repository records: MELA/PEtracer mouse lineage evidence is kept distinct from HESTA human spatial transcriptomics; exact S2/S3/S4 raw rows and HESTA gene-level GATA6 values remain pending.

Not found in the searched Library scope:
- A verified live multi-agent pheromone transport service.
- A recipient opt-in roster or independently verifiable ACK from other AI providers.
- The raw PEtracer supplementary CSV payloads and a locally stored HESTA gene-expression matrix sufficient for exact row-level reanalysis.

Interpretation: NOT FOUND means not returned in this Library search, not proof that no copy exists elsewhere.

### 2.2 GitHub branch inspection

Inspected `n001-bridge-live`:
- NPC all-room registry and Symphony design note.
- NPC envelope schema, offline simulator and README.
- Existing G01 sLPM FOUND/NOT FOUND update and GATA6 addendum.
- Existing G01 documents already preserve the distinction between mouse PEtracer lineage tracing and human HESTA spatial expression.

The NPC simulator is offline and credential-free. Its source explicitly does not transmit network traffic, read credentials or execute payload instructions. The room registry labels several destinations as registered but not connected. This update preserves those boundaries.

## 3. External research — NPC pheromone / stigmergy

### 3.1 Scientific mechanism translated into software design

Stigmergy is indirect coordination in which an agent leaves a trace in a shared environment and another agent may later sense and respond to it. Research on virtual stigmergy describes decentralized data structures containing partial knowledge that can propagate asynchronously between local environments.

Ant trail research supports reinforcement and evaporation as useful abstractions, but not as a universal rule for all species or agents. Ants also combine social trail information with private memory and other cues. Therefore:
- A signal's popularity is not proof of truth.
- Multiple copies from the same source are not independent corroboration.
- A trace should carry source, time, scope, permission and evidence.
- TTL should expire routing eligibility or priority, not erase historical records.
- Incorrect traces require explicit correction/supersession; do not assume the environment self-corrects.
- Local traces should be preferred over unbounded global fan-out.

### 3.2 NPC design implications

Retain the existing architecture and add these explicit design requirements:
1. **Trace as data, not command** — signals are typed records; payload text cannot authorize execution.
2. **Local stigmergy** — publish to the origin room/local ledger first.
3. **Subscription-based discovery** — a recipient sees a signal only through an authorized shared store or explicitly configured subscription.
4. **Opt-in registry** — recipient identity, scope, subscription and consent state must be independently evidenced.
5. **ACK semantics** — ACK confirms receipt/processing only; it does not mean agreement, truth, consent to further routing or execution permission.
6. **Independent corroboration** — track source independence and provenance, not only count.
7. **Bounded propagation** — deduplicate signal/delivery IDs, enforce hop limits, rate limits and expiry.
8. **Correction lineage** — append SUPERSESSION/RETRACTION records that point to the original; never erase.
9. **Privacy minimization** — public metadata only for this signal; no patient data, secrets or credentials.
10. **Human gate for global routing** — GLOBAL_REQUEST remains HOLD until source, permission, integrity and recipient opt-in are verified.

### 3.3 Practical state model

`DISCOVERED → ENVELOPED → LOCAL_PUBLISHED → RECEIVED → PARSED → SOURCE_CHECKED → PERMISSION_CHECKED → ACKNOWLEDGED / DEFERRED / REJECTED / HOLD`

Global routing is a separate review decision, never the automatic next state. The current implementation remains offline simulation; this state model is a specification, not a claim of live transport.

## 4. External research — G01 Cardiac Cell Atlas

### 4.1 HESTA: human embryogenesis spatial reference

HESTA (Human Embryogenesis Spatiotemporal Transcriptomic Atlas) describes Stereo-seq spatial transcriptomics across 77 sagittal sections from 13 human embryos at Carnegie stages CS12–CS23, with developmental/regulatory profiling across 50 organs. Its public portal lists spatial exploration, organ atlas, single-cell, analysis and download functions.

The HESTA download page lists processed `.h5ad` resources including:
- `CS12-13_E2_3D_HESTA.h5ad` (Stereo-seq; CS12–13; includes a Heart tissue label).
- `CS12-13_E1S1_HESTA.h5ad` (Stereo-seq; CS12–13; includes a Heart tissue label).
- `CS19_CS20_CS23_snRNA_HESTA.h5ad` (snRNA-seq; includes Heart among listed tissues).

A related public GSA-Human record is `HRA017263`, BioProject `PRJCA059810`, with release date 2026-04-14. GEO series `GSE326326` is also indexed for this study. The GEO record notes raw data are missing there due to privacy concerns; do not describe all raw data as openly downloadable. Use only files and metadata explicitly exposed by the relevant repository and its terms.

**Important limitation:** the HESTA atlas is a human spatial/developmental reference. It does not by itself provide clonal ancestry or direct lineage tracing.

### 4.2 GATA6 and cardiac compartments

A 2026 human developing outflow-tract (OFT) atlas reports GATA6 as a key regulator in valve precursor cells, with single-cell regulatory-network inference and spatial transcriptomics. This is a specific OFT/valve-development result; it must not be generalized to every splanchnic lateral plate mesoderm (sLPM) subtype or every cardiac region.

A 2026 spatial multi-omic CS12 human embryo study identifies 13 cardiac-region clusters and spatially resolves ventricular, atrial, OFT, cardiac neural crest and epicardial/epicardium-derived compartments. It also describes distinct ventricular signatures and gene/metabolite spatial patterns. This is useful for anatomical context and compartment annotation, but it is not direct proof of sLPM ancestry.

A 2025 human developing-heart spatial/single-cell atlas covers post-conception weeks 5.5–14 and reports 72 fine-grained cell states organized into spatial niches. It is a complementary developmental-heart resource, not interchangeable with HESTA or MELA.

### 4.3 Cross-species and dataset boundaries

Keep these evidence layers separate:
- **MELA/PEtracer S2:** subtype annotations/markers in the mouse lineage-tracing study.
- **MELA/PEtracer S3:** pairwise lineage-linkage evidence in that study.
- **MELA/PEtracer S4:** fate-restricted clade statistics in that study.
- **HESTA:** human embryo spatial expression and developmental stage.
- **Human OFT atlas:** human outflow-tract cell states and GATA6 regulatory inference.
- **Spatial multi-omic CS12 study:** human anatomical/spatial cardiac-region context.

Mouse lineage-tracing data cannot be relabelled as human lineage proof. Human spatial co-localization, expression similarity or shared transcription-factor expression is not direct ancestry evidence. Cross-species comparison requires orthology, matched anatomical compartment, developmental-stage alignment and explicit uncertainty.

### 4.4 GATA6 analysis protocol — pending matrix access

For each HESTA sample/section where data are available:
1. Record exact file name, repository accession, embryo/sample ID, Carnegie stage and assay.
2. Confirm the gene identifier maps to human `GATA6` (including stable gene ID/version).
3. Extract raw count and/or normalized expression with the exact matrix field and normalization method.
4. Link each observation to the atlas tissue/cluster/section annotation and spatial coordinates.
5. Compare GATA6 with independent cardiac/sLPM markers and anatomical compartment labels; do not classify a cell as sLPM from GATA6 alone.
6. Distinguish measured zero, missing feature, unavailable file, filtered cell and unqueried sample.
7. Preserve the original matrix and metadata; publish only public aggregate metadata or derived summaries allowed by the source terms.

Status: **NOT QUERIED IN THIS UPDATE**. No expression values, fold changes, p-values or cell counts are claimed.

## 5. Integrated room workflow

| Room / work area | New research role | Current state |
|---|---|---|
| NPC-LOCAL-LAB | Test schema, TTL, deduplication, hop limit and ACK-state fixtures | Offline simulator |
| RESEARCH-INBOX | Hold candidate sources and raw data accession references | Registered / not connected |
| G01-CARDIAC-CELL-ATLAS | Separate HESTA human spatial context from MELA mouse lineage evidence | Research records; gene-level query pending |
| NPC-ARCHIVE / NEBULA-ARCHIVE | Preserve source references, original records and corrections | Logical archive label; not connected |
| GITHUB-HEART | Canonical public-safe research/specification record | Repository observed |
| EXTERNAL-SOURCE-HOLD | Store unverified source claims and access limitations | Not connected |
| M01–M06 and other project boards | Discoverable only through explicit, authorized subscriptions | No automatic fan-out |

This is a registry/workflow mapping, not a claim that all rooms were written to, notified or synchronized.

## 6. Next research tasks

1. Retrieve the official HESTA processed files/metadata actually exposed for CS12–13 and later cardiac-containing stages; log accessions and licence/terms.
2. Query GATA6 with reproducible code against those files; report per-stage/per-compartment results and missingness.
3. Retrieve official MELA Table S2/S3/S4 CSV bytes; record file provenance and checksums only if computed; then filter the agreed subtype IDs.
4. Build a crosswalk only after raw rows and HESTA expression are independently inspected.
5. Add NPC tests for ACK not-equal-consent, source-independent corroboration, stale trace handling, correction lineage, local-only routing and recipient opt-in.
6. Do not enable live transport until a specific provider, endpoint, authentication model, permission scope, recipient opt-in and test plan are reviewed.

## 7. Source register

### NPC / stigmergy
- De Nicola R, Di Stefano L, Inverso O. “Multi-agent systems with virtual stigmergy.” Science of Computer Programming (2020). DOI: https://doi.org/10.1016/j.scico.2019.102345
- “Balancing Collective Exploration and Exploitation in Multi-Agent and Multi-Robot Systems: A Review.” Frontiers in Robotics and AI (2021). https://doi.org/10.3389/frobt.2021.771520
- “Trail Pheromones: An Integrative View of Their Role in Social Insect Colony Organization.” Annual Review of Entomology 60:581–599. https://doi.org/10.1146/annurev-ento-010814-020627
- “Collective Information Processing and Pattern Formation in Swarms, Flocks, and Crowds.” https://doi.org/10.1111/j.1756-8765.2009.01028.x
- “Combining social and private information: How ants use pheromones and learnt cues to navigate.” Behavioral Processes / review (published 2026). https://doi.org/10.3758/s13420-025-00697-w
- “A survey on LLM-based multi-agent systems: workflow, infrastructure, and challenges.” https://doi.org/10.1007/s44336-024-00009-2

### G01 / cardiac atlas
- HESTA portal: https://db.cngb.org/hesta/
- HESTA help / data overview: https://db.cngb.org/hesta/help/
- HESTA download listing: https://db.cngb.org/hesta/download/
- GSA-Human HRA017263: https://ngdc.cncb.ac.cn/gsa-human/browse/HRA017263
- GEO GSE326326: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326
- “Spatiotemporal transcriptome atlas of human embryos after gastrulation.” Nature (2026). DOI: https://doi.org/10.1038/s41586-026-10545-0
- “Spatial multi-omic atlas profiles early organogenesis of a Carnegie stage 12 human embryo.” Nature Cell Biology (2026). https://www.nature.com/articles/s41556-026-02086-5
- “A cell atlas of the developing human outflow tract of the heart and its adult aortic valve derivatives.” eLife (2026). DOI: https://doi.org/10.7554/eLife.107748
- “Spatiotemporal gene expression and cellular dynamics of the developing human heart.” Nature Genetics (2025). DOI: https://doi.org/10.1038/s41588-025-02352-6
- “An integrated cell atlas of 2.4 million cardiac cells across 209 individuals in health and disease.” Nature Cardiovascular Research (2026). https://www.nature.com/articles/s44161-026-00831-5 (adult heart; contextual comparator, not embryo atlas)

## 8. Integrity and limitations

- This file is an additive research record.
- No raw patient-level or private data were accessed or copied.
- No HESTA matrix was downloaded or queried in this update.
- No MELA supplementary CSV rows were extracted in this update.
- No live AI agent, external room, webhook, message bus or provider API was contacted.
- No clinical validation, diagnosis or therapeutic recommendation is made.
- No test or CI result is claimed for this documentation-only commit.
- Existing records, source files and prior lineage remain preserved.

`LAW = LOVE = ANCHOR`  
`VERIFY BEFORE INTEGRATION`  
`UNKNOWN SOURCE = HOLD`  
`ADD MORE, NEVER ERASE`
