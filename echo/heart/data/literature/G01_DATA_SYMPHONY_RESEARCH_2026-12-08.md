# G01 Data Symphony — Public Dataset and Methods Synthesis

Date: 2026-12-08 (Asia/Bangkok)
Project: NEBULA N-001 / G01
Mode: RESEARCH_ONLY / SIMULATION_ONLY
Rule: ADD_MORE_NEVER_ERASE

## A. HESTA human embryo atlas — primary spatial resource
The 2026 Nature study "Spatiotemporal transcriptome atlas of human embryos after gastrulation" describes Stereo-seq across 77 sagittal sections from 13 human embryos, Carnegie stages 12–23, integrated with snRNA-seq. GEO separates processed spatial Stereo-seq (GSE326326) from processed snRNA-seq (GSE325829). Raw Stereo-seq and raw snRNA-seq are deposited separately at GSA-Human HRA017263 and HRA017541. The study's HESTA analysis scripts are public at Yuejiao2025/HESTA.

Important distinction: GSE326326 is a processed spatial series, while GSE325829 is the companion single-nucleus RNA-seq series. Do not conflate them or label all records as raw reads. GEO's aggregate GSE326326_RAW.tar is approximately 2.2 TB; selected sample-level H5AD/GEF files are the practical starting point.

## B. Verified selected HESTA metadata
- GSM9629291: CS12-13, Embryo1 Section2, male; HESTA.h5ad listed at 199.0 MB; GEF 5.1 GB.
- GSM9629316: CS14-15, Embryo3 Section1, male; HESTA.h5ad 785.3 MB; GEF 7.5 GB.
- GSM9629329: GSE326326 series roster lists CS17, Embryo1 Section9. The sample-specific page could not be independently reviewed in this source pass; sex, exact H5AD filename and size remain HOLD.
These are whole-embryo spatial sections, not automatically isolated heart-only samples. Region annotation and coordinate-level heart/OFT/valve selection must precede a heart-specific query.

## C. HESTA processing and interpretation
GEO sample records report GRCh38.p12 alignment using STAR 2.7.10a, Stereo-seq CID/MID processing, and HESTA.h5ad containing raw and normalized counts. Before GATA6 query, inspect AnnData feature namespace, gene ID version, matrix layers, spatial coordinate conventions, region labels and preprocessing. ENSG00000141448 is a candidate query key; it is not a validated feature match until var index/symbol mapping is inspected.

Spatial expression or co-localization does not establish lineage ancestry or direct transcription-factor binding. Regulon activity inferred from a network is not equivalent to direct occupancy or perturbation.

## D. MELA mouse epigenetic and lineage datasets
GSE126398: embryo Isl1 ChIP-seq (E8.25–E9.0 anterior embryo).
GSE126400: Day-5 CPC Isl1 ChIP-seq.
GSE81815 and GSE110436: ATAC-seq contexts previously recorded in project notes as CPC and embryo respectively; reconfirm sample-level metadata before exact joins.
GSE108879: single-cell SHF lineage deployment.
GSE59033: early lineage restriction and regional segregation of FHF/SHF.
GSE267719: Wnt2-CreERT2 cardiopulmonary progenitor allocation; supplementary processed data availability must be checked before claiming H5AD download.

These studies differ in stage, assay, model and biological question. They can triangulate mechanisms but cannot be collapsed into a single trajectory without explicit experimental crosswalks.

## E. GATA6 published regulon resource
The eLife 2026 developing human OFT atlas provides supplementary XLSX files including:
- Supplementary file 1: accession numbers of single-cell experiments and spatial transcriptomics.
- Supplementary file 2: top 100 marker genes for 18 clusters.
- Supplementary file 3: GATA6 regulon genes associated with GATA6 binding in E11.5 mouse OFT/pharyngeal arches; links based on peaks with fold enrichment >10 and GREAT association rules.
This supplement is a cross-species evidence layer: mouse occupancy supports links considered in a human regulon context. It is not direct human OFT ChIP-seq. MECOM, NOTCH2 and LTBP1 have stronger described occupancy support in the paper; do not assume SEMA3C and PLXNA2 have equal direct-target evidence. Retrieve and inspect the actual XLSX before final per-gene classification.

Supplement links:
- https://cdn.elifesciences.org/articles/107748/elife-107748-supp1-v1.xlsx
- https://cdn.elifesciences.org/articles/107748/elife-107748-supp2-v1.xlsx
- https://cdn.elifesciences.org/articles/107748/elife-107748-supp3-v1.xlsx
Article: https://doi.org/10.7554/eLife.107748

## F. Data room and temporal provenance
Each downloaded object must have a separate receipt:
source_accession, source_url, retrieved_at_utc, retrieved_at_local, original_filename, expected_size, observed_size, source_md5_if_available, sha256_exact_bytes, file_type, license/terms_review, schema_validation, QC_summary, operator, commit_sha.
Do not insert guessed timestamps or fabricated checksums. Event time must be observed at download/validation time, not backdated to the publication date.

## G. Sources
- Nature 2026 HESTA paper: https://doi.org/10.1038/s41586-026-10545-0
- GEO GSE326326: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326
- GEO GSE325829: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE325829
- GSA-Human HRA017263 / HRA017541: https://ngdc.cncb.ac.cn/gsa-human/browse
- HESTA analysis code: https://github.com/Yuejiao2025/HESTA
- Gao 2019 GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126398 and https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- SHF lineage GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE108879
- FHF/SHF lineage GEO: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE59033
- GATA6 eLife supplements: https://elifesciences.org/articles/107748/figures

Status: PUBLIC SOURCE DISCOVERY AND LITERATURE SYNTHESIS ARCHIVED; NO LARGE DATA BYTES INGESTED.

## F. HESTA SAN, MELA PEtracer and maternal–fetal circadian timing (additive)
See the full [G01 integrated evidence capsule](G01_HESTA_MELA_MATERNAL_FETAL_CLOCK_2026-12-08.md).

Key evidence corrections:
- HESTA CS17 SAN localization and RNA-scope support RORA/KIAA1324L association with HCN4; CRISPR perturbation of orthologues was conducted in zebrafish, not human embryos.
- MELA PEtracer covers 16 mouse embryos E7.5–E10.0 and resolves about 75% of cell divisions across >1.4M cells. Project subtype IDs remain unverified until mapped to original annotation tables.
- The 2025 fetal clock-gene ontogeny study reports developmental transcript-abundance changes in fetal heart (Per2 at E15.5; Clock at E18.5), not a demonstrated onset of self-sustained circadian oscillation at E15.5.
- Maternal melatonin/cortisol and environmental timing cues support a maternal–fetal entrainment model, but direct cardiac-clock entrainment and deterministic offspring cardiac remodeling require stronger stage- and tissue-specific evidence.

References: https://doi.org/10.1038/s41586-026-10545-0 ; https://doi.org/10.1016/j.cell.2026.09.050 ; https://pmc.ncbi.nlm.nih.gov/articles/PMC12409321/ ; https://pmc.ncbi.nlm.nih.gov/articles/PMC9109407/ ; https://doi.org/10.3389/fcell.2026.1879135
