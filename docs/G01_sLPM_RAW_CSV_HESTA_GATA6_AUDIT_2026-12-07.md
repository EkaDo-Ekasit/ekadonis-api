<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.563512+07:00; TIMEZONE=Asia/Bangkok -->
# G01 sLPM — Raw PEtracer S2–S4 and HESTA GATA6 audit

Date: 2026-12-07
Project: NEBULA N-001
Branch: n001-bridge-live
Version: NO_VERSION
Status: PARTIAL_SOURCE_AUDIT / RAW_TABLES_NOT_YET_READ

## Scope requested

Build an evidence-linked crosswalk for subtype IDs:
72, 73b, 73c, 74, 75a, 75b, 75c, 75d, 75e, 75f, 79, 80a, 80b, 80c, 80d, 80e, 88.

Target fields:
Subtype × Marker × Ancestral linkage × Fate-restricted clade × Spatial expression.

## Organism firewall

- PEtracer / MELA lineage tables: mouse embryogenesis (Mus musculus), including E9.5 linkage and fate-restricted-clade analyses.
- HESTA spatial transcriptomics: human embryogenesis (Homo sapiens), Carnegie stages CS12–CS23.
- These are separate evidence layers. No direct lineage equivalence is implied.
- Any cross-species comparison must be labeled CROSS_SPECIES_HYPOTHESIS.
- Human spatial GATA6 expression cannot establish mouse ancestry or fate restriction.

## External source inventory

### MELA / PEtracer
Official MELA download page:
https://mela.wi.mit.edu/download/

Official code and analysis workflow:
https://github.com/jweissmanlab/MELA-2026

MELA download page lists:
- Table S2: Cell subtypes with markers and rationale (CSV, 224 KB)
- Table S3: E9.5 pairwise linkage values with annotation (CSV, 476 KB)
- Table S4: E9.5 fate-restricted clade statistics (CSV, 15 KB)

The project README documents the analysis provenance:
- Table S2 derives from final subtype annotation / marker refinement.
- Table S3 derives from ancestral-linkage calculations and annotation.
- Table S4 derives from cell-type/subtype fate-restricted clade analysis.

A Zenodo MELA dataset record is indexed at:
https://zenodo.org/records/19892785
The record describes the MELA mouse lineage resource. Do not assume this record's H5TD files are the three supplementary CSVs without matching file metadata.

### HESTA / human spatial transcriptomics
HESTA portal:
https://db.cngb.org/hesta/

HESTA download page:
https://db.cngb.org/hesta/download/

GEO series:
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326

GEO series accession GSE326326 describes processed Stereo-seq spatial transcriptomics across 77 sagittal sections from 13 human embryos, CS12–CS23, with 50 organs and 198 substructures. HESTA's download catalogue includes stage/tissue-resolved H5AD and GEF files; examples include:
- CS12–13 sections, including heart, primitive gut, pharyngeal, mesenchyme and other annotated tissues.
- CS14–15 sections, including heart, gut, lung primordium, septum transversum and other annotated tissues.
- CS17 sections, including heart, gut, lung, mesenchyme and other annotated tissues.
- Later stages through CS23.

GEO sample records identify HESTA.h5ad as raw and normalized spatial counts, GEF as raw counts, and TIFF as H&E images. GEO notes raw sequencing data are not provided for privacy reasons; this does not mean processed spatial matrices are unavailable.

## Retrieval and analysis status — this session

### Internal Library search
Searched the user's Library for:
- Original PEtracer Table S2/S3/S4 CSV files.
- HESTA H5AD/GEF matrices and GATA6 spatial expression.
- Prior G01 sLPM crosswalk and research records.

Relevant project notes and architecture files were found. No original S2/S3/S4 CSV bytes and no HESTA expression matrix were returned in the searched Library scope.

Status: NOT_FOUND_IN_SEARCHED_LIBRARY_SCOPE (not proof that no copy exists elsewhere).

### External raw-file retrieval
The official MELA page confirms the three supplementary CSVs and their stated sizes. However, this session could not retrieve or parse the CSV payloads from the official download endpoints. Therefore:
- S2 exact marker rows for the requested IDs: RAW_CSV_PENDING.
- S3 exact pairwise linkage values, direction/significance and annotations: RAW_CSV_PENDING.
- S4 exact fate-restricted-clade counts, sizes and restriction timing: RAW_CSV_PENDING.

Do not populate these fields from heatmap order, screenshots, secondary summaries or inferred labels.

### HESTA GATA6
The HESTA catalogue confirms that stage- and tissue-specific processed matrices are available, but this session did not retrieve the H5AD/GEF payloads or execute a GATA6 query. Therefore:
- GATA6 expression by CS stage and tissue: NOT_YET_QUERIED.
- Expression values, detection fractions, spatial coordinates and regional localization: UNKNOWN_PENDING_MATRIX_QUERY.

Do not claim that GATA6 was detected in any HESTA tissue from catalogue metadata alone.

## Subtype filter register

Requested IDs (15):
72, 73b, 73c, 74, 75a, 75b, 75c, 75d, 75e, 75f, 79, 80a, 80b, 80c, 80d, 80e, 88.

Note: this enumerated set contains 17 IDs, not 15. Preserve all 17 exactly as requested.

Previously indexed MELA subtype names in project notes are provisional until checked against raw S2:
- 72 Epicardium
- 73 First heart field; 73b LV; 73c AV canal
- 74 Juxtacardiac field
- 75 Second heart field; 75a anterior; 75b OFT; 75c RV; 75d posterior; 75e atria; 75f inflow tract
- 79 Mesothelium
- 80a Splanchnic mesoderm; 80b Cardiopulmonary; 80c Gastric; 80d Intestinal; 80e Septum transversum
- 88 Pharyngeal mesoderm

These names are carried forward as prior project notes, not re-certified by direct S2 parsing in this audit. Preserve the known annotation/lineage conflict for subtype 88 rather than relabeling it.

## Crosswalk schema (do not fill unsupported values)

| organism | subtype_id | subtype_label | marker_gene | marker_evidence | linkage_target | linkage_value | linkage_significance | clade_count | clade_size | restriction_timing | HESTA_stage | HESTA_tissue | GATA6_raw_count | GATA6_normalized | detection_fraction | spatial_region | source_file | evidence_status |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

Use separate organism-specific source tables. Join only through an explicitly declared cross-species comparison key; never join mouse lineage values to human expression values as if they came from the same cells.

## Interpretation rules

1. Marker annotation is not lineage tracing.
2. Ancestral linkage is a population-level lineage-tree statistic, not proof that a marker causes fate.
3. Fate-restricted clades are lineage-tree summaries, not the same as spatial expression domains.
4. HESTA spatial expression is human spatial transcriptomics, not mouse PEtracer lineage evidence.
5. GATA6 is a context-dependent developmental regulator, not a unique sLPM marker.
6. Preserve missing values as NA / NOT_QUERIED; never convert them to zero.
7. Keep raw counts, normalized values, detection fraction, tissue annotation and developmental stage as distinct fields.
8. Report exact dataset version, file name, checksum and query code only after obtaining the actual bytes.

## Next executable steps

1. Obtain the original S2, S3 and S4 CSV bytes from the official MELA download endpoint or a user-supplied copy.
2. Record file size and compute SHA-256 from the exact downloaded bytes.
3. Read CSV headers and row counts; validate ID fields and inspect duplicate/missing subtype IDs.
4. Filter all 17 requested IDs and preserve the unfiltered originals.
5. Inspect HESTA download catalogue for appropriate CS12–13, CS14–15, CS17 and later tissue matrices.
6. Obtain the processed H5AD/GEF files and query GATA6 by stage, section, tissue/substructure, preserving raw and normalized measurements.
7. Generate the organism-separated crosswalk and a distinct cross-species hypothesis layer.
8. Append results to this record; do not overwrite earlier source records.

## Current status

S2=CATALOG_CONFIRMED / RAW_CSV_PENDING
S3=CATALOG_CONFIRMED / RAW_CSV_PENDING
S4=CATALOG_CONFIRMED / RAW_CSV_PENDING
HESTA=PROCESSED_MATRIX_CATALOG_CONFIRMED
GATA6=NOT_YET_QUERIED
MOUSE_HUMAN_MERGE=PROHIBITED_WITHOUT_EXPLICIT_CROSS_SPECIES_LAYER
INTEGRATION=HOLD_UNTIL_RAW_DATA_RETRIEVED


## Addendum — HESTA portal capabilities and GATA6 identity check

Additional external source checks:
- HESTA help documentation describes Spatial Explorer, organ/substructure clustering, an Organ Atlas, single-cell views, cross-dataset gene search, and downloads. These are portal capabilities, not a completed query result for GATA6.
- NCBI Gene identifies human GATA6 as Gene ID 2627 (HGNC:4174; Ensembl ENSG00000141448), a protein-coding transcription factor involved in differentiation and organogenesis. NCBI's broad tissue summary is not HESTA embryo-stage spatial evidence.
- No HESTA-specific GATA6 row, spatial count, normalized value, detection fraction, substructure enrichment or spatial coordinate was returned by the web search in this session.

Sources:
- HESTA help: https://db.cngb.org/hesta/help/
- NCBI Gene GATA6: https://www.ncbi.nlm.nih.gov/gene/2627
- HESTA dataset / download catalogue: https://db.cngb.org/hesta/download/
- GEO GSE326326: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326

Interpretation:
GATA6 is a valid human gene target to query in HESTA, but no expression result is asserted here. NCBI's tissue expression summary must not be substituted for stage-resolved HESTA spatial measurements.
