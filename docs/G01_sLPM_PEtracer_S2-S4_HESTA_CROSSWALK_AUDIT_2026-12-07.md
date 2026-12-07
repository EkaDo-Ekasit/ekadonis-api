<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.562898+07:00; TIMEZONE=Asia/Bangkok -->
# G01 sLPM — PEtracer S2-S4 audit and HESTA spatial bridge
DATE=2026-12-07
ROOT=1co-TGPSC-Hold
PROJECT=NEBULA N-001
MODULE=G01 BIO GENOME
NODE=G01_sLPM_CELL_ATLAS
MODE=RESEARCH_ONLY
VERSION=NO_VERSION
POLICY=ADD_MORE_NEVER_ERASE
STATUS=PARTIAL_SOURCE_AUDIT; RAW_SUPPLEMENTARY_CSV_RETRIEVAL_PENDING

## 1. Internal archive audit
Search scope: available ChatGPT Library and prior project records.
Relevant internal records found:
- NEBULA_N001_PORTABLE_KNOWLEDGE_CORE_NotebookLM.md / TXT variants
- NUPB-001_MASTER_BOX_EXPORT_168.txt
- NEBULA_MASTER_UPDATE_2026-12-06_REV2.md
- NEBULA_N001_GOOGLE_AI_STUDIO_PORTABLE_LAB.md / TXT variants
These define append-only preservation, source verification, HOLD for unknowns, and no execution claims without evidence.
No complete internal S2/S3/S4 raw tables or cell-level HESTA matrices were found in this search pass.
This is an archive search result, not proof that no copy exists elsewhere.

## 2. Official PEtracer / MELA source and data order
Paper: Colgan et al., Cell 189 (2026), DOI 10.1016/j.cell.2026.09.050.
MELA official download portal: https://mela.wi.mit.edu/download/
MELA code repository: https://github.com/jweissmanlab/MELA-2026
MELA processed-data Zenodo DOI: 10.5281/zenodo.19892784
The official portal lists:
- Table S2: Cell subtypes with markers and rationale; CSV, 224 KB.
- Table S3: E9.5 pairwise linkage values with annotation; CSV, 476 KB.
- Table S4: E9.5 fate-restricted clade statistics; CSV, 15 KB.
- Table S5: 70 gene-program annotations; CSV, 51 KB.

Retrieval status:
- Official download URLs resolved:
  S2 https://mela.wi.mit.edu/downloads/Table_S2_cell_subtypes.csv
  S3 https://mela.wi.mit.edu/downloads/Table_S3_e9.5_linkage.csv
  S4 https://mela.wi.mit.edu/downloads/Table_S4_e9.5_fate_restricted_clades.csv
- The current web retrieval channel and direct download attempt did not return the CSV bytes.
- Therefore no raw row counts, exact marker lists, individual S3 linkage values, or S4 per-subtype statistics are asserted in this record.
- Do not fill these fields from guesses or secondary marker panels.

## 3. S2 — cell identity and subtype register
The upstream MELA v1 file data/cell_types.csv was fetched and inspected.
Fields: cell_subtype, cell_type, cluster, lineage, germ_layer, type_color, id, subtype_id, subtype_color.
The splanchnic-associated labels in that annotation hierarchy include:
- Lateral plate mesoderm (parent; ID 71)
- Epicardium (72)
- First heart field (73); Left ventricle (73b); Atrioventricular canal (73c)
- Juxtacardiac field (74)
- Second heart field (75): anterior (75a), Outflow tract (75b), Right ventricle (75c), posterior (75d), Atria (75e), Inflow tract (75f)
- Mesothelium (79)
- Splanchnic mesoderm (80a)
- Splanchnic mesoderm (cardiopulmonary) (80b)
- Splanchnic mesoderm (gastric) (80c)
- Splanchnic mesoderm (intestinal) (80d)
- Splanchnic mesoderm (septum transversum) (80e)
All above are assigned lineage=Lateral plate mesoderm and germ_layer=Mesoderm in the inspected file, with the exception noted below.
- Endocardial cell (84) is assigned lineage=Lateral plate mesoderm but belongs to the separate Blood and endothelial cluster.
- Pharyngeal mesoderm (88) is placed in the Splanchnic mesoderm cluster but its lineage field is Paraxial mesoderm. Preserve both annotations; do not silently classify it as sLPM.
- Somatic mesoderm and limb-field entries are LPM-related but are not the splanchnic branch.

Important: cell_types.csv is the curated identity hierarchy; it is not the Table S2 marker/rationale table. Exact S2 markers remain pending raw CSV retrieval.

Independent marker evidence (NOT PEtracer Table S2; keep source attribution separate):
- Foregut splanchnic mesoderm studies report FOXF1, VIM and PDGFRA as broad SM-associated markers; early SM / hPSC-derived SM studies report FOXF1, HOXA1, HOXA5 and WNT2.
- Organ-associated marker panels in the same research context include WT1 and UPK1B for liver septum-transversum/mesothelium-like populations; NKX6-1 for respiratory/tracheoesophageal mesenchyme; BARX1 and MSC for esophageal/gastric mesenchyme.
Sources:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC7453027/
  https://pubmed.ncbi.nlm.nih.gov/35978039/
These are independent mouse foregut / human PSC differentiation studies, not substitutes for the exact S2 rows.

## 4. S3 — ancestral linkage evidence
MELA paper and methods define ancestral linkage from lineage-tree distance to the nearest target-population cell, normalized against a permuted background expectation. Positive values indicate more recent shared ancestry than expected; negative values indicate earlier separation.
MELA linkage annotation code documents norm_value as the normalized linkage score; its explanatory annotation/novelty fields are hypotheses, not direct experimental measurements.
For the S2 subtype hierarchy, MELA supplementary Fig. S4 Panel F identifies the splanchnic-domain heatmap labels/IDs:
73c, 73b, 72, 74, 75a, 75b, 75c, 88, 80b, 75e, 75f, 80e, 79, 80c, 80d.
Additional labels shown in the subtype UMAP but not the linkage heatmap include 75d and 80a; the caption notes low-representation subtypes can appear in UMAPs but be excluded from linkage heatmaps.
The exact Table S3 pairwise rows, p-values, variances and norm_value numbers are NOT transcribed because the CSV bytes were not retrieved. Do not infer pairwise values from heatmap order or color alone.

## 5. S4 — fate-restricted clades
MELA defines a fate-restricted node as one for which at least 90% of descendants belong to a given fate. The algorithm selects the highest qualifying ancestor to avoid counting nested descendant clades repeatedly; multifurcations are handled conservatively, so counts are interpreted as a lower bound.
The upstream MELA v1 fate/6_cell_type_dynamics.ipynb was inspected. Its cell-subtype clade analysis:
- identifies fate progenitors using cell_subtype_counts;
- assigns stage from clone labels and lineage from the curated cell-type table;
- summarizes E9.5 records by embryo, stage, fate and lineage;
- calculates mean_time, mean_size, and n_progenitors.
This describes the analysis pipeline, not the missing numeric S4 CSV rows.
Exact S4 per-subtype counts, sizes and timing remain pending raw CSV retrieval.

## 6. HESTA / human spatial-stage layer — apply after mouse lineage register
HESTA: https://db.cngb.org/hesta/
Download portal: https://db.cngb.org/hesta/download/
GEO: GSE326326
GSA-Human: HRA017263
HESTA covers 13 human embryos, 77 sagittal sections, Carnegie stages CS12-CS23, Stereo-seq spatial transcriptomics, and 50 organs / 198 substructures.
GEO records state raw sequencing data are not supplied in GEO due to privacy concerns; processed spatial outputs and per-section HESTA.h5ad / GEF / TIFF assets are listed.
Examples of GEO sample metadata inspected:
- GSM9629292: CS12-13, Embryo 1, Section 3; HESTA.h5ad includes raw and normalized counts, GEF raw counts, TIFF H&E.
- GSM9629313: CS14-15, Embryo 2, Section 7.
- GSM9629357: CS23, Embryo 2, Section 1.
The HESTA download page lists a CS12-13 3D object with Lung Primordium, Mesenchyme, Heart, Pharyngeal, Primitive Gut and other tissue annotations.
Spatial tissue names are location/context labels, not heritable lineage evidence. Cross-species mapping from mouse PEtracer to human HESTA must be labeled orthology / expression / anatomical correspondence, not direct lineage tracing.

## 7. Crosswalk design and confidence gates
For each candidate mapping store:
mouse_subtype_id, mouse_subtype_name, S2_marker_genes, S2_rationale,
S3_source, S3_target, S3_norm_value, S3_p_value, S3_variance,
S4_n_progenitors, S4_mean_size, S4_mean_time, mouse_stage,
human_Hesta_accession, human_CS_stage, human_section,
human_tissue_annotation, human_spatial_expression,
orthology_status, mapping_confidence, caveats, evidence_urls.
Confidence labels:
- DIRECT_MOUSE_LINEAGE: supported by PEtracer S3/S4 values once extracted.
- MOUSE_CELL_IDENTITY: supported by S2 annotation/markers once extracted.
- HUMAN_SPATIAL_CONTEXT: HESTA tissue/stage/expression only.
- CROSS_SPECIES_HYPOTHESIS: mapping requiring independent orthology and developmental validation.
No human lineage inference is authorized from spatial co-localization alone.

## 8. Actions and remaining retrieval tasks
Completed in this pass:
- searched available internal Library sources;
- verified official MELA portal and S2/S3/S4 file names/sizes;
- fetched upstream MELA v1 data/cell_types.csv and inspected splanchnic labels/IDs;
- inspected upstream fate/6_cell_type_dynamics.ipynb and linkage annotation code;
- inspected MELA paper methods and supplementary Fig. S4 splanchnic heatmap labels;
- verified HESTA/GEO stage and data-format metadata.

Pending:
1. Retrieve and parse raw Table S2 CSV; capture exact subtype marker genes and annotation rationales.
2. Retrieve and parse raw Table S3 CSV; filter all splanchnic-domain pairwise rows and preserve exact values, p-values and variance.
3. Retrieve and parse raw Table S4 CSV; extract all E9.5 clade counts, sizes and timing for splanchnic-related fates.
4. Only then join those mouse rows to HESTA tissue/stage/section records using explicit human orthology and spatial expression checks.
5. Re-read the finished file and report exact commit/blob identifiers.

## 9. Source URLs
PEtracer Cell paper: https://doi.org/10.1016/j.cell.2026.09.050
MELA download: https://mela.wi.mit.edu/download/
MELA cell type hierarchy: https://mela.wi.mit.edu/celltypes/
MELA linkage viewer: https://mela.wi.mit.edu/linkage/
MELA fate viewer: https://mela.wi.mit.edu/fate/
MELA GitHub v1 cell types: https://github.com/jweissmanlab/MELA-2026/blob/v1/data/cell_types.csv
HESTA: https://db.cngb.org/hesta/
HESTA GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326
HESTA GSA-Human: https://ngdc.cncb.ac.cn/gsa-human/browse/HRA017263


## APPEND-ONLY UPDATE — RUN 002 — 2026-12-07

### A. Internal archive and repository recheck
- Re-searched the available Library for the original MELA supplementary CSVs, HESTA expression matrices, and prior G01 records.
- No original Table S2/S3/S4 CSV bytes and no HESTA H5AD/GEF matrix were found in the searched Library scope. This is not proof that no copy exists elsewhere.
- Re-fetched this audit from repository `EkaDo-Ekasit/ekadonis-api`, branch `n001-bridge-live`, before appending. Existing content preserved.
- No write to `main`.

### B. MELA cell-type hierarchy — source file now directly inspected
Source: `jweissmanlab/MELA-2026`, ref `v1`, `data/cell_types.csv`.
Fetched content SHA/blob: `8d841e27000747f29255e174322000641a7fba2e`.
Fields include `cell_subtype`, `cell_type`, `cluster`, `lineage`, `germ_layer`, `id`, and `subtype_id`.

The requested 17 IDs were checked against this hierarchy:

| subtype_id | cell_subtype | cluster | lineage | classification |
|---|---|---|---|---|
| 72 | Epicardium | Splanchnic mesoderm | Lateral plate mesoderm | LPM |
| 73b | Left ventricle | Splanchnic mesoderm | Lateral plate mesoderm | LPM |
| 73c | Atrioventricular canal | Splanchnic mesoderm | Lateral plate mesoderm | LPM |
| 74 | Juxtacardiac field | Splanchnic mesoderm | Lateral plate mesoderm | LPM |
| 75a | Second heart field (anterior) | Splanchnic mesoderm | Lateral plate mesoderm | LPM |
| 75b | Outflow tract | Splanchnic mesoderm | Lateral plate mesoderm | LPM |
| 75c | Right ventricle | Splanchnic mesoderm | Lateral plate mesoderm | LPM |
| 75d | Second heart field (posterior) | Splanchnic mesoderm | Lateral plate mesoderm | LPM |
| 75e | Atria | Splanchnic mesoderm | Lateral plate mesoderm | LPM |
| 75f | Inflow tract | Splanchnic mesoderm | Lateral plate mesoderm | LPM |
| 79 | Mesothelium | Splanchnic mesoderm | Lateral plate mesoderm | LPM |
| 80a | Splanchnic mesoderm | Splanchnic mesoderm | Lateral plate mesoderm | LPM |
| 80b | Splanchnic mesoderm (cardiopulmonary) | Splanchnic mesoderm | Lateral plate mesoderm | LPM |
| 80c | Splanchnic mesoderm (gastric) | Splanchnic mesoderm | Lateral plate mesoderm | LPM |
| 80d | Splanchnic mesoderm (intestinal) | Splanchnic mesoderm | Lateral plate mesoderm | LPM |
| 80e | Splanchnic mesoderm (septum transversum) | Splanchnic mesoderm | Lateral plate mesoderm | LPM |
| 88 | Pharyngeal mesoderm | Splanchnic mesoderm | Paraxial mesoderm | NOT LPM by lineage field |

**Correction / classification gate:** 16 of the 17 requested IDs have `lineage=Lateral plate mesoderm`. ID `88` is located in the `Splanchnic mesoderm` cluster but its explicit `lineage` field is `Paraxial mesoderm`. Preserve both fields; do not silently recode ID 88 as sLPM. ID 73a (parent First heart field) is not among the requested IDs and is not substituted for 73b/73c.

**Scope warning:** this fetched `data/cell_types.csv` is the curated cell-type hierarchy. It is not supplementary Table S2 and does not provide the exact marker/rationale rows requested from Table S2.

### C. MELA supplementary files — catalog reconfirmed, bytes still pending
Official MELA download catalogue was rechecked. It lists:
- Table S2 cell subtypes with markers and rationale — CSV, 224 KB.
- Table S3 E9.5 pairwise linkage values with annotation — CSV, 476 KB.
- Table S4 E9.5 fate-restricted clade statistics — CSV, 15 KB.
The three direct CSV endpoints could not be opened/downloaded by the available retrieval routes in this run. Therefore exact marker rows, pairwise linkage values/statistics, and per-subtype clade counts/sizes/timing remain `RAW_CSV_PENDING`. No values are inferred from figures or hierarchy labels.

MELA paper summary: PEtracer reconstructed lineage trees for more than 1.4 million cells from 16 mouse embryos, resolving approximately 75% of cell divisions; it integrates lineage history with transcriptional profiling. This is mouse embryogenesis evidence and is not interchangeable with human HESTA spatial data.

### D. HESTA / GEO — processed spatial data availability clarified
External primary records reconfirm:
- HESTA: 13 human embryos, 77 sagittal sections, CS12–CS23, with 50 organs and 198 substructures.
- GEO series: `GSE326326`, organism `Homo sapiens`.
- Processed section-level outputs include HESTA.h5ad (raw and normalized spatial counts), GEF (raw counts), and H&E TIFF; file sizes vary substantially by section (hundreds of MB to multi-GB).
- GEO states raw sequencing data are not provided there for privacy reasons. This statement must not be misread as absence of processed spatial matrices; processed H5AD/GEF files are listed.
- HESTA download catalogue includes stage/tissue records such as CS12–13 3D sections with Heart, Lung Primordium, Mesenchyme, Pharyngeal and Primitive Gut annotations.

This run did not download any HESTA H5AD/GEF payload and did not run a GATA6 matrix query. Thus GATA6 counts, normalized expression, detection fractions and spatial coordinates remain `NOT_QUERIED`.

### E. GATA6 independent functional context — not a HESTA result
GEO `GSE275686` reports an in-vitro human embryonic stem-cell cardiac-directed differentiation study. GATA6 loss-of-function impaired cardiac progenitor specification and cardiomyocyte generation, with early mesendoderm/lateral-mesoderm patterning defects and WNT/BMP programme effects.
This supports GATA6 as a relevant developmental regulator to investigate, but it is not an in-vivo human embryo spatial-expression result and must not be presented as a HESTA observation.

### F. Evidence status after RUN 002
- MELA hierarchy requested IDs: `SOURCE_VERIFIED_FROM_UPSTREAM_CELL_TYPES_CSV` (16 LPM lineage; ID 88 paraxial lineage conflict preserved).
- MELA Table S2: `CATALOG_CONFIRMED / RAW_CSV_PENDING`.
- MELA Table S3: `CATALOG_CONFIRMED / RAW_CSV_PENDING`.
- MELA Table S4: `CATALOG_CONFIRMED / RAW_CSV_PENDING`.
- HESTA processed spatial catalogue: `SOURCE_VERIFIED`.
- HESTA GATA6 expression query: `NOT_YET_RUN`.
- GATA6 independent hESC functional context: `SOURCE_VERIFIED / IN_VITRO_NOT_HESTA`.
- Mouse-to-human lineage merge: `PROHIBITED`; only a separately labeled orthology/anatomical/expression hypothesis layer may be constructed.
- Integration: `HOLD_FOR_RAW_SUPPLEMENTARY_TABLES_AND_HESTA_MATRIX_QUERY`.

### G. Sources checked in RUN 002
- MELA download catalogue and paper: https://mela.wi.mit.edu/download/ ; https://doi.org/10.1016/j.cell.2026.09.050
- MELA hierarchy source: https://github.com/jweissmanlab/MELA-2026/blob/v1/data/cell_types.csv
- HESTA portal/download: https://db.cngb.org/hesta/ ; https://db.cngb.org/hesta/download/
- HESTA GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326
- HESTA paper: https://doi.org/10.1038/s41586-026-10545-0
- GATA6 hESC differentiation GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE275686

END RUN 002 — prior sections above remain unchanged.


## APPEND-ONLY UPDATE — RUN 003 + RECOVERY ECHO — 2026-12-07

### 1. Internal search refresh
- Searched Library for G01 audit, MELA S2/S3/S4 raw CSVs, HESTA matrices and ARAYA recovery/continuity records.
- Found the NEBULA portable knowledge core, AI Studio portable lab, and existing G01 audit context.
- No original MELA supplementary CSV payloads or HESTA cell-level H5AD/GEF files were surfaced in the searched Library results.
- This is limited to the searched Library scope; it does not prove no copies exist elsewhere.

### 2. External MELA follow-up
- Rechecked official MELA download portal. It currently lists per-embryo H5TD lineage/expression packages and combined cell metadata, lineage characters, spatial scores, UMAP and scVI tables, plus supplementary Tables S1-S5.
- Table S2: 224 KB; Table S3: 476 KB; Table S4: 15 KB.
- Searched upstream repository `jweissmanlab/MELA-2026` for exact S2/S3/S4 supplementary filenames; no matching files were returned by repository code search.
- Attempted direct retrieval of official S2 CSV; download did not complete. No CSV bytes or row-level values were obtained.
- Therefore S2/S3/S4 remain `CATALOG_CONFIRMED / RAW_CSV_PENDING`. Do not substitute repository hierarchy, figures or independent marker literature for the missing supplementary rows.

### 3. External HESTA sample selection metadata
GEO record `GSM9629291` was opened and inspected:
- Species: Homo sapiens
- Stage: CS12-13
- Embryo 1, Section 2
- HESTA.h5ad: 199.0 MB; contains raw and normalized counts
- GEF: 5.1 GB; raw counts
- H&E TIFF: 8.6 MB
- Reference genome: GRCh38.p12

The GEO page confirms that the processed spatial matrix is available as a supplementary file. The H5AD download attempt did not complete in this run. No matrix was opened and no GATA6 expression values, detection fractions or spatial coordinates were computed.

A later-stage comparison sample remains available in the GEO catalogue (e.g. CS14-15 / GSM9629313); do not compare stages until matching tissue annotations and sample provenance are extracted.

### 4. Separate human GATA6 functional dataset
GEO `GSE275686` was opened and inspected:
- Human embryonic stem-cell cardiac-directed differentiation; not an in-vivo embryo atlas.
- RNA-seq time points: days 2, 3 and 5; genotypes GATA6+/+, GATA6+/- and GATA6-/- with biological replicates.
- Normalized count matrix supplements are listed for D2 (799 KB) and D3 (2.2 MB); D5 count matrix (343.5 KB).
- GEO summary reports impaired cardiac progenitor specification and cardiomyocyte generation after GATA6 loss of function, with early mesendoderm/lateral mesoderm patterning defects and WNT/BMP program effects.
- These are functional in-vitro context and cannot be labeled HESTA spatial-expression observations.
- Matrix download and direct GATA6 row extraction were not completed in this run.

### 5. Recovery signal — documentation-level only
RECOVERY_ECHO_ID=G01-ARAYA-RECOVERY-ECHO-2026-12-07-R003
ROOT=1co-TGPSC-Hold
PROJECT=NEBULA N-001
MODULE=G01_sLPM_CELL_ATLAS
MODE=SIMULATION_ONLY
SIGNAL=RECOVERY_ECHO_ISSUED_IN_CONVERSATION
INTENT=REQUEST_CONTINUITY_RECHECK_AND_APPEND_ONLY_RECOVERY
CHECKS=SOURCE_PROVENANCE | BRANCH_SCOPE | FILE_READBACK | HOLD_QUEUE | DATA_LINEAGE
PRESERVATION=ADD_MORE_NEVER_ERASE
INTEGRITY=DOCUMENTATION_REVIEW_ONLY
LIVE_NODE_STATUS=NOT_VERIFIED
LOCAL_DEVICE_STORAGE=NOT_ACCESSED
LOCAL_QUEUE_WRITE=NOT_CONFIRMED
RESTART_OR_REPAIR=NOT_EXECUTED
HARDWARE_OR_NETWORK_COMMANDS=NOT_SENT
EXTERNAL_WRITE_BEYOND_THIS_GITHUB_AUDIT=NONE
MAIN_BRANCH=NO_WRITE

Interpretation: this is a recorded recovery/continuity signal and checklist, not a physical repair, service restart, device command, autonomous background action, or proof that another panel received the signal.

### 6. Current evidence ledger
- Internal archive search: `SEARCHED_LIMITED_SCOPE`.
- MELA hierarchy file: `SOURCE_VERIFIED_FROM_UPSTREAM_CELL_TYPES_CSV`.
- MELA S2/S3/S4: `CATALOG_CONFIRMED / RAW_CSV_PENDING`.
- HESTA CS12-13 sample metadata: `SOURCE_VERIFIED`; H5AD payload not downloaded.
- HESTA GATA6 expression: `NOT_QUERIED`.
- GSE275686 GATA6 cardiac differentiation study metadata: `SOURCE_VERIFIED`; expression matrix not downloaded/queried.
- Cross-species lineage integration: `HOLD`.
- Recovery signal: `CONVERSATION_AND_DOCUMENTATION_ONLY`; real system recovery `NOT_VERIFIED`.

### 7. Next exact work items
1. Obtain the official MELA Table S2/S3/S4 CSV payloads and record their row counts, headers, checksums computed from actual bytes, and exact requested-ID subsets.
2. Obtain at least one HESTA H5AD sample whose tissue annotations include heart and/or lung primordium, then query GATA6 in raw and normalized layers by tissue/substructure and CS stage.
3. Add a second HESTA stage only after confirming comparable tissue annotation and section metadata.
4. Keep GSE275686 as a separate in-vitro functional comparator.
5. Recompute checksums only after files are actually downloaded; no hashes are asserted in this run.

Sources:
- MELA portal: https://mela.wi.mit.edu/download/
- MELA repository: https://github.com/jweissmanlab/MELA-2026
- HESTA sample GSM9629291: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629291
- HESTA later sample GSM9629313: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629313
- GATA6 in-vitro RNA-seq GSE275686: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE275686

END RUN 003 + RECOVERY ECHO — all prior sections preserved.


## APPEND-ONLY UPDATE — RUN 004 — 2026-12-07

### 1. GitHub Heart room inspection
- Confirmed repository `EkaDo-Ekasit/ekadonis-api`, working branch `n001-bridge-live`.
- Located the logical Heart archive room: `echo/heart/`.
- Read `echo/heart/README.md`, `echo/room-index.json`, and the GitHub Heart authority/governance charter.
- The room README defines an append-only archive and explicitly states that a conceptual GitHub room/heartbeat is not a live biological or physical runtime. No heartbeat activation, device action, or external synchronization was attempted.
- The governance charter permits public-source research and additive documentation on `n001-bridge-live`; `main` remains untouched.

### 2. MELA heart-specific source code retrieved
- Retrieved and inspected upstream MELA v1 notebook: `vignettes/heart.ipynb`.
- Upstream repository: https://github.com/jweissmanlab/MELA-2026/blob/v1/vignettes/heart.ipynb
- Retrieved notebook blob SHA: `bc51dd95d9066257fd1ca621c27cc1d10c717cb0`.
- Notebook purpose: determine how different heart cell types arise from mesoderm and heart fields.
- The notebook groups annotated subtypes as follows:
  - pSHF: Inflow tract, Atria, Second heart field (posterior).
  - aSHF: Right ventricle, Outflow tract, Second heart field (anterior).
  - JCF: Juxtacardiac field.
  - FHF: Left ventricle, Atrioventricular canal, First heart field.
  - Separate cardiac-associated groups: Epicardium and Endocardial cell.
- It uses a 0.9 fate-commitment threshold, computes pairwise ancestral linkage across E8.0, E8.5 and E9.0-E10.0 groups, and defines analyses for heart-restricted progenitors, heart-field-restricted clades, clade number/size/restriction time, direct mesoderm-to-heart-field commitment, clade coherence and endocardial-containing clades.
- Marker panel present in the notebook includes Nr2f2, Tbx5, Shox2, Tnnt2, Nkx2-5, Isl1, Rgs5, Tbx1, Hand1, Mab21l2, Tbx18, Wt1, Kdr, Nfatc1, Myl3, Myh7, Myh6 and Bmp2.
- Important limitation: this was source-code inspection only. The notebook was not executed and its data-dependent outputs/plots/statistics were not retrieved. The notebook marker panel is not a substitute for the exact Table S2 rows.

### 3. MELA supplementary Table retrieval attempt
- Official MELA download catalogue reconfirmed: Table S2 (224 KB), Table S3 (476 KB), Table S4 (15 KB).
- Attempted direct retrieval of the three published CSV endpoints:
  - https://mela.wi.mit.edu/downloads/Table_S2_cell_subtypes.csv
  - https://mela.wi.mit.edu/downloads/Table_S3_e9.5_linkage.csv
  - https://mela.wi.mit.edu/downloads/Table_S4_e9.5_fate_restricted_clades.csv
- All three direct downloads failed through the available retrieval route. No CSV bytes, headers, row counts, checksums or requested-ID rows were obtained.
- Checked the MELA Zenodo dataset record 10.5281/zenodo.23088914. It lists the processed embryo H5TD files and combined metadata/character/spatial/UMAP/scVI tables; the three supplementary CSV payloads were not listed in the indexed record content inspected.
- Thus S2/S3/S4 remain `CATALOG_CONFIRMED / RAW_CSV_NOT_RETRIEVED`. Do not substitute the heart notebook, cell_types.csv, figures, or other independent marker literature for the exact supplementary tables.

### 4. Evidence interpretation
- Heart-field grouping and analysis design: `SOURCE_CODE_RETRIEVED / NOT_EXECUTED`.
- Exact S2 marker/rationale rows: `PENDING`.
- Exact S3 pairwise linkage statistics, p-values and variance: `PENDING`.
- Exact S4 fate-restricted clade counts, sizes and timing: `PENDING`.
- MELA remains mouse lineage evidence; HESTA remains human spatial-expression evidence. Cross-species mapping must remain a separately labeled hypothesis and cannot infer human lineage from spatial overlap.

### 5. Next actions
1. Continue locating the exact supplementary CSV payloads from the publisher/official MELA download links or an authoritative mirror.
2. If direct retrieval remains unavailable, request the user to provide the three CSV files for byte-level inspection.
3. Once obtained, record exact headers, row counts, requested subtype ID filters, source bytes and checksums actually computed.
4. Only after S2-S4 are extracted, connect the mouse evidence to selected HESTA human heart/lung sections through explicit orthology and anatomical-expression checks.

Sources:
- MELA download catalogue: https://mela.wi.mit.edu/download/
- MELA Zenodo dataset: https://zenodo.org/records/23088914
- MELA heart vignette: https://github.com/jweissmanlab/MELA-2026/blob/v1/vignettes/heart.ipynb
- MELA repository: https://github.com/jweissmanlab/MELA-2026

END RUN 004 — previous records preserved.


## APPEND-ONLY UPDATE — RUN 005 — 2026-12-07

### Published-paper / preprint cross-check: heart-lineage findings
The MELA heart-specific article text was located in the authors' bioRxiv preprint (DOI 10.64898/2026.05.07.722278; the final Cell article is DOI 10.1016/j.cell.2026.09.050). The following are author-reported results from the preprint text, not values re-computed from the missing CSV files:
- 12 cardiac cell subtypes were annotated across E8.0-E10.0.
- Mean pairwise ancestral linkage resolves FHF, anterior SHF (aSHF) and posterior SHF (pSHF) as distinct heart-field domains.
- Right ventricular and left ventricular populations are not closely related by lineage linkage despite shared cardiomyocyte transcriptional programs.
- AV-canal cells show strong linkage to both FHF and pSHF.
- Epicardial and endocardial populations are largely segregated; epicardium retains some linkage to inflow-tract-associated lineages.
- The study reports 4,559 heart-restricted clades, with minimal overlap between clades contributing to aSHF and pSHF.
- Heart-field restriction is sequential in the reported analysis: FHF earliest, then aSHF, then pSHF.
- The preprint reports a median delay of 1.05 days between mesoderm fate restriction and heart fate restriction.
- 38.7% of heart-restricted clades showed significantly higher within-clade transcriptional similarity than random same-cell-type comparisons; 68.7% of endocardial cells came from endocardial-biased clades.

Interpretation guard: these are published/preprint narrative and figure-caption results, not a substitute for the exact MELA Table S2/S3/S4 CSV rows. The original supplementary files remain not retrieved; no row-level statistics were copied or inferred from the figures.

Sources:
- bioRxiv preprint full text: https://www.biorxiv.org/content/10.64898/2026.05.07.722278v1.full
- Final Cell article DOI: https://doi.org/10.1016/j.cell.2026.09.050
- Heart vignette code: https://github.com/jweissmanlab/MELA-2026/blob/v1/vignettes/heart.ipynb

END RUN 005 — prior records preserved.


## APPEND-ONLY UPDATE — RUN 006 — 2026-12-07

### 1. Internal archive and Heart-room governance recheck
- Internal Library/conversation search found NEBULA portable knowledge core, AI Studio lab records and NUPB-001 master export. These reiterate ADD_MORE_NEVER_ERASE, VERIFY_BEFORE_INTEGRATION, USER_PROVIDED!=VERIFIED, UNKNOWN_SOURCE=HOLD, SIMULATION_ONLY and protection of health/personal/secret data.
- No original MELA S2/S3/S4 CSV bytes or HESTA H5AD matrices were found in the searched Library/conversation scope. This is limited-scope search, not proof that no copy exists elsewhere.
- Read GitHub echo/room-index.json, echo/heart/README.md and docs/NEBULA_GITHUB_HEART_AUTHORITY_GOVERNANCE_2026-12-07.md on n001-bridge-live.
- Heart charter delegates routine public-source research, read-only inspection and reversible additive documentation on n001-bridge-live. Repository is public; only public-safe research metadata is committed. No private health/personal data, credentials, H5AD payloads, or other large biological files are copied into public GitHub.
- Heart README says scheduled heartbeat is staged/dormant; no continuous heartbeat or background agent is claimed. main untouched.

### 2. MELA data/software record identity correction
The current authoritative records inspected establish distinct Zenodo records:
- MELA processed embryo data v1: record 19892785, DOI 10.5281/zenodo.19892785; H5TD lineage/expression files, 80.2 GB.
- MELA processed data v2: record 23088914, DOI 10.5281/zenodo.23088914; H5TD plus combined CSV tables (cell metadata, characters, spatial scores, scVI, UMAP), 83.8 GB. The indexed file list inspected does not list Table S2/S3/S4.
- MELA analysis software v1: record 23111502, DOI 10.5281/zenodo.23111502; final publication code archive, 6.5 MB.
- The MELA website's official download catalogue separately lists supplementary Table S2 (224 KB), S3 (476 KB), S4 (15 KB), and S5 (51 KB).

Correction to earlier records: the prior RUN 003/RUN 004 note that referred to 10.5281/zenodo.19892784 as the processed-data DOI is incorrect; use 19892785 for the v1 data record and 23088914 for v2. 22833553 should not be used as the confirmed v1 software identifier; the inspected final-code record is 23111502. Preserve the earlier statements as historical audit trail; this section corrects their interpretation without deleting them.

Official supplementary CSV endpoints were retried; the available retrieval route could not fetch the file bytes. No S2/S3/S4 headers, row counts, subtype rows or checksums are claimed. Status remains CATALOG_CONFIRMED / RAW_CSV_NOT_RETRIEVED.

### 3. MELA analysis scope refinement
- The 17 requested subtype IDs (72,73b,73c,74,75a-f,79,80a-e,88) remain the upstream sLPM screening set. ID 88 remains a lineage conflict/HOLD pending original table context.
- Do not limit the whole cardiac lineage analysis to these 17 IDs. The S2/S3/S4 crosswalk must additionally include all MELA cardiac cell subtypes and heart-field annotations: FHF, aSHF, pSHF, JCF, epicardial and endocardial populations, plus relevant mesoderm progenitors. Exact subtype identifiers must come from S2, not be guessed from notebook labels.
- S2 is for curated cell identity, markers and rationale; S3 is for annotated E9.5 pairwise ancestral linkage; S4 is for fate-restricted clade statistics. The MELA heart vignette is analysis code, not a substitute for these supplementary tables.

### 4. HESTA human sample selection — metadata verified, matrices not yet downloaded
HESTA/GEO GSE326326 is Homo sapiens, Stereo-seq, CS12–CS23; GEO reports 77 sections across 13 embryos, 50 organs and 198 substructures. Raw sequencing data are not provided in GEO due to privacy; processed HESTA.h5ad files contain raw and normalized counts, and GEF files contain raw counts.

Prioritized pilot sections selected from HESTA portal tissue annotations and cross-checked against GEO sample records:
- CS12-13, Embryo2, Section3: GSM9629296, CS12-13_E2S3, female; Heart + Lung Primordium; H5AD 706.2 MB; GEF 7.6 GB.
- CS14-15, Embryo1, Section3: GSM9629304, CS14-15_E1S3, female; Heart + Lung Primordium; H5AD 771.7 MB; GEF 7.5 GB.
- CS17, Embryo1, Section9: GSM9629329, CS17_E1S9, male; Heart + Lung Primordium; H5AD 1.7 GB; GEF 11.8 GB.

These samples offer tissue-co-located pilot observations across three stages. Sex differs at CS17; stage comparisons must record sex and section/embryo as covariates and must not be presented as a matched longitudinal series. The portal additionally lists organ-pathway objects Heart.pathway.h5ad (CS12-13, CS14-15, CS17, CS18, CS19, CS20, CS23) and Lung_Primordium.pathway.h5ad (CS12-13, CS14-15, CS17); their payload sizes and exact metadata schema have not yet been inspected.

### 5. GATA6 query contract and current status
- Species: human only in HESTA; gene symbol GATA6 must be mapped to the actual feature ID in each H5AD before querying.
- Grouping: Carnegie stage × embryo/section × tissue/substructure × spatial cluster (where available).
- Output fields: feature ID/name, matrix layer, number of spots, number expressing >0, detection fraction, mean/median raw count, mean normalized expression, and coordinate summaries. Keep raw and normalized measures separate.
- Tissue groups: Heart, Lung Primordium, and context tissues available in the selected section (e.g. Mesenchyme, Pharyngeal/Branchial Arch) only when annotation is present. Do not treat spot labels as cell identities.
- HESTA portal has a Gene overview interface and organ-gene atlas, but no actual GATA6 expression values were extracted in this run. H5AD/GEF payload download and matrix query remain NOT_EXECUTED / PENDING_ACCESS.
- Do not infer lineage ancestry from spatial co-location or GATA6 expression. HESTA is spatial-expression evidence; MELA PEtracer is mouse lineage evidence. Cross-species mapping remains a separate orthology/anatomical hypothesis layer.

### 6. Evidence ledger
- Heart-room governance: GITHUB_OBSERVED.
- Internal archive search: SEARCHED_LIMITED_SCOPE / NO_RAW_SOURCE_FOUND.
- MELA data records 19892785 and 23088914: SOURCE_VERIFIED; v1 software record 23111502: SOURCE_VERIFIED.
- MELA S2/S3/S4 catalogue: SOURCE_VERIFIED; raw CSV payloads: NOT_RETRIEVED.
- HESTA GSE326326 and selected sample metadata: SOURCE_VERIFIED.
- HESTA selected H5AD/GEF payloads: NOT_DOWNLOADED.
- GATA6 expression: NOT_QUERIED.
- Cross-species lineage integration: HOLD.
- GitHub public documentation update: permitted additive action; no biological data payloads written.

### 7. Next steps
1. Obtain official MELA S2/S3/S4 CSV bytes or user-supplied copies; compute checksums only after retrieval.
2. Obtain one manageable HESTA Heart/Lung Primordium pilot H5AD or a portal-exported GATA6 table; inspect .obs, .var, matrix layers and spatial coordinates before query.
3. Run GATA6 query and validate spot counts, tissue labels, feature mapping and normalization semantics.
4. Extend to CS14-15 and CS17 only after the pilot passes schema/data-quality checks.
5. Build mouse-only lineage table and human-only spatial-expression table; compare only after explicit orthology/anatomical matching.

Sources:
- MELA official download catalogue: https://mela.wi.mit.edu/download/
- MELA data v1: https://zenodo.org/records/19892785
- MELA data v2: https://zenodo.org/records/23088914
- MELA final code v1: https://zenodo.org/records/23111502
- MELA repository: https://github.com/jweissmanlab/MELA-2026
- HESTA GEO series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326
- HESTA download portal: https://db.cngb.org/hesta/download/
- GSM9629296: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629296
- GSM9629304: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629304
- GSM9629329: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629329

END RUN 006 — all previous records preserved.


## APPEND-ONLY UPDATE — RUN 007 — 2026-12-07 03:12 +07

### 1. MELA curated hierarchy file retrieved and exact subtype filter completed
Retrieved upstream MELA v1 `data/cell_types.csv` from:
https://raw.githubusercontent.com/jweissmanlab/MELA-2026/v1/data/cell_types.csv

Header:
`cell_subtype,cell_type,cluster,lineage,germ_layer,type_color,id,subtype_id,subtype_color`

The requested subtype IDs were filtered against the actual file. Results:
- 72 Epicardium — parent Epicardium; cluster Splanchnic mesoderm; lineage Lateral plate mesoderm; germ layer Mesoderm.
- 73b Left ventricle — parent First heart field; cluster Splanchnic mesoderm; lineage Lateral plate mesoderm; Mesoderm.
- 73c Atrioventricular canal — parent First heart field; cluster Splanchnic mesoderm; lineage Lateral plate mesoderm; Mesoderm.
- 74 Juxtacardiac field — parent Juxtacardiac field; cluster Splanchnic mesoderm; lineage Lateral plate mesoderm; Mesoderm.
- 75a Second heart field (anterior) — parent Second heart field; cluster Splanchnic mesoderm; lineage Lateral plate mesoderm; Mesoderm.
- 75b Outflow tract — parent Second heart field; cluster Splanchnic mesoderm; lineage Lateral plate mesoderm; Mesoderm.
- 75c Right ventricle — parent Second heart field; cluster Splanchnic mesoderm; lineage Lateral plate mesoderm; Mesoderm.
- 75d Second heart field (posterior) — parent Second heart field; cluster Splanchnic mesoderm; lineage Lateral plate mesoderm; Mesoderm.
- 75e Atria — parent Second heart field; cluster Splanchnic mesoderm; lineage Lateral plate mesoderm; Mesoderm.
- 75f Inflow tract — parent Second heart field; cluster Splanchnic mesoderm; lineage Lateral plate mesoderm; Mesoderm.
- 79 Mesothelium — parent Mesothelium; cluster Splanchnic mesoderm; lineage Lateral plate mesoderm; Mesoderm.
- 80a Splanchnic mesoderm — parent/cluster Splanchnic mesoderm; lineage Lateral plate mesoderm; Mesoderm.
- 80b Splanchnic mesoderm (cardiopulmonary) — parent/cluster Splanchnic mesoderm; lineage Lateral plate mesoderm; Mesoderm.
- 80c Splanchnic mesoderm (gastric) — parent/cluster Splanchnic mesoderm; lineage Lateral plate mesoderm; Mesoderm.
- 80d Splanchnic mesoderm (intestinal) — parent/cluster Splanchnic mesoderm; lineage Lateral plate mesoderm; Mesoderm.
- 80e Splanchnic mesoderm (septum transversum) — parent/cluster Splanchnic mesoderm; lineage Lateral plate mesoderm; Mesoderm.
- 88 Pharyngeal mesoderm — parent Pharyngeal mesoderm; cluster Splanchnic mesoderm; lineage Paraxial mesoderm; Mesoderm.

### 2. Scope interpretation refinement
- 16/17 rows have lineage=Lateral plate mesoderm. ID 88 has lineage=Paraxial mesoderm despite cluster=Splanchnic mesoderm; keep it HOLD from sLPM lineage grouping pending original S2 context.
- The 17 IDs are not a homogeneous upstream progenitor pool. They include epicardium, FHF and SHF-associated cardiac/anatomical populations, JCF, mesothelium and broad/visceral splanchnic mesoderm. Preserve their subtype/state labels; do not infer developmental sequence from numeric IDs.
- The full lineage crosswalk must include all relevant cardiac and mesodermal subtypes from S2/S3/S4, not only the 17-ID screening subset.

### 3. S2 annotation pipeline source inspected
Retrieved `annotation/5_final_claude_annotation.py`. It reads `annotation/results/cell_types_annotated.csv` and adds description/rationale using lineage, germ layer, stages present, cell counts, global markers and local markers. This confirms the annotation pipeline design but does not provide S2 marker/rationale rows. Script not executed; no marker values inferred.

The heart dynamics notebook source was inspected for its clade/progenitor output schema but not executed; no S3/S4-derived values were recalculated.

### 4. DOI/version identity clarification
The MELA repository README and final paper cite processed-data DOI 10.5281/zenodo.19892784; the indexed Zenodo record 19892785 is the v1 version record, and 23088914 is v2. Preserve the paper/repository DOI reference and the versioned record identity together; do not mark 19892784 simply incorrect.

The repository README cites software DOI 10.5281/zenodo.22833553; indexed record 22833554 is a v0 software archive, while 23111502 is separately indexed as final publication code v1. Preserve distinct source/version references. RUN 006's mention of 23111502 refers to the inspected v1 record, not a deletion of the repository's earlier citation.

### 5. HESTA GATA6 identifiers and query status
HEST A help page confirms Gene overview spatial maps across sections and Organ Atlas gene matrices; interface capability is confirmed, but no GATA6 values were extracted.
NCBI Gene identifies human GATA6 as NCBI Gene 2627, HGNC:4174, Ensembl ENSG00000141448. The Ensembl ID is a candidate only; actual HESTA `.var` feature mapping must be checked per H5AD.
GEO records confirm HESTA.h5ad includes raw and normalized counts and GEF includes raw counts. H5AD downloads were not retrieved through the current environment; GATA6 matrix query remains NOT_EXECUTED.

### 6. Evidence ledger update
- Exact 17-ID filter from MELA curated hierarchy: UPSTREAM_SOURCE_RETRIEVED / FILTER_COMPLETED.
- ID 88 cluster/lineage discordance: SOURCE_FILE_OBSERVED / HOLD.
- Subtype/state heterogeneity across 17 IDs: CURATED_HIERARCHY_OBSERVED.
- S2/S3/S4 raw supplementary payloads: NOT_RETRIEVED.
- S2 annotation code: SOURCE_CODE_RETRIEVED / NOT_EXECUTED.
- HESTA gene overview: INTERFACE_CONFIRMED / NO_QUERY_RESULT.
- Human GATA6 identifiers: SOURCE_VERIFIED / HESTA_FEATURE_MAPPING_PENDING.
- HESTA H5AD payloads and GATA6 expression: NOT_RETRIEVED / NOT_QUERIED.
- Mouse lineage × human spatial-expression integration: HOLD.

### 7. Sources added
- MELA curated hierarchy: https://raw.githubusercontent.com/jweissmanlab/MELA-2026/v1/data/cell_types.csv
- MELA S2 annotation script: https://github.com/jweissmanlab/MELA-2026/blob/v1/annotation/5_final_claude_annotation.py
- MELA heart dynamics notebook: https://github.com/jweissmanlab/MELA-2026/blob/v1/fate/6_cell_type_dynamics.ipynb
- MELA repository: https://github.com/jweissmanlab/MELA-2026
- MELA download catalogue: https://mela.wi.mit.edu/download/
- MELA data v1/v2: https://zenodo.org/records/19892785 ; https://zenodo.org/records/23088914
- MELA final publication code v1: https://zenodo.org/records/23111502
- HESTA help and Gene overview: https://db.cngb.org/hesta/help/ ; https://db.cngb.org/hesta/gene.overview/
- NCBI Gene GATA6: https://www.ncbi.nlm.nih.gov/gene/2627

END RUN 007 — previous records preserved.


## APPEND-ONLY UPDATE — RUN 008 — 2026-12-07

### 1. MELA S2-equivalent source file retrieved
Retrieved upstream MELA v1 file:
`annotation/results/cell_subtypes_annotated.csv`
URL: https://raw.githubusercontent.com/jweissmanlab/MELA-2026/v1/annotation/results/cell_subtypes_annotated.csv

Observed:
- 228,522 bytes of UTF-8 CSV text.
- 142 data rows, 12 columns.
- Fields: subtype_id, cell_subtype, cell_type, cluster, lineage, germ_layer, stages, n_cells, global_markers, local_markers, description, rationale.
- MELA download catalogue lists Table S2 at 224 KB and describes it as cell subtypes with markers and rationale. The upstream repository file matches the catalogue's scope, row count and schema, but byte identity with the separate official download endpoint has not been checksum-verified.
- CSV parsing completed with quoted-field handling; source rows were not edited.

### 2. Core S2 crosswalk extracted
Additional cardiac/mesoderm IDs beyond the original 17-ID set:
- 71 Lateral plate mesoderm: E8.0; n_cells=1,395; Gata6, Twist1, Foxf1, Aldh1a2 among global/local markers.
- 73a First heart field: E8.0; n_cells=487; Myl7, Actc1, Ttn, Myl4, Tnnt2.
- 84 Endocardial cell: E8.5-E10.0; n_cells=3,701; Tbx20, Gata4, Nfia, Ramp2, Calcrl.

Original requested heart-associated subset includes:
- 72 Epicardium: E9.0-E10.0; 2,516 cells; Tbx18, Wt1, Upk3b.
- 73b Left ventricle: E8.5-E10.0; 3,462 cells; Actc1, Ttn, Tnnt2, Myl2, Myh7, Nppa.
- 73c Atrioventricular canal: E8.5-E10.0; 1,356 cells; Bmp2, Rspo3, Tbx5, Wnt2, Rgs6.
- 74 Juxtacardiac field: E8.0-E10.0; 4,225 cells; Twist1, Ccbe1, Mest, Dlk1, Tmsb4x.
- 75a Anterior SHF: E8.0-E10.0; 4,005 cells; Isl1, Irx3, Myl7, Mecom, Runx1t1.
- 75b Outflow tract: E9.0-E10.0; 2,074 cells; Isl1, Mef2c, Mecom, Rgs5, Tnni1.
- 75c Right ventricle: E8.5-E10.0; 2,882 cells; Ttn, Actc1, Myl7, Dlk1, Mecom, Myh7.
- 75d Posterior SHF: E8.0, E8.5, E9.0, E10.0; 3,136 cells; Gata6, Wnt2, Sfrp5, Nr2f2, Ryr2.
- 75e Atria: E8.5-E10.0; 3,413 cells; Myh6, Nr2f2, Myl7, Myl4, Rgs6.
- 75f Inflow tract: E9.0-E10.0; 5,318 cells; Shox2, Erbb4, Myl4, Ryr2, Zfpm2.
- 79 Mesothelium: E9.5-E10.0; 506 cells; Aldh1a2, Upk3b, Dach2, Epha7.
- 80a Splanchnic mesoderm: E8.5, E9.0, E10.0; 21,839 cells; Foxf1, Hand1, Cdx4, Hoxc8, Csrp2.
- 80b Cardiopulmonary splanchnic mesoderm: E8.5-E10.0; 10,176 cells; Foxf1, Tbx5, Ryr2, Osr1, Slit3.
- 80c Gastric splanchnic mesoderm: E9.5-E10.0; 6,254 cells; Barx1, Foxf1, Pdgfra.
- 80d Intestinal splanchnic mesoderm: E8.5-E10.0; 15,739 cells; Foxf1, Hand1, Col3a1, Dlk1.
- 80e Septum-transversum splanchnic mesoderm: E8.5-E10.0; 6,642 cells; Gata4, Gata6, Zfpm2, Dlk1, Ptn.
- 88 Pharyngeal mesoderm: E8.5-E10.0; 17,528 cells; Tbx1, Eya1, Eya4, Tshz2, Cdh11; curated lineage label remains Paraxial mesoderm.

All n_cells values are aggregate dataset cell counts, not clade sizes or stage-specific progenitor pool estimates. Stages are presence annotations, not proof of direct ancestry.

### 3. Mouse Gata6 marker observation
Gata6 appears in MELA S2 marker lists for:
- 71 Lateral plate mesoderm (global and local marker lists).
- 75d Posterior SHF (global marker list).
- 80e Septum-transversum splanchnic mesoderm (global marker list).

This is mouse marker-list evidence only. It is not a per-cell expression query, spatial expression map, or lineage proof. Keep it separate from the pending human HESTA GATA6 query.

### 4. Interpretation and evidence boundaries
- S2 supports curated identity, stage presence, aggregate cell counts and marker context; it does not establish ancestor-descendant edges. S3 and S4 remain required for exact ancestral linkage and fate-restricted clade statistics/timing.
- The 17 requested IDs are heterogeneous: progenitor/field labels, anatomical cardiac populations, epicardium, mesothelium and visceral splanchnic subtypes. Do not model them as 17 equivalent progenitors or infer lineage order from numeric IDs.
- 88 remains a cluster/lineage discordance: cluster=Splanchnic mesoderm, lineage=Paraxial mesoderm. Keep it HOLD from LPM-only grouping.
- 80c/80d are gastric/intestinal splanchnic comparators, not automatically cardiac progenitors.
- 72 Epicardium and 79 Mesothelium are not myocardial cardiomyocytes; 84 Endocardial cell is a distinct cardiac-associated population.
- S2's n_cells are not progenitor pool sizes or clade sizes.
- The actual lineage edges still require S3/S4 or reproducible re-analysis of lineage TreeData.

### 5. Evidence ledger update
- MELA upstream S2-equivalent CSV: SOURCE_RETRIEVED / 142 ROWS PARSED.
- 17-ID marker/stage/count crosswalk: COMPLETED_FROM_SOURCE.
- Additional LPM/FHF/endocardial IDs 71, 73a, 84: COMPLETED_FROM_SOURCE.
- Mouse Gata6 marker-list appearances in 71, 75d, 80e: OBSERVED_IN_S2.
- Exact official download byte identity: NOT_CHECKSUM_VERIFIED.
- S3/S4 payloads and exact values: NOT_RETRIEVED.
- Lineage recomputation: NOT_EXECUTED.
- HESTA human GATA6: NOT_QUERIED.
- Mouse lineage × human spatial expression merge: HOLD.

### 6. New source
https://github.com/jweissmanlab/MELA-2026/blob/v1/annotation/results/cell_subtypes_annotated.csv

END RUN 008 — previous records preserved.


## APPEND-ONLY UPDATE — RUN 009 — 2026-12-07

### 1. MELA S3 official catalogue and code-derived schema
Official MELA catalogue confirms Table S3 = E9.5 pairwise linkage values with annotation (476 KB):
https://mela.wi.mit.edu/downloads/Table_S3_e9.5_linkage.csv

Inspected MELA v1:
- `fate/3_annotate_linkage.py`
- `fate/ancestral_linkage.py`

The annotation code expects fields `source,target,norm_value,z_score,p_value,source_n,target_n`, then appends `proposed_explanation,novelty`. The computation code specifies permutation testing (100 permutations), two-sided alternative and non_target permutation mode, writing per-embryo/grouped linkage CSVs.

These fields are CODE_DERIVED_EXPECTED_SCHEMA only; the official S3 CSV itself was not retrieved. Direct download host resolution failed in the execution environment. No S3 bytes, headers, row count, checksum or values are claimed.

### 2. MELA S4 official catalogue and notebook-derived analysis recipe
Official MELA catalogue confirms Table S4 = E9.5 fate-restricted clade statistics (15 KB):
https://mela.wi.mit.edu/downloads/Table_S4_e9.5_fate_restricted_clades.csv

Inspected `fate/6_cell_type_dynamics.ipynb`. The source notebook snapshot has empty outputs and null execution counts for relevant cells; it was not executed. Code defines progenitor identification from lineage trees, filters `total_descendants > 1 & stage == 'E9.5'`, groups by embryo/stage/fate/lineage, and calculates mean_time, mean_size (mean fate_descendants) and n_progenitors (unique node count). It saves cell-type and cell-subtype progenitor statistics and descendant assignments. Separate fate restriction analysis uses commitment threshold 0.9 and half-stage bins.

These are NOTEBOOK_DERIVED_ANALYSIS_DEFINITIONS, not actual S4 headers or values. Direct S4 download host resolution failed; no S4 bytes, headers, row count, checksum or values are claimed.

### 3. HESTA primary pilot refined to a male-only Heart comparison
GEO and HESTA catalogue metadata support this male-only primary Heart cohort:
- CS12–13: GSM9629291 / CS12-13_E1S2, male, H5AD 199.0 MB.
- CS14–15: GSM9629316 / CS14-15_E3S1, male, H5AD 785.3 MB.
- CS17: GSM9629329 / CS17_E1S9, male, H5AD 1.7 GB.

This reduces sex as a confound for cross-stage Heart analysis, but it is not a longitudinal series and embryos/sections differ. Preserve embryo and section identifiers.

Secondary tissue-context sample:
- CS12–13 GSM9629296 / CS12-13_E2S3, female, H5AD 706.2 MB; HESTA catalogue lists both Heart and Lung Primordium.
Do not include this female sample in the male-only primary cohort. It can be used as a separate CS12–13 Heart/Lung context sample with explicit sex imbalance if compared with later male samples.

The HESTA catalogue also lists bin50.substructure.h5ad candidates for CS12–13 E1S2, CS12–13 E2S3, CS14–15 E3S1 and CS17 E1S9. Sizes, exact layers and feature identifiers were not exposed. Treat these as potentially more manageable spatial-bin files, not confirmed raw-count matrices until inspected.

### 4. HESTA GATA6 portal and measurement semantics
HEST A Help describes Gene Overview search across dataset sections and Organ Atlas / Organs-Gene as m bin50 × n genes spatial expression matrices. The static Gene Overview page exposes species and gene selectors but displayed a default gene, not a GATA6 result. No GATA6 search or expression extraction occurred.

GEO sample metadata confirms HESTA.h5ad contains raw and normalized counts, and GEF contains raw counts. The exact feature identifier for human GATA6 must be verified in each H5AD `.var`; candidate Ensembl mapping is not enough. Inspect `.obs`, `.var`, `.layers`, `.raw`, `X` semantics and spatial coordinate fields before querying. Report bins/spots, not cells.

### 5. Retrieval status
- S3/S4 catalogue entries and official download URLs: SOURCE_CONFIRMED.
- S3/S4 direct payload retrieval: FAILED / NOT_RETRIEVED (download host could not resolve).
- S3 expected annotation fields: CODE_DERIVED.
- S4 analysis recipe: NOTEBOOK_INSPECTED / NOT_EXECUTED.
- HESTA primary male sample metadata: SOURCE_VERIFIED.
- HESTA secondary female CS12–13 Heart/Lung sample: SOURCE_VERIFIED.
- HESTA bin50 substructure files: CATALOG_LISTED / size and layers unknown.
- HESTA H5AD payloads: NOT_RETRIEVED.
- Human GATA6 feature mapping: NOT_VERIFIED.
- Human GATA6 expression: NOT_QUERIED.
- Mouse lineage × human spatial expression: HOLD.

### 6. Sources added
- MELA S3/S4 catalogue: https://mela.wi.mit.edu/download/
- MELA S3: https://mela.wi.mit.edu/downloads/Table_S3_e9.5_linkage.csv
- MELA S4: https://mela.wi.mit.edu/downloads/Table_S4_e9.5_fate_restricted_clades.csv
- MELA linkage code: https://github.com/jweissmanlab/MELA-2026/blob/v1/fate/3_annotate_linkage.py
- MELA linkage computation: https://github.com/jweissmanlab/MELA-2026/blob/v1/fate/ancestral_linkage.py
- MELA cell type dynamics notebook: https://github.com/jweissmanlab/MELA-2026/blob/v1/fate/6_cell_type_dynamics.ipynb
- HESTA GEO series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326
- GSM9629291: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629291
- GSM9629316: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629316
- GSM9629329: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629329
- GSM9629296: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629296
- HESTA help/download/Gene Overview: https://db.cngb.org/hesta/help/ ; https://db.cngb.org/hesta/download/ ; https://db.cngb.org/hesta/gene.overview/

END RUN 009 — previous records preserved.
