# Genomic coordinate provenance and join protocol

RECORD_DATE=2026-12-08
STATUS=SPECIFICATION_ONLY; COORDINATE_VALUES_NOT_YET_IMPORTED
MODE=SIMULATION_ONLY

## Required row-level schema

study_id, paper_doi_or_pmid, geo_series, geo_sample, biosample_id,
organism, strain_or_cell_line, biological_material, differentiation_stage,
day_label, perturbation, assay, replicate, control_id, genome_assembly,
chromosome, start, end, strand, coordinate_system, peak_caller,
peak_caller_version, annotation_release, source_file, source_url,
source_file_sha256, retrieved_at, processing_commit, evidence_status.

## Hard join gates

1. Same organism and compatible genome assembly.
2. Explicitly matched biological material and differentiation stage.
3. Sample and replicate identity are traceable to GEO/SRA/BioSample.
4. Coordinate system is established from file documentation and validated with parsers.
5. Chromosome naming and contig policy are normalized without losing original values.
6. Intervals pass bounds checks against the exact reference assembly.
7. Any liftOver is a separate derived file with chain file/version, unmapped fraction and original coordinates retained.
8. Peak-to-gene annotation uses a declared gene annotation release and a documented distance/overlap rule.
9. ATAC peak-to-RNA expression links are associations unless a causal perturbation design supports a stronger claim.

## Known public-source coordinate metadata

- GSM2101276 (Wang Day-7 EB ISL1 ChIP): GEO states mm9; Bowtie 2.2.4; MACS 1.4.2; PeakAnalyzer 1.4. Supplementary BED is a nearest-TSS annotated BED. Raw coordinate rows have not yet been imported or independently parsed.
- GSM2101277 (Wang Day-7 EB JMJD3 ChIP): GEO states mm9; same processing description; supplementary nearest-TSS annotated BED.
- GSM2176274 (Dobreva Day-5 CPC ATAC): GEO states mm9; Bowtie2; SAMtools filtering; Picard duplicate removal; MACS14; annotated BED peak file.
- GSE126400 Day-5 CPC ISL1 ChIP provides a merged bigWig and peak text file. GEO summary identifies the CPC stage; the exact assembly and coordinate schema for each downloadable file must be verified before a coordinate join.

## Current coordinate state

actual_peak_rows_imported=0
actual_rna_rows_imported=0
coordinate_join_executed=false
cross_stage_merge=PROHIBITED
mm9_to_mm10_conversion=NOT_EXECUTED
coordinate_checksum=NOT_COMPUTED

The values above describe this repository update only; they do not assert that source datasets contain zero peaks or zero RNA observations.

## BED caution

BED convention is generally 0-based, half-open, but this project must confirm the actual source file and parser contract before conversion or interval arithmetic. Preserve raw start/end columns and record any conversion explicitly. Never combine a BED interval with 1-based closed coordinates without a documented transformation.

## Acceptance tests for future coordinate import

- file checksum verified after download
- header/column count and coordinate types validated
- chromosome labels resolve against declared assembly
- start >= 0 and end > start
- interval end does not exceed contig length
- duplicate rows and replicate-level overlap reported, not silently dropped
- Day-5 CPC and Day-7 EB remain separate strata
- sample IDs and source links survive every transformation
- test fixture includes a known interval with documented coordinate semantics
