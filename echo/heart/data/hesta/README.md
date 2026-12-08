# HESTA — Human Spatial Transcriptomics Intake

Species: Homo sapiens
Primary spatial series: GSE326326
Paper: Spatiotemporal transcriptome atlas of human embryos after gastrulation, Nature 2026, DOI 10.1038/s41586-026-10545-0
Platform: Stereo-seq / DNBSEQ-T7
Reference assembly reported by GEO samples: GRCh38.p12
Processed files: HESTA.h5ad (raw and normalized counts), GEF, H&E TIFF
Raw Stereo-seq data: GSA-Human HRA017263
Companion snRNA-seq: GSE325829 / GSA-Human HRA017541

## Priority sample intake
- GSM9629291 — CS12-13, Embryo1 Section2, male; H5AD 199.0 MB; GEF 5.1 GB.
- GSM9629316 — CS14-15, Embryo3 Section1, male; H5AD 785.3 MB; GEF 7.5 GB.
- GSM9629329 — listed in GSE326326 as CS17, Embryo1 Section9. Sample-level sex, exact supplement filename and file size are pending direct sample-page verification.

The GEO series lists 77 spatial samples across 13 embryos and an aggregate 2.2 TB RAW TAR. Select individual sample files only. Do not mirror the full archive.

## H5AD validation contract
Before analysis, record exact bytes and SHA-256, then inspect:
- AnnData shape (n_obs, n_vars), obs/var column names and index uniqueness.
- X dtype/sparsity and available layers (raw counts vs normalized values).
- obs fields for sample, embryo, section, stage, tissue/region, QC metrics and cell/bin labels.
- var feature IDs, symbols, Ensembl release, genome assembly and duplicate handling.
- obsm spatial coordinates, coordinate units/origin/orientation and alignment to H&E.
- uns metadata, preprocessing history, normalization and binning resolution.
- missingness, duplicated observations/features, zero-count bins, outlier library sizes and coordinate collisions.
- GATA6 query: ENSG00000141448 only after verifying feature-ID namespace/version and exact row mapping; distinguish detected counts, normalized expression and regulon activity.

## Biological analysis sequence
1. Verify sample metadata and H5AD structure.
2. Locate heart/OFT/valve precursor spatial annotations using the paper's labels and marker panel; do not infer tissue solely from a single marker.
3. Inspect GATA6 feature distribution and compare with independently defined valve precursor annotations.
4. Keep raw counts and normalized expression separate.
5. Use the published GATA6 regulon supplementary file for gene-set scoring only after exact gene IDs and species provenance are reconciled.
6. Report spatial enrichment as descriptive/associative unless perturbation evidence supports causality.
7. Do not infer lineage ancestry from spatial co-localization.

## Published resources
- GEO series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326
- Nature paper: https://doi.org/10.1038/s41586-026-10545-0
- Public HESTA analysis code: https://github.com/Yuejiao2025/HESTA
- HESTA data explorer: https://db.genomics.cn/hesta
- Raw Stereo-seq: https://ngdc.cncb.ac.cn/gsa-human/browse (HRA017263)
- Companion snRNA-seq: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE325829

Status: SOURCE DISCOVERY RECORDED / H5AD BYTES NOT YET DOWNLOADED OR VALIDATED.

## SAN / pacemaker evidence note (2026-12-08)
- Nature 2026 localizes a SAN-associated region in CS17 E1S3; spatial panels include SHOX2 and RORA, and RNA-scope supports KIAA1324L/RORA co-localization with HCN4.
- CRISPR-Cas9 functional perturbation reported by the paper targets zebrafish orthologues; reduced pacemaker-cell counts/heart rate are model-organism functional evidence, not direct human embryo knockout evidence.
- Do not assume GSM9629329 is the exact E1S3 section. Resolve the paper-to-GEO sample crosswalk before selecting a sample.
- Reference: https://doi.org/10.1038/s41586-026-10545-0
