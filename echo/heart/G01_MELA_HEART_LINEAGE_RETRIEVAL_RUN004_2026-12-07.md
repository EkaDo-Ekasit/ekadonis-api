# G01 — MELA Heart Lineage Retrieval / RUN 004

Date: 2026-12-07
Root: 1co-TGPSC-Hold
Project: NEBULA N-001
Room: echo/heart/
Mode: SIMULATION_ONLY / research documentation
Policy: ADD_MORE_NEVER_ERASE
Working branch: n001-bridge-live

## Room and authority
The logical Heart room was found at `echo/heart/`. Its README defines GitHub as an append-only archive, not a living biological or physical runtime. The repository governance charter permits public-source research and additive documentation on the working branch. No write to `main`, workflow activation, device command, or external synchronization was attempted.

## Upstream heart vignette inspected
Source: https://github.com/jweissmanlab/MELA-2026/blob/v1/vignettes/heart.ipynb
Blob SHA: `bc51dd95d9066257fd1ca621c27cc1d10c717cb0`

Purpose stated by the notebook: determine how different heart cell types arise from mesoderm and heart fields.

Heart-field grouping encoded in the notebook:
- pSHF: Inflow tract, Atria, Second heart field (posterior).
- aSHF: Right ventricle, Outflow tract, Second heart field (anterior).
- JCF: Juxtacardiac field.
- FHF: Left ventricle, Atrioventricular canal, First heart field.
- Separate cardiac-associated groups: Epicardium and Endocardial cell.

Analysis design encoded in the notebook:
- Fate commitment annotated at threshold 0.9.
- Pairwise ancestral linkage grouped across E8.0, E8.5 and E9.0-E10.0.
- Heart-restricted progenitors and heart-field-restricted clades.
- Clade number, mean size and inferred restriction time.
- Fraction of heart-field clades specified directly from mesoderm.
- Progenitor-clade coherence, endocardial-containing clades and field co-occurrence.

Marker panel in this notebook (not a substitute for Table S2): Nr2f2, Tbx5, Shox2, Tnnt2, Nkx2-5, Isl1, Rgs5, Tbx1, Hand1, Mab21l2, Tbx18, Wt1, Kdr, Nfatc1, Myl3, Myh7, Myh6, Bmp2.

## Supplementary CSV retrieval status
Official MELA download catalogue lists:
- Table S2 cell subtypes with markers/rationale — 224 KB.
- Table S3 E9.5 pairwise linkage with annotation — 476 KB.
- Table S4 E9.5 fate-restricted clade statistics — 15 KB.

Direct downloads attempted for all three official endpoints; all failed through the available retrieval route. The MELA Zenodo record 10.5281/zenodo.23088914 was inspected and its indexed file list showed the processed embryo H5TD and combined tables, but not these three supplementary CSV payloads.

Therefore:
- S2 = CATALOG_CONFIRMED / RAW_CSV_NOT_RETRIEVED
- S3 = CATALOG_CONFIRMED / RAW_CSV_NOT_RETRIEVED
- S4 = CATALOG_CONFIRMED / RAW_CSV_NOT_RETRIEVED
- No row counts, headers, requested-ID subsets or checksums are claimed.

## Evidence boundary
The notebook was inspected but not executed; its plots and numeric results were not generated or retrieved. Notebook marker genes are not represented as exact S2 annotations. MELA is mouse lineage evidence; HESTA is human spatial evidence. Cross-species correspondence remains a hypothesis layer, not direct human lineage tracing.

## Next
1. Find an authoritative downloadable copy of S2/S3/S4 or obtain the files from the user.
2. Parse exact source bytes and filter requested subtype IDs.
3. Extract S3 linkage statistics and S4 clade statistics.
4. Then select comparable HESTA heart/lung sections and query GATA6 by stage, tissue and space.

Status: OPEN / HOLD_FOR_RAW_SUPPLEMENTARY_TABLES
