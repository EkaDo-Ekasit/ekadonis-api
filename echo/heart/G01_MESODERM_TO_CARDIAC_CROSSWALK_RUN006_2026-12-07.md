<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.577318+07:00; TIMEZONE=Asia/Bangkok -->
# G01 — Mesoderm to Cardiac Crosswalk / RUN 006

Date: 2026-12-07
Root: 1co-TGPSC-Hold
Project: NEBULA N-001
Room: echo/heart/
Mode: RESEARCH_DOCUMENTATION_ONLY
Version: NO_VERSION
Policy: ADD_MORE_NEVER_ERASE
Branch: n001-bridge-live

## Goal
Track the path Mesoderm → FHF/aSHF/pSHF → cardiac progenitors → differentiated cardiac cells. Use MELA S2 for curated cell identity, S3 for annotated ancestral linkage and S4 for fate-restricted clade statistics. Then query human HESTA GATA6 by Carnegie stage, tissue/substructure and spatial location. Never merge mouse lineage observations with human spatial-expression observations.

## Governance / internal search
The Heart-room README and authority charter were inspected. They permit routine public-source research, read-only repository inspection and reversible additive documentation on the authorized branch. Repository is public; commit public-safe metadata only. No H5AD/GEF payloads, private health information, credentials or personal data are committed. No main-branch write or background heartbeat is authorized or claimed.
Internal Library/conversation search found project governance archives but no original S2/S3/S4 CSVs or HESTA H5AD payloads in the searched scope.

## MELA record identities — corrected
- Data v1: Zenodo 19892785 / DOI 10.5281/zenodo.19892785; H5TD data, 80.2 GB.
- Data v2: Zenodo 23088914 / DOI 10.5281/zenodo.23088914; H5TD plus combined metadata/character/spatial/scVI/UMAP CSVs, 83.8 GB.
- Final analysis code v1: Zenodo 23111502 / DOI 10.5281/zenodo.23111502; 6.5 MB.
- Official MELA catalogue lists S2 cell subtypes/markers/rationale (224 KB), S3 E9.5 pairwise linkage (476 KB), S4 fate-restricted clade statistics (15 KB).
- Official CSV byte retrieval still failed. No row counts, headers, subset values or checksums are claimed. S2/S3/S4 = CATALOG_CONFIRMED / RAW_CSV_NOT_RETRIEVED.

Earlier records mentioned 19892784 as the data DOI and 22833553 as code; these are corrected by this additive note. The earlier audit remains preserved as history.

## Scope refinement
The 17 upstream sLPM IDs remain the screening subset: 72,73b,73c,74,75a-f,79,80a-e,88. ID88 remains HOLD because existing hierarchy shows a cluster/lineage mismatch. The full heart lineage crosswalk must additionally include every heart-related subtype from S2, including FHF, aSHF, pSHF, JCF, epicardial and endocardial groups and relevant mesoderm progenitors. Do not infer numeric subtype IDs from notebook labels.

## HESTA human pilot sections — metadata verified
GSE326326 is a Homo sapiens Stereo-seq atlas across CS12–CS23, 77 sections from 13 embryos, 50 organs and 198 substructures. GEO states HESTA.h5ad contains raw and normalized counts; GEF contains raw counts; raw sequencing data are not provided.

Selected pilot sections with Heart and Lung Primordium annotations:
- CS12-13_E2S3 / GSM9629296; female; H5AD 706.2 MB; GEF 7.6 GB.
- CS14-15_E1S3 / GSM9629304; female; H5AD 771.7 MB; GEF 7.5 GB.
- CS17_E1S9 / GSM9629329; male; H5AD 1.7 GB; GEF 11.8 GB.
Sex differs at CS17, so stage comparison must record sex and is not a matched longitudinal series. HESTA portal lists Heart.pathway.h5ad across CS12-13 to CS23 and Lung_Primordium.pathway.h5ad across CS12-13, CS14-15 and CS17; sizes/schema not yet inspected.

## GATA6 query contract
Map GATA6 to actual feature identifier per H5AD. Report separately by stage × embryo/section × tissue/substructure × spatial cluster: spot count, detected spots, detection fraction, raw count summary, normalized expression summary, and spatial coordinates. Raw and normalized matrices remain separate. Do not call spots cells. Include contextual tissue labels only when actually annotated.

Status: HESTA H5AD/GEF not downloaded; GATA6 not queried. The HESTA portal has a gene overview interface but no expression values have been extracted in this run.

## Evidence boundary
MELA PEtracer is mouse lineage evidence. HESTA is human spatial-expression evidence. Spatial co-location or GATA6 expression cannot establish lineage ancestry. Cross-species comparison is an orthology/anatomical hypothesis layer only. No cell-level lineage crosswalk is claimed complete.

## Next
1. Obtain MELA S2/S3/S4 original CSV bytes.
2. Obtain one manageable HESTA pilot H5AD or portal-exported GATA6 table; inspect schema and layers.
3. Query GATA6 by stage/tissue/space, with spot counts and normalization semantics.
4. Extend to additional stages after quality checks.
5. Keep mouse lineage and human spatial evidence in separate tables.

Status: OPEN / RAW_MELA_AND_HESTA_PAYLOADS_PENDING
