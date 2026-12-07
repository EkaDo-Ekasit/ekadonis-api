<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.576929+07:00; TIMEZONE=Asia/Bangkok -->
# G01 — MELA S3/S4 retrieval and HESTA GATA6 pilot design / RUN 009

Date: 2026-12-07
Root: 1co-TGPSC-Hold
Project: NEBULA N-001
Room: echo/heart/
Mode: RESEARCH_DOCUMENTATION_ONLY
Version: NO_VERSION
Policy: ADD_MORE_NEVER_ERASE
Branch: n001-bridge-live

## 1. Governance and scope
Continues RUN 008 under the Heart-room authority. Current branch head was rechecked before this run: 3a0768adc17c719a56486bc4aa21d2e0a3ecb5af. This run adds public-source metadata, code-derived schema expectations and access findings only. No main-branch write, no deployment, no device action, no private data and no biological payload upload.

Browser tab control was unavailable because the connected-browser origin context was not present. Public web pages and GitHub source files were still inspected through available search and GitHub actions.

## 2. MELA S3 — official source confirmed, payload not retrieved
MELA's official download catalogue lists:
- Table S3: E9.5 pairwise linkage values with annotation, 476 KB.
- Download path: https://mela.wi.mit.edu/downloads/Table_S3_e9.5_linkage.csv

The MELA v1 source code was inspected:
- fate/3_annotate_linkage.py
- fate/ancestral_linkage.py

The annotation code expects the following linkage fields in each annotated pair:
- source
- target
- norm_value
- z_score
- p_value
- source_n
- target_n
- proposed_explanation
- novelty

This is a CODE_DERIVED_EXPECTED_SCHEMA, not a schema read from the missing S3 CSV itself. The linkage compute script uses permutation testing (100 permutations), two-sided alternative, non_target permutation mode and writes per-embryo/grouped linkage CSVs. The annotation script uses source/target names and normalized linkage, z-score, p-value and sample sizes to prepare explanations.

The official CSV URL was attempted through the available network route, but the download host did not resolve in the execution environment. No bytes, headers, row count, checksum or actual S3 values were obtained.

Status:
- Official S3 catalogue entry: SOURCE_CONFIRMED.
- Expected annotation fields: CODE_DERIVED.
- Official S3 payload: NOT_RETRIEVED.
- Exact S3 schema/value audit: PENDING.

## 3. MELA S4 — official source confirmed, analysis recipe inspected, payload not retrieved
MELA's official download catalogue lists:
- Table S4: E9.5 fate-restricted clade statistics, 15 KB.
- Download path: https://mela.wi.mit.edu/downloads/Table_S4_e9.5_fate_restricted_clades.csv

The MELA v1 notebook fate/6_cell_type_dynamics.ipynb was retrieved and inspected. It has no saved output tables in the inspected source; relevant code cells have empty outputs and null execution counts in the source snapshot. It describes the computation:
- Identify fate-restricted progenitors from lineage trees using cell_type_counts or cell_subtype_counts.
- Keep progenitors with total_descendants > 1 and stage == E9.5.
- Group by embryo, stage, fate and lineage.
- Calculate mean_time, mean_size (mean fate_descendants), and n_progenitors (unique node count).
- Save e95_cell_type_progenitor_stats.csv and e95_cell_subtype_progenitor_stats.csv, alongside progenitor and descendant assignment tables.
- A separate commitment analysis uses threshold=0.9 and half-stage bins from 0 to 10, with outputs for lineage and type fate restriction.

These are NOTEBOOK_DERIVED_ANALYSIS_DEFINITIONS, not observed S4 table columns or values. The notebook was not executed and no TreeData files were loaded. Do not treat the generated stats CSV names as a confirmed byte-identical copy of the official S4 file.

The official S4 CSV URL was attempted through the available network route, but the download host did not resolve. No bytes, headers, row count, checksum or actual S4 values were obtained.

Status:
- Official S4 catalogue entry: SOURCE_CONFIRMED.
- Clade-statistics recipe: SOURCE_CODE_INSPECTED.
- Notebook outputs in inspected source: EMPTY / NOT EXECUTED.
- Official S4 payload: NOT_RETRIEVED.
- Exact S4 schema/value audit: PENDING.

## 4. HESTA pilot — improved sex-matched primary heart cohort
The GEO series is GSE326326, Homo sapiens, 77 spatial sections from 13 embryos at CS12–CS23. GEO states HESTA.h5ad supplementary files contain raw and normalized counts, GEF contains raw counts, and raw sequencing reads are not supplied in this GEO record due to patient privacy concerns.

To reduce sex as a confound in the primary cross-stage HEART comparison, use a male-only pilot cohort:
1. CS12–13: GSM9629291, CS12-13_E1S2, male, H5AD 199.0 MB. GEO sample page confirms Heart tissue in the HESTA portal listing; the GEO sample page confirms H5AD includes raw and normalized counts.
2. CS14–15: GSM9629316, CS14-15_E3S1, male, H5AD 785.3 MB. HESTA download catalogue lists Heart and Lung Primordium for this section.
3. CS17: GSM9629329, CS17_E1S9, male, H5AD 1.7 GB. HESTA download catalogue lists Heart and Lung Primordium for this section.

This is a stage-spanning, sex-matched sample set, not a longitudinal series and not biological replicate matching: embryo and section differ across stages. Preserve embryo/section as separate grouping variables and avoid interpreting stage effects as pure developmental effects.

### Secondary lung-context sample
CS12–13 GSM9629296 / CS12-13_E2S3 is female, 706.2 MB and contains both Heart and Lung Primordium in the HESTA download catalogue. Retain it as a secondary tissue-context sample, not as part of the male-only primary comparison. If used for cross-stage lung analysis, explicitly flag the sex imbalance because CS14–15 E3S1 and CS17 E1S9 are male.

### Smaller pre-aggregated candidates
The HESTA download catalogue also lists bin50.substructure.h5ad candidates:
- CS12-13_E1S2.bin50.substructure.h5ad
- CS14-15_E3S1.bin50.substructure.h5ad
- CS17_E1S9.bin50.substructure.h5ad
- CS12-13_E2S3.bin50.substructure.h5ad

These may be more manageable for spatial bin/substructure inspection, but file sizes, exact matrix layers and feature identifiers were not exposed in the retrieved listing. Do not assume these files contain raw gene counts or are equivalent to the full sample H5AD until their .obs, .var, .layers and X semantics are inspected.

## 5. HESTA GATA6 query — portal capability confirmed, values not queried
The HESTA help page describes:
- Gene Overview: search a gene and view spatial maps across dataset sections.
- Organ Atlas / Organs-Gene: spatial gene expression matrices with m bin50 regions × n genes.
- Users can select organs and genes and compare stages.

The Gene Overview page exposes a species selector, a gene selector/filter and Search button. The static page extraction shows a default gene record, not a GATA6 result. No live GATA6 search was submitted and no expression values were extracted.

Query contract once a file or portal export is accessible:
1. Inspect H5AD .obs, .var, .layers, .raw and spatial coordinate fields.
2. Resolve the exact feature row for human GATA6 per file; NCBI Ensembl ENSG00000141448 is only a candidate and must be matched against the actual HESTA feature identifiers.
3. Confirm the raw-count and normalized-expression storage semantics; do not assume X or a layer name.
4. Group Heart bins/spots by Carnegie stage × embryo × section × tissue/substructure × spatial cluster where available.
5. Report total bins/spots, detected bins/spots (>0), detection fraction, raw count summaries and normalized-expression summaries separately, with coordinate summaries.
6. If using Lung Primordium or other context tissues, report separately from Heart.
7. Treat spatial bins/spots as bins/spots, not single cells. Spatial co-location is not lineage tracing.

Current status:
- Primary male Heart pilot sample metadata: SOURCE_VERIFIED.
- Secondary CS12–13 female Heart/Lung sample metadata: SOURCE_VERIFIED.
- HESTA bin50 substructure file candidates: CATALOG_LISTED / FILE SIZE AND LAYERS UNKNOWN.
- GATA6 in HESTA .var: NOT_VERIFIED.
- H5AD payloads: NOT_RETRIEVED.
- Human GATA6 expression values: NOT_QUERIED.
- MELA mouse lineage × HESTA human spatial expression: HOLD.

## 6. Retrieval/access outcomes
- MELA S3/S4 website catalogue is searchable and confirms file names/descriptions/sizes.
- Direct download host could not resolve from this execution environment.
- GEO sample metadata pages are accessible, but H5AD download endpoints returned inaccessible URLs through the current web retrieval route.
- HESTA download listing is indexed and provides sample/substructure catalogues, but the extracted download page does not expose downloadable file payload URLs or file sizes for the bin50 substructure candidates.
- Connected-browser interaction is unavailable without the originating browser context.
- No raw CSV or H5AD was written into GitHub or the user's Library.

## 7. Next execution gates
1. Obtain S3 and S4 original CSV bytes (direct MELA download or user-provided files); record checksum, headers, rows and exact values.
2. Obtain male CS12–13 E1S2 H5AD or corresponding bin50 substructure file first. Inspect H5AD structure before expression extraction.
3. Obtain male CS14–15 E3S1 and CS17 E1S9 after the first file passes schema checks.
4. Query GATA6 using verified feature mapping and confirmed matrix semantics.
5. Use CS12–13 E2S3 as an explicitly sex-unbalanced secondary Heart/Lung context only.
6. Keep mouse lineage evidence and human spatial expression separate.

## 8. Evidence ledger
- S3 catalogue: SOURCE_CONFIRMED / 476 KB; raw payload NOT_RETRIEVED.
- S3 expected fields: CODE_DERIVED, not file-verified.
- S4 catalogue: SOURCE_CONFIRMED / 15 KB; raw payload NOT_RETRIEVED.
- S4 calculation recipe: NOTEBOOK_INSPECTED / NOT_EXECUTED.
- HESTA primary male pilot: GSM9629291, GSM9629316, GSM9629329 metadata verified.
- HESTA secondary CS12–13 Heart/Lung context: GSM9629296 metadata verified, female.
- HESTA bin50 substructure candidates: CATALOG_LISTED; size/layers unknown.
- HESTA GATA6 expression: NOT_QUERIED.
- Mouse-human lineage merge: HOLD.
- GitHub write scope: n001-bridge-live only.

Sources:
- MELA download catalogue: https://mela.wi.mit.edu/download/
- MELA S3 direct URL: https://mela.wi.mit.edu/downloads/Table_S3_e9.5_linkage.csv
- MELA S4 direct URL: https://mela.wi.mit.edu/downloads/Table_S4_e9.5_fate_restricted_clades.csv
- MELA linkage annotation code: https://github.com/jweissmanlab/MELA-2026/blob/v1/fate/3_annotate_linkage.py
- MELA linkage computation code: https://github.com/jweissmanlab/MELA-2026/blob/v1/fate/ancestral_linkage.py
- MELA cell type dynamics notebook: https://github.com/jweissmanlab/MELA-2026/blob/v1/fate/6_cell_type_dynamics.ipynb
- HESTA GEO series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326
- CS12–13 male GSM9629291: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629291
- CS14–15 male GSM9629316: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629316
- CS17 male GSM9629329: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629329
- CS12–13 female secondary GSM9629296: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629296
- HESTA help: https://db.cngb.org/hesta/help/
- HESTA download catalogue: https://db.cngb.org/hesta/download/
- HESTA Gene Overview: https://db.cngb.org/hesta/gene.overview/

END RUN 009 — previous records preserved.
