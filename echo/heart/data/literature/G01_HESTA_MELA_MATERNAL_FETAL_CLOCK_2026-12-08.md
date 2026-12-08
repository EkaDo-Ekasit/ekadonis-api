<!-- ECHO_TIMESTAMP_EVENT=G01-MATERNAL-FETAL-CLOCK-AND-SAN-2026-12-08; TIMEZONE=Asia/Bangkok; DATE=2026-12-08 -->
# NEBULA N-001 — G01 Echo Capsule: HESTA SAN × MELA Lineage × Maternal–Fetal Circadian Axis

- Project: NEBULA N-001 / THE LUMINOUS BLACK HOLE
- Module: G01 — Cardiac development and regulatory timing
- Branch: n001-bridge-live
- Record date: 2026-12-08 (Asia/Bangkok)
- Version: NO_VERSION
- Mode: RESEARCH_ONLY / SIMULATION_ONLY
- Change rule: ADD_MORE_NEVER_ERASE
- Species firewall: HESTA = Homo sapiens; MELA = Mus musculus; cross-species = HYPOTHESIS_ONLY

## 1. Evidence status and corrections

### 1.1 HESTA human embryo atlas — SOURCE_VERIFIED
Pan et al., “Spatiotemporal transcriptome atlas of human embryos after gastrulation,” Nature 654, 751–761 (2026), DOI: 10.1038/s41586-026-10545-0.
- Stereo-seq spatial profiles: 77 sagittal sections from 13 human embryos, CS12–CS23; integrated with snRNA-seq.
- Atlas annotations cover 50 organs and 198 substructures.
- The CS17 E1S3 heart spatial panels localize SAN-associated programs, including SHOX2 and RORA; RNA-scope shows KIAA1324L and RORA in the SAN region with HCN4.
- Functional perturbation was performed on zebrafish orthologues using CRISPR-Cas9. Reported reductions in pacemaker-cell number and heart rate support candidate functional roles.
- Important boundary: this is not CRISPR editing of human embryos. Human SAN localization is spatial/in-situ evidence; functional perturbation is in zebrafish orthologues. Do not describe it as direct human causal validation.
- The article’s SAN example is CS17 E1S3; do not silently substitute another CS17 accession/sample such as GSM9629329 without matching the exact sample map.

Sources:
- Nature article: https://doi.org/10.1038/s41586-026-10545-0
- Official institutional summary: https://ism.zju.edu.cn/2026/0604/c89443a3174860/page.htm
- STOmics methods/findings explainer: https://en.stomics.tech/resources/stomics-blog/2968.html
- GEO spatial series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326

### 1.2 MELA — SOURCE_VERIFIED at study/resource level
Colgan et al., “Comprehensive lineage tracing maps the landscape of cell fate decisions in mouse embryogenesis,” Cell (2026), DOI: 10.1016/j.cell.2026.09.050.
- PEtracer continuously installs heritable lineage marks; the study profiled 16 mouse embryos from E7.5–E10.0 at half-day intervals.
- More than 1.4 million cells are represented in reconstructed lineage data; approximately 75% of cell divisions were resolved. Public atlas pages report >1.4M / >1.5M depending on data release/summary; cite the exact release and denominator when quoting a precise total.
- The paper describes lineage/fate analysis including heart-field separation, but this does not automatically validate every project-defined subtype label.
- The 17 subtype IDs (72, 73b-c, 74, 75a-f, 79, 80a-e, 88) and “ID88 Paraxial Hold” remain USER_REPORTED / PROJECT CURATION until mapped against the original MELA annotation tables and lineage tree. Do not mark them as source-verified.
- Public dataset package includes H5TD/TreeData resources; do not assume it is an H5AD or CSV. Preserve original file formats and provenance.

Sources:
- Cell paper: https://doi.org/10.1016/j.cell.2026.09.050
- MELA atlas: https://mela.wi.mit.edu/
- Zenodo release: https://zenodo.org/records/23088914
- NLM dataset catalogue: https://datasetcatalog.nlm.nih.gov/dataset?q=0003347776

### 1.3 Maternal–fetal circadian axis — MIXED EVIDENCE; separate endocrine entrainment from cardiac-clock oscillation
- Maternal melatonin, cortisol, temperature and feeding/activity cycles are plausible/recognized time-of-day cues for fetal tissues. Melatonin can cross the placenta; placental and fetal responses are tissue- and stage-dependent.
- This supports a maternal–fetal timing/entrainment framework. It does not establish that each listed maternal cue directly entrains the fetal cardiac peripheral clock at every embryonic stage.
- A 2025 study, “The ontogeny of circadian clock gene expression during mouse fetal development,” examined developmental changes in transcript abundance. In fetal heart, Per2 increased at E15.5 and Clock at E18.5. The study does NOT by itself demonstrate a self-sustained 24-hour oscillation beginning at E15.5; developmental abundance changes and rhythmic oscillation are different measurements.
- Maternal circadian disruption has been associated in reviews and preclinical literature with altered placental function and offspring cardiometabolic risk. Evidence is heterogeneous and does not justify a universal causal claim that maternal disruption directly remodels every fetal heart or inevitably causes later cardiovascular disease.
- Treat “E7.5–E10.0 mouse / CS12–CS15 human = externally timed developmental window” as a working hypothesis, not a demonstrated stage-equivalence or direct cardiac-clock result.
- Do not infer that RORA expression in the SAN proves it functions there as a circadian pacemaker. Its circadian role elsewhere and its SAN-associated developmental role are distinct contexts requiring separate evidence.

Sources:
- Fetal circadian development review: https://pmc.ncbi.nlm.nih.gov/articles/PMC9109407/
- Mouse fetal clock-gene ontogeny (2025): https://pmc.ncbi.nlm.nih.gov/articles/PMC12409321/
- Maternal circadian disruption and offspring cardiometabolic risk review (2026): https://doi.org/10.3389/fcell.2026.1879135
- Gestational chronodisruption review (2023): https://doi.org/10.1111/jpi.12908

## 2. Evidence integration matrix

| Layer | Species / window | Primary observation | Evidence class | Allowed interpretation |
|---|---|---|---|---|
| HESTA SAN | Human CS17 | Spatial localization of SAN-associated gene program; RORA/KIAA1324L with HCN4 by RNA-scope | SOURCE_VERIFIED | Human anatomical/spatial association |
| SAN perturbation | Zebrafish embryos | CRISPR perturbation of orthologues reduces pacemaker-cell number and heart rate | SOURCE_VERIFIED | Functional evidence in zebrafish model, not human embryo causality |
| MELA lineage | Mouse E7.5–E10.0 | PEtracer lineage trees and scRNA-seq; ~75% divisions resolved | SOURCE_VERIFIED | Early lineage/fate architecture |
| MELA project subtype IDs | Mouse | IDs 72, 73b-c, 74, 75a-f, 79, 80a-e, 88 | USER_REPORTED / HOLD | Await original annotation crosswalk |
| Maternal timing cues | Mammals / pregnancy | Maternal endocrine and environmental rhythms can provide fetal timing cues | SOURCE_VERIFIED at review level | Plausible/recognized entrainment framework |
| Fetal cardiac clock genes | Mouse fetal heart | Per2 abundance rises at E15.5; Clock at E18.5 in cited study | SOURCE_VERIFIED | Developmental transcript abundance; not proof of oscillation |
| Long-term offspring risk | Mammalian evidence | Circadian disruption associated with placental/cardiometabolic outcomes | REVIEW / MIXED | Risk association and preclinical mechanisms; no deterministic individual prediction |

## 3. G01 analysis workflow — staged, not executed
1. Keep HESTA human and MELA mouse records in separate tables/objects.
2. Resolve the exact HESTA CS17 sample mapping for the SAN figure (E1S3) before joining to GEO sample files.
3. Download only permitted, selected source files; preserve source bytes, original filenames, licence/terms, source URL, accession, timestamp, byte count and SHA-256.
4. Inspect H5AD AnnData structure and spatial coordinate/region annotations before querying SAN, RORA, KIAA1324L, SHOX2 and HCN4.
5. Obtain MELA's original annotation and lineage tables; map the 17 project IDs with explicit source rows and tree/clone IDs. Keep ID88 HOLD until source mapping is demonstrated.
6. For fetal clock literature, distinguish time-series oscillation assays from cross-sectional developmental RNA abundance. Record sampling time, tissue, gestational age and assay.
7. Build a hypothesis graph only after evidence gates pass; cross-species edges remain HYPOTHESIS_ONLY.
8. Report effect sizes, sample counts, biological replicates and uncertainty; do not convert descriptive atlas expression into causal or clinical claims.

## 4. File and execution boundary
- This capsule is a literature/provenance synthesis, not raw-data ingestion.
- No H5AD, H5TD, CSV, GEF, FASTQ or XLSX bytes were downloaded by this update.
- No exact-byte SHA-256 was computed for external payloads.
- No AnnData/TreeData analysis, CRISPR experiment, biological simulation or clinical validation was run.
- GitHub commits on n001-bridge-live are archive writes only; no Actions dispatch, default-branch change, main merge, Studio Panel sync or external-system propagation is implied.
- Original source data and previous records remain preserved; additions only.

## 5. Core references
1. Pan et al. Nature 2026. https://doi.org/10.1038/s41586-026-10545-0
2. Colgan et al. Cell 2026. https://doi.org/10.1016/j.cell.2026.09.050
3. MELA atlas. https://mela.wi.mit.edu/
4. Zenodo MELA release. https://zenodo.org/records/23088914
5. Fetal circadian development review. https://pmc.ncbi.nlm.nih.gov/articles/PMC9109407/
6. The ontogeny of circadian clock gene expression during mouse fetal development. https://pmc.ncbi.nlm.nih.gov/articles/PMC12409321/
7. Saedi et al. Front Cell Dev Biol 2026. https://doi.org/10.3389/fcell.2026.1879135

STATUS=SOURCE_REVIEWED / SYNTHESIS_ARCHIVED / RAW_DATA_NOT_INGESTED / ANALYSIS_NOT_RUN
