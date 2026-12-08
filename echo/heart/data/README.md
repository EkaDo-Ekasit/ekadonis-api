<!-- ECHO_TIMESTAMP_EVENT=G01-DATA-ROOM-2026-12-08; TIMEZONE=Asia/Bangkok; DATE=2026-12-08 -->
# G01 Cardiac Data Intake — Echo Room

Status: SOURCE DISCOVERY COMPLETE FOR LISTED PUBLIC RECORDS / BYTE-LEVEL INGESTION PENDING
Branch: n001-bridge-live
Mode: RESEARCH_ONLY / SIMULATION_ONLY
Rule: ADD_MORE_NEVER_ERASE
Species firewall: HESTA Homo sapiens != MELA Mus musculus

## Room map
- `hesta/`: human Stereo-seq spatial transcriptome metadata, H5AD intake manifest and schema/QC plan.
- `mela/`: mouse lineage, Isl1/ATAC/ChIP-seq and S2–S4 intake boundaries.
- `literature/`: publication-to-dataset provenance, assay/stage distinctions and evidence synthesis.
- `manifests/`: machine-readable public dataset register.
- `tools/`: local/offline validation utilities; no automatic public-data download by default.
- `receipts/`: append-only receipts for exact downloaded bytes, file sizes, checksums and validation outcomes.

## Source discovery summary
- HESTA spatial Stereo-seq: GEO GSE326326; 77 samples, 13 human embryos, CS12–CS23; processed H5AD/GEF/TIFF supplements; 2.2 TB aggregate GEO RAW TAR. Raw Stereo-seq reads are deposited separately at GSA-Human HRA017263.
- HESTA snRNA-seq: GEO GSE325829; raw data at GSA-Human HRA017541.
- HESTA analysis code: public repository https://github.com/Yuejiao2025/HESTA.
- Gao et al. Isl1 datasets: GSE126398 embryo Isl1 ChIP-seq; GSE126400 Day-5 CPC Isl1 ChIP-seq; CPC ATAC GSE81815; embryo ATAC GSE110436.
- Additional lineage context: GSE108879 (SHF single-cell transcriptome); GSE59033 (early FHF/SHF lineage restriction); GSE267719 (Wnt2-CreERT2 cardiopulmonary progenitor lineage; check sample-specific processed file availability before intake).
- Human fetal epicardium context: GSE216019 / Cambridge Sinha Lab processed integrated fetal/adult heart H5AD explorer.

## Intake rules
1. Record accession, sample, organism, stage, sex, tissue, assay, genome build, source URL and publication.
2. Download only selected samples needed for a defined analysis; never mirror the 2.2 TB series wholesale into this repository.
3. Keep large H5AD/GEF/FASTQ files out of Git history. Use a permitted external object store or Git LFS only after quota/licence/permission review. Commit small manifests, scripts, logs and receipts.
4. Compute SHA-256 from exact downloaded bytes; record expected vs observed byte count and source MD5 if provided.
5. Validate AnnData obs/var, matrix shape, layers, embeddings, spatial coordinates, feature identifiers and genome build before biological analysis.
6. No cross-species join by gene symbol alone. MELA/HESTA mapping requires orthology table, genome/build provenance and explicit hypothesis label.
7. No clinical inference, human embryo re-identification, or attempt to identify donors. Use only public, aggregate research data within source terms.

## Receipts
No H5AD/CSV/GEF bytes have been downloaded or validated by this commit. This room is a source register and reproducible intake specification, not a data payload.

- [GitHub write and verification receipt](receipts/G01_DATA_INTAKE_RECEIPT_2026-12-08.md) — file/manifest/index checks and explicit data-download/Actions limitations.

## New evidence capsule — HESTA SAN × MELA × maternal–fetal clock
- [Integrated evidence capsule](literature/G01_HESTA_MELA_MATERNAL_FETAL_CLOCK_2026-12-08.md) — includes primary-source links, evidence matrix and corrections.
- HESTA: CS17 SAN spatial evidence; zebrafish-orthologue CRISPR functional tests are not human-embryo edits.
- MELA: PEtracer lineage dataset is a TreeData/H5TD resource; do not assume H5AD/CSV. Project subtype IDs remain USER_REPORTED pending original annotation mapping.
- Circadian: fetal-heart Per2/Clock developmental abundance data are not equivalent to a measured 24-hour oscillation. Maternal entrainment and offspring cardiometabolic risk are evidence-qualified separately.
- No external payload bytes downloaded or biological analysis run by this update.
