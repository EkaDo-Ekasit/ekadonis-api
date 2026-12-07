<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.562459+07:00; TIMEZONE=Asia/Bangkok -->
# G01 sLPM — GATA6 evidence and crosswalk addendum
DATE=2026-12-07
ROOT=1co-TGPSC-Hold
PROJECT=NEBULA N-001
MODULE=G01 BIO GENOME
NODE=G01_sLPM_CELL_ATLAS
MODE=RESEARCH_ONLY
VERSION=NO_VERSION
POLICY=ADD_MORE_NEVER_ERASE
STATUS=GATA6_LITERATURE_AUDIT_VERIFIED; PEtracer_RAW_TABLES_PENDING; HESTA_GENE_LEVEL_QUERY_PENDING

## 1. Internal archive search
Searched available Library records and prior NEBULA knowledge exports for:
- GATA6
- splanchnic lateral plate mesoderm
- PEtracer S2/S3/S4
- marker / lineage / stage crosswalk.
Relevant internal sources found include NUPB-001_MASTER_BOX_EXPORT_168.txt, NEBULA_N001_PORTABLE_KNOWLEDGE_CORE_NotebookLM.txt, NEBULA_N001_GOOGLE_AI_STUDIO_PORTABLE_LAB.txt and ARAYA cell-core prototypes.
These contain general cell/lineage governance and biological architecture concepts, but this pass did not locate a source-verified GATA6 gene-expression matrix, GATA6 experimental result, or the raw PEtracer S2/S3/S4 CSVs.
Internal search absence is not proof that no copy exists elsewhere.

## 2. GATA6 — evidence classification
GATA6 is a transcription factor / developmental regulator. It should be tracked as a candidate regulatory gene and context-dependent expression marker, NOT as a unique sLPM identity marker or lineage tracer.

### 2.1 Early lateral mesoderm specification
A 2025 bioRxiv preprint using directed differentiation of mouse embryonic stem cells reports that GATA6 participates in anterior primitive-streak progenitor segregation. In its model, NODAL/WNT context changes GATA6-associated regulatory output; during mesoderm progression GATA6 promotes lateral mesoderm specification and represses paraxial mesoderm fate. The same paper also describes GATA6 roles in endodermal fate.
Status: SOURCE_VERIFIED_PREPRINT; NOT_PEER_REVIEWED in the indexed record.
Source: https://doi.org/10.1101/2025.06.20.660704
PMC: https://pmc.ncbi.nlm.nih.gov/articles/PMC12262344/
PMID: 40667130.

Interpretation: this supports GATA6 as an upstream fate-patterning regulator relevant to lateral mesoderm emergence. It does not prove GATA6 uniquely labels the splanchnic LPM branch or that every GATA6+ cell is sLPM.

### 2.2 Human precardiac mesoderm
A peer-reviewed eLife study reports GATA6 regulation of WNT and BMP programs during early human cardiogenesis. GATA6 loss-of-function hESCs show impaired cardiac progenitor specification and cardiomyocyte generation, with early defects at mesendoderm/lateral mesoderm patterning. The paper discusses precardiac mesoderm and downstream cardiac programmes.
Status: SOURCE_VERIFIED; in-vitro hESC differentiation model, not direct human embryo lineage tracing.
Source: https://elifesciences.org/articles/100797
PubMed: https://pubmed.ncbi.nlm.nih.gov/39026742/

Interpretation: GATA6 is relevant to lateral/precardiac mesoderm regulatory state, but cardiac differentiation in vitro is not proof of direct PEtracer ancestry or in-vivo human sLPM fate.

### 2.3 Mouse embryonic tissue expression
A 1996 Developmental Biology study reports Gata6 expression in precardiac mesoderm, embryonic heart tube and primitive gut; later expression also in arterial smooth muscle, developing bronchi, and urogenital structures.
Status: SOURCE_VERIFIED; historical mouse expression study.
Source: https://pubmed.ncbi.nlm.nih.gov/8660897/
DOI: 10.1006/dbio.1996.0165.

Interpretation: broad multi-lineage expression reinforces that GATA6 is not specific to sLPM. In the developing lung, GATA6 can be expressed in pulmonary endoderm/epithelium; this must not be mistaken for sLPM-derived lung mesenchyme.

### 2.4 Fetal lung functional study
A pulmonary development study reports Gata6 expression predominantly in developing pulmonary endoderm/epithelium and later also in pulmonary mesenchyme, with functional involvement in branching morphogenesis and epithelial differentiation.
Status: SOURCE_VERIFIED; mouse fetal lung study.
Source: https://pubmed.ncbi.nlm.nih.gov/11171334/

Interpretation: record tissue compartment explicitly (epithelium vs mesenchyme). GATA6-positive lung tissue alone cannot establish a mesodermal lineage.

## 3. GATA6 placement in Subtype × Marker × Ancestral linkage × Fate-restricted clade
Use the following provisional register. Blank numeric fields remain pending source extraction.

| MELA subtype / ID | GATA6 status | S2 marker list | S3 linkage | S4 clade |
|---|---|---|---|---|
| Splanchnic mesoderm 80a | Candidate regulator; expression not subtype-specific | RAW S2 PENDING | RAW S3 PENDING | RAW S4 PENDING |
| Splanchnic cardiopulmonary 80b | Candidate regulator; verify compartment and stage | RAW S2 PENDING | RAW S3 PENDING | RAW S4 PENDING |
| Splanchnic gastric 80c | Candidate regulator; primitive-gut context reported | RAW S2 PENDING | RAW S3 PENDING | RAW S4 PENDING |
| Splanchnic intestinal 80d | Candidate regulator; do not infer subtype specificity | RAW S2 PENDING | RAW S3 PENDING | RAW S4 PENDING |
| Splanchnic septum transversum 80e | Candidate regulator; organ/tissue context needs validation | RAW S2 PENDING | RAW S3 PENDING | RAW S4 PENDING |
| Epicardium 72 / cardiac field 73-75 | Relevant to precardiac/cardiac regulatory programmes; not unique marker | RAW S2 PENDING | RAW S3 PENDING | RAW S4 PENDING |
| Mesothelium 79 | Expression/lineage relationship requires direct dataset check | RAW S2 PENDING | RAW S3 PENDING | RAW S4 PENDING |
| Pharyngeal mesoderm 88 | Keep annotation conflict visible: MELA cluster=splanchnic, lineage=Paraxial | RAW S2 PENDING | RAW S3 PENDING | RAW S4 PENDING |

No GATA6 value, expression score, fold change, p-value, linkage score, or clade count is invented in this register.

## 4. HESTA human spatial integration
HESTA GEO series GSE326326 covers 13 human embryos, 77 sagittal sections, CS12-CS23, Stereo-seq spatial transcriptomics integrated with snRNA-seq. GEO says raw sequencing data are not provided due to privacy concerns; processed HESTA.h5ad/GEF/TIFF outputs are listed.
Sources:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326
- https://db.cngb.org/hesta/
- https://ngdc.cncb.ac.cn/gsa-human/browse/HRA017263

GATA6 integration plan:
1. Query GATA6 in processed HESTA gene expression matrices for each accessible sample/section.
2. Record exact gene identifier, count/normalized expression, tissue annotation, section, embryo and CS stage.
3. Inspect whether expression maps to cardiac/precardiac region, primitive gut, lung epithelium, pulmonary mesenchyme, arterial smooth muscle or another compartment.
4. Compare with independent cell-type annotations and co-expression panels; do not infer sLPM from GATA6 alone.
5. Record missing gene / unavailable sample separately from true zero expression.
Status: GATA6 has NOT yet been queried in HESTA h5ad/GEF files. HESTA metadata is verified; gene-level expression remains pending.

## 5. Cross-species evidence gates
- MOUSE_S2_IDENTITY: exact cell subtype + marker/rationale from Table S2.
- MOUSE_S3_ANCESTRY: exact pairwise ancestral-linkage statistics from Table S3.
- MOUSE_S4_FATE_RESTRICTION: exact fate-restricted clade statistics from Table S4.
- HUMAN_HESTA_SPATIAL: GATA6 spatial expression with section and Carnegie stage.
- CROSS_SPECIES_HYPOTHESIS: only after orthology, compartment and developmental-stage checks.
Spatial overlap or shared GATA6 expression is not direct ancestry evidence.

## 6. Pending work
1. Obtain raw PEtracer Table S2/S3/S4 CSV bytes; preserve original tables and checksums only if actually computed.
2. Extract exact S2 markers/rationales for sLPM-related subtypes.
3. Filter exact S3 pairwise links among IDs 72, 73b/c, 74, 75a-f, 79, 80a-e and relevant adjacent types; preserve p-values and normalized scores.
4. Extract S4 fate-restricted clade counts/timing/size for the same fates.
5. Query GATA6 in HESTA processed gene matrices; record per-section gene expression and tissue compartment.
6. Build the joined crosswalk only after steps 1-5, preserving missing values and provenance.

## 7. Source list
- Gordillo et al. 2025 bioRxiv, DOI 10.1101/2025.06.20.660704 (preprint).
- GATA6 regulates WNT and BMP programs to pattern precardiac mesoderm, eLife: https://elifesciences.org/articles/100797
- Morrisey et al. 1996, Dev Biol, DOI 10.1006/dbio.1996.0165.
- Fetal pulmonary GATA6 study, PMID 11171334.
- HESTA GEO GSE326326.
- PEtracer Cell paper, DOI 10.1016/j.cell.2026.09.050; MELA portal https://mela.wi.mit.edu/download/
