<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.576762+07:00; TIMEZONE=Asia/Bangkok -->
# G01 — MELA Table S2 cardiac / splanchnic crosswalk / RUN 008

Date: 2026-12-07
Root: 1co-TGPSC-Hold
Project: NEBULA N-001
Room: echo/heart/
Mode: RESEARCH_DOCUMENTATION_ONLY
Version: NO_VERSION
Policy: ADD_MORE_NEVER_ERASE
Branch: n001-bridge-live

## 1. Source retrieval
Retrieved the upstream MELA v1 file:
https://raw.githubusercontent.com/jweissmanlab/MELA-2026/v1/annotation/results/cell_subtypes_annotated.csv

Observed file properties:
- 228,522 bytes of UTF-8 CSV text returned by the GitHub source.
- 142 data rows.
- 12 columns: subtype_id, cell_subtype, cell_type, cluster, lineage, germ_layer, stages, n_cells, global_markers, local_markers, description, rationale.
- The MELA download catalogue lists Table S2 as 224 KB and describes it as cell subtypes with markers and rationale.
- The retrieved upstream file has the matching scope, row count and marker/rationale schema. It is treated as an upstream repository copy / Table S2-equivalent source; byte identity with the separate website download endpoint has NOT been checksum-verified.

The file was parsed as CSV with quoted-field handling. No rows were edited. The analysis below uses the source's curated labels and reported marker/stage/count fields; it does not recompute differential expression or lineage.

## 2. Core lineage and cardiac crosswalk
Counts below are the source's n_cells values across the MELA dataset, not estimated progenitor pool sizes at one stage and not clade sizes.

| subtype_id | subtype | stages | n_cells | global/local marker highlights |
|---|---|---|---:|---|
| 71 | Lateral plate mesoderm | E8.0 | 1,395 | Gata6, Twist1, Foxf1, Aldh1a2, Csrp2 |
| 73a | First heart field | E8.0 | 487 | Myl7, Actc1, Ttn, Myl4, Tnnt2 |
| 73b | Left ventricle | E8.5–E10.0 | 3,462 | Actc1, Ttn, Tnnt2, Myl2, Myh7, Nppa |
| 73c | Atrioventricular canal | E8.5–E10.0 | 1,356 | Bmp2, Rspo3, Tbx5, Wnt2, Rgs6 |
| 74 | Juxtacardiac field | E8.0–E10.0 | 4,225 | Twist1, Ccbe1, Mest, Dlk1, Tmsb4x |
| 75a | Second heart field (anterior) | E8.0–E10.0 | 4,005 | Isl1, Irx3, Myl7, Mecom, Runx1t1 |
| 75b | Outflow tract | E9.0–E10.0 | 2,074 | Isl1, Mef2c, Mecom, Rgs5, Tnni1 |
| 75c | Right ventricle | E8.5–E10.0 | 2,882 | Ttn, Actc1, Myl7, Dlk1, Mecom, Myh7 |
| 75d | Second heart field (posterior) | E8.0, E8.5, E9.0, E10.0 | 3,136 | Gata6, Wnt2, Sfrp5, Nr2f2, Ryr2 |
| 75e | Atria | E8.5–E10.0 | 3,413 | Myh6, Nr2f2, Myl7, Myl4, Rgs6 |
| 75f | Inflow tract | E9.0–E10.0 | 5,318 | Shox2, Erbb4, Myl4, Ryr2, Zfpm2 |
| 72 | Epicardium | E9.0–E10.0 | 2,516 | Tbx18, Wt1, Upk3b, Itga4, Thsd4 |
| 79 | Mesothelium | E9.5–E10.0 | 506 | Aldh1a2, Upk3b, Dach2, Epha7 |
| 80a | Splanchnic mesoderm | E8.5, E9.0, E10.0 | 21,839 | Foxf1, Hand1, Cdx4, Hoxc8, Csrp2 |
| 80b | Splanchnic mesoderm (cardiopulmonary) | E8.5–E10.0 | 10,176 | Foxf1, Tbx5, Ryr2, Osr1, Slit3 |
| 80e | Splanchnic mesoderm (septum transversum) | E8.5–E10.0 | 6,642 | Gata4, Gata6, Zfpm2, Dlk1, Ptn |
| 84 | Endocardial cell | E8.5–E10.0 | 3,701 | Tbx20, Gata4, Nfia, Ramp2, Calcrl |
| 88 | Pharyngeal mesoderm | E8.5–E10.0 | 17,528 | Tbx1, Eya1, Eya4, Tshz2, Cdh11 |

Other requested visceral-splanchnic comparators remain in the source:
- 80c gastric: E9.5–E10.0, 6,254 cells; Barx1, Foxf2, Foxf1, Pdgfra.
- 80d intestinal: E8.5–E10.0, 15,739 cells; Foxf1, Hand1, Col3a1, Dlk1.
They are organ-specific splanchnic comparators, not to be silently included as cardiac progenitors.

## 3. GATA6-specific mouse S2 observation
Gata6 appears in the source marker lists for:
- subtype 71, Lateral plate mesoderm: global and local marker lists.
- subtype 75d, posterior second heart field: global marker list.
- subtype 80e, septum transversum splanchnic mesoderm: global marker list.

This is a marker-list observation in mouse MELA S2. It is NOT a per-cell expression matrix query, not spatial expression, and not by itself proof of direct ancestry or a GATA6-positive lineage. The MELA mouse marker evidence must remain separate from human HESTA expression.

## 4. Biological interpretation guardrails
- The S2 file supports curated identity, stage presence, cell counts and marker context. It does not establish direct ancestor-descendant edges. Use S3 for pairwise ancestral linkage and S4 for fate-restricted clade statistics and timing.
- The source's n_cells column is an aggregate count across sampled MELA data; do not relabel it as progenitor-pool size, cell abundance at a single Carnegie stage, or clade size.
- Stage presence does not prove a subtype is the direct precursor of a later subtype.
- 73a (FHF) and 75a/75d (aSHF/pSHF) are heart-field labels; 73b/73c/75b/75c/75e/75f are anatomical/cardiac differentiated or regional labels. Keep these states distinct.
- 72 Epicardium and 79 Mesothelium are mesothelial-associated populations; they are not interchangeable with myocardial cardiomyocytes.
- 84 Endocardial cell is a distinct cardiac-associated lineage label; do not merge it with myocardium.
- 88 Pharyngeal mesoderm is assigned lineage=Paraxial mesoderm in the curated hierarchy, even though its cluster is Splanchnic mesoderm and its description discusses contribution to secondary heart field/outflow development. Preserve this cross-annotation tension. Do not reclassify it as LPM/sLPM without independent evidence.
- The source's descriptions/rationales are author/model-assisted annotations within the paper's pipeline; marker identities should be interpreted as annotations, not independent causal validation.

## 5. What this adds to the working map
The source supports a structured candidate map to test, not a proven linear chain:
- Broad LPM / splanchnic context: 71, 80a, 80b, 80e.
- Heart-field identities: 73a (FHF), 75a (aSHF), 75d (pSHF), with JCF 74 kept as a neighboring field.
- Cardiac regional populations: 73b/73c and 75b/75c/75e/75f.
- Other cardiac-associated populations: epicardium 72 and endocardium 84.
- Mesothelial context: 79.
- Pharyngeal/paraxial discordance: 88, HOLD from the LPM-only lineage grouping.

The actual lineage edges and timing must await S3/S4 or a reproducible re-analysis of the lineage TreeData.

## 6. Evidence ledger
- Upstream MELA CSV retrieved: SOURCE_RETRIEVED.
- 142-row, 12-column CSV parsed: PARSED.
- 17 requested subtype IDs filtered and annotated: COMPLETED_FROM_SOURCE.
- Additional LPM/FHF/endocardial IDs 71, 73a, 84 identified: COMPLETED_FROM_SOURCE.
- Gata6 marker-list appearances in 71, 75d, 80e: OBSERVED_IN_S2_MARKER_LISTS.
- Exact website S2 byte identity: NOT_CHECKSUM_VERIFIED.
- S3 exact table: NOT_RETRIEVED.
- S4 exact table: NOT_RETRIEVED.
- Lineage edge computation: NOT_EXECUTED.
- HESTA H5AD: NOT_RETRIEVED.
- Human GATA6 HESTA query: NOT_EXECUTED.
- Cross-species lineage merge: HOLD.

Sources:
- Upstream MELA S2-equivalent table: https://github.com/jweissmanlab/MELA-2026/blob/v1/annotation/results/cell_subtypes_annotated.csv
- MELA curated hierarchy: https://github.com/jweissmanlab/MELA-2026/blob/v1/data/cell_types.csv
- MELA download catalogue: https://mela.wi.mit.edu/download/
- MELA heart lineage vignette: https://github.com/jweissmanlab/MELA-2026/blob/v1/vignettes/heart.ipynb
- MELA heart dynamics: https://github.com/jweissmanlab/MELA-2026/blob/v1/fate/6_cell_type_dynamics.ipynb

END RUN 008 — previous records preserved.
