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

- GSE79700 (Wang Day-7 EB RNA-seq) contains GSM2101278 control shRNA and GSM2101279 Isl1 knockdown shRNA; GSM2101279 provides the Cuffdiff gene_exp.diff.xls condition-level table, not per-replicate raw counts.\n- GSM2101276 (Wang Day-7 EB ISL1 ChIP): GEO states mm9; Bowtie 2.2.4; MACS 1.4.2; PeakAnalyzer 1.4. Supplementary BED is a nearest-TSS annotated BED. Raw coordinate rows have not yet been imported or independently parsed.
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


## Actual downloaded coordinate audit — GitHub Actions run 47962618432

- Day-5 CPC ATAC: 26,429 valid raw BED-like intervals, 15,351 unique annotated gene symbols.
- Day-7 EB ISL1 ChIP: 2,499 valid raw intervals, 2,049 unique annotated symbols.
- Day-7 EB JMJD3 ChIP: 12,135 valid raw intervals, 4,524 unique annotated symbols.
- Combined per-peak export: 41,063 rows in reports/cardiac_genomics/peak_coordinates.tsv.
- Day-5 CPC ATAC-to-RNA symbol join: 13,712 matched genes; expression table contains 20,701 symbols and per-replicate raw count/RPKM columns.
- Day-7 EB ChIP-to-Cuffdiff gene join: 3,321 matched genes; condition-level values for control and shIsl1, not per-replicate expression.
- MACS XLS peak row counts: ISL1 2,499; JMJD3 13,139. The PeakAnalyzer BED for JMJD3 has 12,135 intervals; preserve both source representations and do not treat them as interchangeable.
- Genome build is mm9 in the relevant GEO sample metadata. Coordinates remain raw as supplied; coordinate origin/interval convention is not independently certified. No liftover.


## Observed MACS XLS to PeakAnalyzer BED coordinate conversion

Per-peak exact comparison found that the BED intervals correspond to MACS XLS intervals under:
- BED_start = MACS_start - 1
- BED_end = MACS_end

Results:
- ISL1 Day-7 EB: 2,499/2,499 exact matches after this conversion.
- JMJD3 Day-7 EB: 12,135/13,139 exact matches after conversion; 1,004 MACS XLS intervals are unmatched in the PeakAnalyzer BED; no BED-only intervals.

This is consistent with 1-based closed MACS output converted to 0-based half-open BED output. The pipeline retains the original values and writes a per-peak reconciliation table. The 1,004 unmatched JMJD3 rows remain in the source-derived MACS export; no row is silently dropped.

Generated outputs:
- reports/cardiac_genomics/macs_peak_coordinates.tsv
- reports/cardiac_genomics/macs_bed_reconciliation.tsv

Day-5 CPC ATAC supplied file is control ATAC. The RNA table contains control and Isl1-KO replicate expression columns, so current links associate control ATAC peak-annotated genes with both RNA conditions; they do not represent a paired differential ATAC contrast.
