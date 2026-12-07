<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.562283+07:00; TIMEZONE=Asia/Bangkok -->
# G01 sLPM Cell Atlas — FOUND / NOT FOUND Research Update
Date: 2026-12-07
Root: 1co-TGPSC-Hold
Project: NEBULA N-001
Module: G01 BIO GENOME
Node: G01_sLPM_CELL_ATLAS
Mode: RESEARCH_ONLY
Version: NO_VERSION
Policy: ADD_MORE_NEVER_ERASE

## 1. Search scope

### Internal archive search
Searched the Library for:
- G01 sLPM Cell Atlas, GATA6, PEtracer Tables S2-S4, HESTA
- splanchnic mesoderm markers and lineage evidence
- raw CSVs, linkage values, fate-restricted clades, and spatial expression matrices

FOUND:
- NEBULA_N001_PORTABLE_KNOWLEDGE_CORE (MD/TXT): project governance, evidence labels, cell/time-cell conceptual architecture.
- NUPB-001_MASTER_BOX_EXPORT_168.txt: biological knowledge concepts and governance gates.
- ARAYA cell-core Python/HTML files: conceptual/simulation cell registry and lineage ledger, not biological lineage data.
- Prior G01 research records are referenced in project context; they do not contain the original MELA CSV payloads or HESTA gene-expression matrix.

NOT FOUND IN SEARCHED LIBRARY SCOPE:
- PEtracer Table S2/S3/S4 raw CSV files.
- Cell-level sLPM PEtracer lineage tree or ancestral-linkage matrix.
- Exact S4 fate-restricted clade rows/counts for sLPM subtypes.
- HESTA h5ad/GEF matrix locally stored in the searched Library.
- Direct HESTA GATA6 gene-expression query result.

Interpretation: NOT FOUND means not returned by this Library search; it does not prove no copy exists elsewhere in the user's files or connected systems.

## 2. External sources and what is available

### MELA / PEtracer
Official download page:
https://mela.wi.mit.edu/download/
MELA code:
https://github.com/jweissmanlab/MELA-2026
Paper:
Colgan et al., Cell 189(22), 7154-7176.e20 (2026).
DOI: 10.1016/j.cell.2026.09.050
Raw-data GEO accession: GSE342607
Processed TreeData and derived tables: Zenodo 10.5281/zenodo.19892784

The official download page lists:
- Table S2: cell subtypes with markers and rationale (CSV, 224 KB)
- Table S3: E9.5 pairwise linkage values with annotation (CSV, 476 KB)
- Table S4: E9.5 fate-restricted clade statistics (CSV, 15 KB)
- Table S5: 70 gene-program annotations (CSV, 51 KB)
It also lists combined cell metadata, lineage characters, spatial scores, UMAP and scVI tables, plus per-embryo H5TD lineage/expression data.

Direct supplementary CSV URLs:
- https://mela.wi.mit.edu/downloads/Table_S2_cell_subtypes.csv
- https://mela.wi.mit.edu/downloads/Table_S3_e9.5_linkage.csv
- https://mela.wi.mit.edu/downloads/Table_S4_e9.5_fate_restricted_clades.csv

Retrieval result in this session:
- Download links are confirmed on the official page.
- Direct CSV retrieval was attempted but the file payload could not be fetched/read in this session.
- Therefore exact marker rows, linkage scores, p-values, confidence/variance fields, clade counts, sizes and timing remain DATA_PENDING / RAW_CSV_PENDING.
- Do not reconstruct numeric values from figure colors or subtype order.

MELA repository describes PEtracer as heritable lineage recording in chimeric mouse embryos; 16 embryos were sampled from E7.5-E10.0, with >1.7 million cells and lineage trees for >1.4 million donor cells. This is mouse experimental lineage evidence, not human embryo lineage tracing.

### HESTA / human spatial atlas
GEO series:
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326
Example sample CS12-13:
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629301
Example sample CS14-15:
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629316
Example sample CS17:
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629326
HESTA portal:
https://db.cngb.org/hesta/

GEO records list processed HESTA.h5ad (raw and normalized counts), GEF (raw counts), and TIFF histology for these samples. Raw sequencing reads are not supplied on these records.
- FOUND: processed spatial data files are publicly listed, including developmental stages CS12-13, CS14-15 and CS17.
- NOT YET QUERIED: GATA6 expression in HESTA h5ad/GEF; no gene-level count, normalized value, spatial coordinate or region enrichment is reported here.
- NOT FOUND LOCALLY: no HESTA expression matrix in the searched Library scope.

Human spatial expression does not establish heritable lineage. Cross-species mapping to mouse PEtracer remains CROSS_SPECIES_HYPOTHESIS and must preserve species, stage, anatomical compartment and orthology.

## 3. GATA6 evidence register

GATA6 is a developmental transcription factor and context-dependent regulator, not a unique sLPM marker and not a lineage tracer.

FOUND:
- Bisson et al., eLife 2025, DOI 10.7554/eLife.100797:
  human embryonic stem-cell cardiac-directed differentiation; GATA6 loss affects mesendoderm/lateral mesoderm patterning and precardiac progenitor specification; WNT/BMP programs are implicated.
  https://elifesciences.org/articles/100797
- Mouse embryonic Gata6 expression reported in precardiac mesoderm, heart tube and primitive gut; expression spans multiple developmental contexts.
  Morrisey et al. 1996, DOI 10.1006/dbio.1996.0165, PMID 8660897:
  https://pubmed.ncbi.nlm.nih.gov/8660897/
- Developing lung literature distinguishes pulmonary epithelium/endoderm from mesenchyme; do not collapse these compartments into a single sLPM label.
  PMID 11171334:
  https://pubmed.ncbi.nlm.nih.gov/11171334/

NOT ESTABLISHED:
- GATA6 as an exclusive marker for splanchnic LPM.
- Direct GATA6 expression levels in HESTA samples in this session.
- GATA6-specific PEtracer ancestral-linkage scores or fate-restricted clade statistics.
- Direct human embryo heritable lineage evidence from HESTA spatial overlap.

## 4. sLPM crosswalk status

Keep existing MELA hierarchy labels and conflicts unchanged:
- 80a Splanchnic mesoderm
- 80b Cardiopulmonary
- 80c Gastric
- 80d Intestinal
- 80e Septum transversum
- 79 Mesothelium
- 72 Epicardium; 73-75 cardiac fields
- 88 Pharyngeal mesoderm: preserve annotation conflict (splanchnic cluster, paraxial lineage); do not silently relabel.

GATA6 assignment for these branches remains candidate/regulatory-context only until subtype-by-stage expression is directly read from MELA and HESTA data.

## 5. Status matrix

| Item | Status | Notes |
|---|---|---|
| Internal conceptual cell architecture | FOUND | ARAYA simulation/design artifacts only |
| Internal PEtracer raw S2-S4 | NOT FOUND | In searched Library scope |
| Official MELA S2-S4 download listing | FOUND | Official page confirms files and sizes |
| S2 marker rows | DATA_PENDING | CSV fetch failed in this session |
| S3 numeric linkage rows | DATA_PENDING | CSV fetch failed in this session |
| S4 clade statistics | DATA_PENDING | CSV fetch failed in this session |
| MELA raw/processed data availability | FOUND | GEO GSE342607 / Zenodo archive |
| HESTA processed spatial files | FOUND | GEO GSE326326 records |
| HESTA GATA6 expression query | NOT QUERIED | No expression values reported |
| Local HESTA matrix | NOT FOUND | In searched Library scope |
| GATA6 as unique sLPM marker | NOT ESTABLISHED | Multi-context regulator |
| Human lineage inference from HESTA | NOT ESTABLISHED | Spatial atlas is not lineage tracing |

## 6. Next reproducible steps
1. Retrieve official MELA Table S2-S4 CSV payloads and preserve original bytes, source URLs, retrieval date and checksums only after actual computation.
2. Filter S2-S4 by the preserved subtype IDs (including 72, 73b, 73c, 74, 75a-f, 79, 80a-e, 88) without assuming all appear in every table.
3. Download a manageable HESTA h5ad sample and query gene symbol GATA6 with explicit assay/layer, stage, anatomical annotations, coordinate system and QC.
4. Report detected/non-detected separately; zero counts, missing feature, filtered-out feature and unavailable matrix are different states.
5. Keep mouse lineage and human spatial evidence separate; crosswalk only as a labeled hypothesis.

## 7. Governance
- USER_PROVIDED != VERIFIED
- UNKNOWN_SOURCE = HOLD
- VERIFY_BEFORE_INTEGRATION
- ADD_MORE_NEVER_ERASE
- SIMULATION != REAL_OPERATION
- No fabricated expression values, marker rows, linkage scores, clade counts, checksums, or execution claims.
- This update documents research status only; no biological experiment or HESTA matrix analysis was run.

