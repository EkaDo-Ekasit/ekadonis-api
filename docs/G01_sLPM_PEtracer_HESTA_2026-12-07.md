<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.562632+07:00; TIMEZONE=Asia/Bangkok -->
# G01 sLPM Atlas — PEtracer + HESTA/GEO Evidence Addendum
DATE=2026-12-07
ROOT=1co-TGPSC-Hold
PROJECT=NEBULA N-001
MODULE=G01 BIO GENOME
NODE=G01_sLPM_CELL_ATLAS
MODE=RESEARCH_ONLY
VERSION=NO_VERSION
POLICY=ADD_MORE_NEVER_ERASE

## 1. Evidence scope and status
- SOURCE_VERIFIED: Colgan et al., Cell 2026, DOI 10.1016/j.cell.2026.09.050.
- SOURCE_VERIFIED: MELA public code/data pages and data/cell_types.csv.
- SOURCE_VERIFIED: HESTA, GEO GSE326326, GSA-Human HRA017263.
- SOURCE_VERIFIED: cardiopulmonary progenitor lineage study, PMID 40178979 / PMC12103214.
- NOT_EXTRACTED_YET: raw contents of MELA Table S2 CSV and Table S3 CSV; official download links identified, but direct file retrieval did not complete in this pass.
- NOT_EXTRACTED_YET: cell-level HESTA h5ad/GEF matrices; large files are available but were not downloaded or reanalysed here.
- NO_NEW_EXPERIMENT: no biological experiment or new computational reanalysis was performed.

## 2. PEtracer / MELA — core design and stage window
PEtracer is a prime-editing-based heritable lineage recorder installed in engineered mouse embryonic stem cells. It writes lineage marks over cell divisions; scRNA-seq reads cell state and lineage marks. The final Cell paper reports:
- 16 mouse embryos; collection every half day from E7.5 through E10.0.
- 1,792,520 high-quality cells; reconstructed lineage trees for 1,447,839 donor cells.
- 99 transcriptionally distinct cell types and 142 subtypes.
- Approximately 94% lineage-mark detection, 98% unique edit profiles, and approximately 75% of branches marked by at least one edit.
- Cardiac subtype analysis explicitly spans E8.0-E10.0.
The measured developmental window is mouse embryogenesis; do not convert E-stages directly into human Carnegie stages.

Primary paper:
https://pmc.ncbi.nlm.nih.gov/articles/PMC13722109/
DOI: https://doi.org/10.1016/j.cell.2026.09.050

## 3. sLPM-relevant cell subtype names from official MELA cell_types.csv
The public MELA repository's data/cell_types.csv provides subtype, broader cell_type, cluster, lineage and germ_layer labels. Relevant rows:

### Splanchnic mesoderm / lateral plate lineage
- Splanchnic mesoderm
- Splanchnic mesoderm (cardiopulmonary)
- Splanchnic mesoderm (gastric)
- Splanchnic mesoderm (intestinal)
- Splanchnic mesoderm (septum transversum)
All five are labelled lineage=Lateral plate mesoderm, germ_layer=Mesoderm, cluster=Splanchnic mesoderm.

### Cardiac and adjacent splanchnic-associated labels
- Epicardium — lineage=Lateral plate mesoderm
- First heart field — lineage=Lateral plate mesoderm
- Left ventricle — subtype under First heart field
- Atrioventricular canal — subtype under First heart field
- Second heart field (anterior) — lineage=Lateral plate mesoderm
- Outflow tract — subtype under Second heart field
- Right ventricle — subtype under Second heart field
- Second heart field (posterior) — lineage=Lateral plate mesoderm
- Atria — subtype under Second heart field
- Inflow tract — subtype under Second heart field
- Juxtacardiac field — lineage=Lateral plate mesoderm
- Mesothelium — lineage=Lateral plate mesoderm
- Endocardial cell — lineage=Lateral plate mesoderm (separately classified in Blood and endothelial cluster)

### LPM but not splanchnic branch in MELA hierarchy
- Somatic mesoderm; anterior, posterior and tailbud subtypes
- Forelimb field
- Hindlimb field
These are lateral-plate-associated but should not be merged into the splanchnic branch.

### Important annotation caveat
The MELA cell_types.csv hierarchy is a cell annotation register, not by itself proof of direct ancestry. Direct ancestry must be read from PEtracer lineage marks / reconstructed trees and linkage analyses. The file also places Pharyngeal mesoderm in the Splanchnic mesoderm cluster while assigning lineage=Paraxial mesoderm; preserve both fields and do not silently relabel it as sLPM.

Official annotation file:
https://github.com/jweissmanlab/MELA-2026/blob/main/data/cell_types.csv

## 4. PEtracer supplementary tables and lineage linkage
The MELA download portal exposes:
- Table S2 — Cell subtypes with markers and rationale (CSV, 224 KB).
- Table S3 — E9.5 pairwise linkage values with annotation (CSV, 476 KB).
- Table S4 — E9.5 fate-restricted clade statistics (CSV, 15 KB).
- Table S5 — 70 gene-program annotations (CSV, 51 KB).
Official download portal: https://mela.wi.mit.edu/download/

Interpretation:
- Table S2 is the source of truth for MELA subtype marker genes and annotation rationale. Exact rows for the sLPM labels above still need a successful CSV extraction.
- Table S3 reports E9.5 mean pairwise ancestral linkage across abundant cell types; supplementary figures S5/S6 show subtype-level linkage heatmaps for developmental domains, including splanchnic mesoderm.
- Ancestral linkage is a normalized shared-ancestry metric derived from reconstructed trees, not a direct claim that one labelled mature subtype differentiates directly into another.
- MELA cell type page and explorer permit subtype marker, UMAP, stage, clade-statistic and linkage inspection:
  https://mela.wi.mit.edu/celltypes/
  https://mela.wi.mit.edu/explore/
  https://mela.explorer.wi.mit.edu/

## 5. Independent marker evidence — cardiopulmonary progenitor lineage study
A separate mouse study, PMID 40178979 / PMC12103214, combines Wnt2-CreERT2 lineage tracing with single-cell profiling and reports marker panels for CPP-derived populations. These markers are independent corroboration, NOT the extracted PEtracer Table S2 values:

- Wnt2+ cardiopulmonary progenitors (CPP): Osr1, Foxf1, Adgrb3, Csmd1.
- Early lung / Wnt2+ mesoderm: Lix1, Alx3, Gsc, Ebf3.
- Epicardium / mesothelium: Krt7, Prkcb, Dcn, Upk3b, Upk1b.
- Early endothelium: Cdh5, Plvap, Gimap6, Kdr, Calcrl.
- Atrial cardiomyocytes: Myl1, Nppa, Mybphl, Tnni2.
- Ventricular cardiomyocytes: Myh7, Pln, Irx4, Hspb7.
- SA/SV/PV cardiomyocytes: Myom1, Myocd, Ldb3, Fbxo32, Ryr3.
- CPP-associated transcription factors reported at E10.5: Osr1, Foxf1, Gata5, Tshz1.
- Branch-associated markers in the same study include Tnnt2/Nkx2-5 (cardiomyocyte branch), Mecom/Cdh5 (mesoderm/endothelial branch), and Wt1 (mesothelium/epicardium branch).

Source:
https://pmc.ncbi.nlm.nih.gov/articles/PMC12103214/
https://pubmed.ncbi.nlm.nih.gov/40178979/

## 6. HESTA / human embryo spatial atlas
HESTA = Human Early Embryogenesis Spatiotemporal Transcriptomic Atlas.
- Human embryos: 13 embryos, Carnegie stages CS12-CS23, 77 sagittal sections.
- Technology: Stereo-seq spatial transcriptomics integrated with snRNA-seq.
- Scope: 50 organs and 198 substructures.
- GEO: GSE326326; raw sequencing data are noted as unavailable in GEO due to privacy concerns, while processed spatial outputs are listed.
- GSA-Human: HRA017263, open access; metadata workbook and dataset download portal.
- Per-section files include HESTA.h5ad (raw and normalized counts), GEF (raw counts) and TIFF H&E images.
- HESTA download portal also lists integrated 3D CS12-13 data and bin50 substructure objects. Tissue labels include Mesenchyme, Heart, Pharyngeal, Primitive Gut, Lung Primordium, Septum Transversum, Blood Vessel, Gut, Liver and others, depending on stage/sample.

Sources:
https://db.cngb.org/hesta/
https://db.cngb.org/hesta/download/
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326
https://ngdc.cncb.ac.cn/gsa-human/browse/HRA017263

### HESTA limitation
HESTA provides human spatial gene-expression context and stage-specific anatomy, not PEtracer-style heritable lineage trees. A HESTA spatial label such as Mesenchyme, Heart, Gut or Septum Transversum is not by itself proof of sLPM ancestry.

## 7. Integrated G01 extraction matrix
Required fields per subtype:
SPECIES | STAGE | CELL_SUBTYPE | CELL_TYPE | CLUSTER | LINEAGE_LABEL | MARKERS_GLOBAL | MARKERS_LOCAL | LINEAGE_LINKAGE | SPATIAL_DOMAIN | SOURCE | EVIDENCE_LEVEL

Populate as follows:
- PEtracer: subtype labels from cell_types.csv; markers from Table S2; ancestry from H5TD lineage trees / Table S3 / subtype heatmaps; stage from per-cell metadata and UMAP.
- HESTA: human stage and spatial domain from HESTA metadata/annotations; gene expression from h5ad/GEF; no direct lineage linkage field.
- Cross-species comparison: align only after species and stage metadata are retained; never equate mouse E-stage with human Carnegie stage without a documented staging conversion.

## 8. G01 evidence rules and open work
- LINEAGE_TRACING != TRANSCRIPTOMIC_SIMILARITY.
- PEtracer mouse lineage evidence != direct human lineage evidence.
- HESTA spatial association != ancestry.
- PSEUDOTIME != REAL_TIME.
- Spatial spots / bins may contain multiple cells; do not automatically label them single-cell.
- Marker genes are context- and stage-dependent; use global and local marker sets, not one marker alone.
- AI-generated annotation rationale in Table S2 is an aid; the paper describes integrated human curation, reference transfer and automated annotation, not AI-only final labels.
- Keep raw data, processed data, derived tables and interpretations as separate provenance layers.

NEXT EXTRACTION:
1. Download and parse MELA Table_S2_cell_subtypes.csv.
2. Filter sLPM-related rows; extract exact global/local markers, description and rationale.
3. Download Table_S3_e9.5_linkage.csv and retain only sLPM-relevant row/column pairs with values and annotations.
4. Extract Table S4 subtype/clade statistics and stage distributions.
5. Query HESTA CS12-13, CS14-15, CS17, CS18-CS23 metadata and expression objects for mesenchyme, heart, pharyngeal, primitive gut, lung primordium and septum transversum regions.
6. Produce a cross-species evidence matrix with explicit UNKNOWN cells where lineage is not measured.

STATUS:
MELA_SUBTYPE_NAMES=EXTRACTED_FROM_OFFICIAL_CELL_TYPES_CSV
MELA_TABLE_S2_MARKERS=SOURCE_LOCATED_EXTRACTION_PENDING
MELA_TABLE_S3_LINKAGE=SOURCE_LOCATED_EXTRACTION_PENDING
HESTA_GEO_METADATA=SOURCE_VERIFIED
HESTA_EXPRESSION_REANALYSIS=NOT_PERFORMED
BIOLOGICAL_EXPERIMENT=NOT_PERFORMED
GITHUB_WRITE=COMMITTED_AND_READBACK_VERIFIED
