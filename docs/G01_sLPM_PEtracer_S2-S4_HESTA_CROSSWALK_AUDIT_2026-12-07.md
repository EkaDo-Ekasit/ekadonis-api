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
