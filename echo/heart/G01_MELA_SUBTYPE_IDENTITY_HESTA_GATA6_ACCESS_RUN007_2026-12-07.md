<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.577133+07:00; TIMEZONE=Asia/Bangkok -->
# G01 — MELA subtype identity crosswalk and HESTA GATA6 access audit / RUN 007

Date: 2026-12-07
Local time: 03:12 +07
Root: 1co-TGPSC-Hold
Project: NEBULA N-001
Room: echo/heart/
Mode: RESEARCH_DOCUMENTATION_ONLY
Version: NO_VERSION
Policy: ADD_MORE_NEVER_ERASE
Branch: n001-bridge-live

## 1. Scope and governance
This run continues RUN 006 under the Heart-room research and additive-documentation authority. The branch head was rechecked before writing: c9355e333ed1c92d091d591a7132fe0136f23472. Only public-source metadata and analysis notes are stored. No private health data, credentials, H5AD/GEF payloads, device actions, deployment, or main-branch changes.

The browser connector was unavailable because this conversation did not originate in a connected browser context. This did not block public GitHub source retrieval through the connected GitHub app.

## 2. Exact requested MELA subtype IDs — curated hierarchy retrieved
Retrieved the upstream MELA v1 file:
https://raw.githubusercontent.com/jweissmanlab/MELA-2026/v1/data/cell_types.csv

The file header is:
cell_subtype,cell_type,cluster,lineage,germ_layer,type_color,id,subtype_id,subtype_color

The 17 requested subtype IDs were filtered from the retrieved file. These are exact curated hierarchy annotations from data/cell_types.csv; they are NOT the full supplementary Table S2 marker/rationale payload.

| subtype_id | cell_subtype | parent cell_type | cluster | lineage | germ_layer |
|---|---|---|---|---|---|
| 72 | Epicardium | Epicardium | Splanchnic mesoderm | Lateral plate mesoderm | Mesoderm |
| 73b | Left ventricle | First heart field | Splanchnic mesoderm | Lateral plate mesoderm | Mesoderm |
| 73c | Atrioventricular canal | First heart field | Splanchnic mesoderm | Lateral plate mesoderm | Mesoderm |
| 74 | Juxtacardiac field | Juxtacardiac field | Splanchnic mesoderm | Lateral plate mesoderm | Mesoderm |
| 75a | Second heart field (anterior) | Second heart field | Splanchnic mesoderm | Lateral plate mesoderm | Mesoderm |
| 75b | Outflow tract | Second heart field | Splanchnic mesoderm | Lateral plate mesoderm | Mesoderm |
| 75c | Right ventricle | Second heart field | Splanchnic mesoderm | Lateral plate mesoderm | Mesoderm |
| 75d | Second heart field (posterior) | Second heart field | Splanchnic mesoderm | Lateral plate mesoderm | Mesoderm |
| 75e | Atria | Second heart field | Splanchnic mesoderm | Lateral plate mesoderm | Mesoderm |
| 75f | Inflow tract | Second heart field | Splanchnic mesoderm | Lateral plate mesoderm | Mesoderm |
| 79 | Mesothelium | Mesothelium | Splanchnic mesoderm | Lateral plate mesoderm | Mesoderm |
| 80a | Splanchnic mesoderm | Splanchnic mesoderm | Splanchnic mesoderm | Lateral plate mesoderm | Mesoderm |
| 80b | Splanchnic mesoderm (cardiopulmonary) | Splanchnic mesoderm | Splanchnic mesoderm | Lateral plate mesoderm | Mesoderm |
| 80c | Splanchnic mesoderm (gastric) | Splanchnic mesoderm | Splanchnic mesoderm | Lateral plate mesoderm | Mesoderm |
| 80d | Splanchnic mesoderm (intestinal) | Splanchnic mesoderm | Splanchnic mesoderm | Lateral plate mesoderm | Mesoderm |
| 80e | Splanchnic mesoderm (septum transversum) | Splanchnic mesoderm | Splanchnic mesoderm | Lateral plate mesoderm | Mesoderm |
| 88 | Pharyngeal mesoderm | Pharyngeal mesoderm | Splanchnic mesoderm | Paraxial mesoderm | Mesoderm |

### Interpretation correction
- 16/17 rows carry the curated lineage label Lateral plate mesoderm; ID 88 is explicitly labeled Paraxial mesoderm despite its Splanchnic mesoderm cluster. Keep ID 88 as a lineage/cluster discordance and HOLD it from the sLPM set pending the original supplementary context.
- The 17 rows are not a homogeneous upstream progenitor population. They include Epicardium, ventricular/AV-canal/atrial/outflow/inflow differentiated or regionally annotated cardiac populations, JCF, mesothelium, broad splanchnic mesoderm and visceral/cardiopulmonary subtypes. Analyze these as a screening crosswalk with stage/state labels, not as 17 equivalent progenitors.
- For a developmental path, distinguish true upstream splanchnic mesoderm progenitor states (e.g. 80-series where supported by stage and marker data) from heart-field progenitors and downstream anatomical/cardiac-associated populations. Do not infer developmental order from subtype ID numbering.
- The complete cardiac lineage universe still requires all cardiac-related subtypes and all relevant mesoderm ancestors in S2/S3/S4, not just this 17-ID subset.

## 3. What the S2 annotation pipeline confirms — and does not confirm
Retrieved and inspected upstream source:
https://github.com/jweissmanlab/MELA-2026/blob/v1/annotation/5_final_claude_annotation.py

The script reads annotation/results/cell_types_annotated.csv and adds description/rationale fields. Its prompt uses lineage, germ layer, stages present, number of cells, global markers and local markers. The script is source-code evidence for how annotation is generated; it does not supply the missing S2 CSV rows or their marker values. The script was not executed in this run.

The heart lineage dynamics notebook was also inspected. It saves cell-type progenitor, descendant and progenitor-statistics outputs from analysis of the lineage TreeData. It was not executed and no derived clade table values were recalculated.

## 4. MELA archive identifier clarification
The upstream MELA repository README and the final paper cite the processed-data DOI 10.5281/zenodo.19892784. The indexed Zenodo page for record 19892785 identifies a v1 dataset record, while record 23088914 identifies v2. Preserve both the paper/repository DOI reference and the versioned record identity; do not label 19892784 simply “wrong” or silently replace the citation.

For code, the repository README cites 10.5281/zenodo.22833553; indexed Zenodo record 22833554 is a v0 software archive, while record 23111502 is separately indexed as final publication code v1. Preserve these as distinct source/version references. The previous RUN 006 correction should be read as identifying the inspected v1 record, not as erasing the repository/paper's earlier DOI citation.

## 5. HESTA GATA6 — identifiers and access status
The HESTA help page confirms a Gene overview interface for searching genes and viewing spatial maps across sections, and an Organ Atlas gene view representing spatial expression as bin50-by-gene matrices. This confirms interface capability only; it does not provide GATA6 values.

NCBI Gene identifies human GATA6 as:
- NCBI Gene: 2627
- HGNC: HGNC:4174
- Ensembl: ENSG00000141448
- Organism: Homo sapiens
This Ensembl identifier is a candidate mapping for HESTA feature lookup, not yet verified against each H5AD .var index. Resolve the actual feature key per file before counting expression.

GEO sample pages confirm HESTA H5AD supplementary files contain raw and normalized counts and GEF contains raw counts. GEO page links expose the H5AD downloads, but the current execution environment could not resolve the external download hosts; no H5AD bytes were retrieved. The HESTA Gene overview page was inspected, but no live GATA6 query results were extracted. Browser connector control was unavailable in this session.

Current status:
- Human GATA6 identifiers: SOURCE_VERIFIED at NCBI Gene.
- HESTA gene overview feature: INTERFACE_CONFIRMED.
- GATA6 feature ID in HESTA .var: NOT_VERIFIED.
- HESTA matrix download: NOT_RETRIEVED.
- GATA6 spatial expression values: NOT_QUERIED.
- Human HESTA × mouse MELA lineage integration: HOLD.

## 6. Next execution gates
1. Obtain the exact Table S2/S3/S4 CSV payloads from the MELA download links or user-provided source files; record headers, rows, subset matches and checksums only after bytes are obtained.
2. Obtain one HESTA pilot H5AD or a portal-exported GATA6 table; inspect .obs, .var, layers, counts and spatial coordinates.
3. Confirm whether ENSG00000141448 is present as a feature key or map the displayed GATA6 symbol to the exact HESTA feature identifier.
4. Query human GATA6 by Carnegie stage × embryo/section × tissue/substructure × spatial cluster, preserving raw counts and normalized values separately and treating observations as spatial spots/bins, not cells.
5. Extend the query to additional stages only after the pilot passes schema and quality checks.
6. Keep mouse lineage tracing and human spatial expression as separate evidence tables; compare only in a separately labeled orthology/anatomical hypothesis layer.

## 7. Evidence ledger
- MELA data/cell_types.csv retrieved and exact 17-ID filter completed: UPSTREAM_SOURCE_RETRIEVED / CURATED_HIERARCHY_FILTERED.
- 16/17 lineage labels are Lateral plate mesoderm; ID 88 is Paraxial mesoderm: SOURCE_FILE_OBSERVED.
- S2 marker/rationale rows: NOT_RETRIEVED.
- S3 pairwise linkage values: NOT_RETRIEVED.
- S4 clade statistics: NOT_RETRIEVED.
- S2 annotation script: SOURCE_CODE_RETRIEVED / NOT_EXECUTED.
- HESTA Gene overview: INTERFACE_CONFIRMED / NO_QUERY_RESULT.
- Human GATA6 NCBI identifiers: SOURCE_VERIFIED / HESTA_FEATURE_MAPPING_PENDING.
- HESTA H5AD payloads: NOT_RETRIEVED.
- GATA6 matrix query: NOT_EXECUTED.
- Cross-species lineage integration: HOLD.
- GitHub Heart-room additive documentation: authorized; no main-branch write.

Sources:
- MELA repository: https://github.com/jweissmanlab/MELA-2026
- MELA curated hierarchy: https://raw.githubusercontent.com/jweissmanlab/MELA-2026/v1/data/cell_types.csv
- MELA S2 annotation script: https://github.com/jweissmanlab/MELA-2026/blob/v1/annotation/5_final_claude_annotation.py
- MELA heart dynamics notebook: https://github.com/jweissmanlab/MELA-2026/blob/v1/fate/6_cell_type_dynamics.ipynb
- MELA supplementary download catalogue: https://mela.wi.mit.edu/download/
- MELA data v1: https://zenodo.org/records/19892785
- MELA data v2: https://zenodo.org/records/23088914
- MELA final code v1: https://zenodo.org/records/23111502
- HESTA help: https://db.cngb.org/hesta/help/
- HESTA Gene overview: https://db.cngb.org/hesta/gene.overview/
- HESTA GEO pilot GSM9629296: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629296
- HESTA GEO pilot GSM9629304: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629304
- HESTA GEO pilot GSM9629329: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629329
- NCBI Gene GATA6: https://www.ncbi.nlm.nih.gov/gene/2627

END RUN 007 — prior records preserved.
