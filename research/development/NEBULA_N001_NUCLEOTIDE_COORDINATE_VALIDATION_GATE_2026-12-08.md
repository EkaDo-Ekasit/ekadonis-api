# NEBULA N-001 — Nucleotide Coordinate Validation Gate

EVENT_ID=N001-ECHO-SLPM-CARDIAC-METABOLIC-20261208-02
RECORDED_AT=2026-12-08T18:59:19.983+07:00
MODE=RESEARCH_ONLY|SIMULATION_ONLY
VERSION=NO_VERSION
POLICY=ADD_MORE_NEVER_ERASE
UNKNOWN_SOURCE=HOLD

## Purpose
A reusable, species-locked gate for gene, transcript, enhancer and ATAC peak
intervals. A published peak count, gene symbol, spatial expression spot or
overlap summary is not a validated nucleotide coordinate.

## Required immutable provenance per feature
1. Source accession and exact downloadable source file URL/name.
2. Exact file bytes and SHA-256 computed from those bytes.
3. Species/taxonomy ID and strain/sex/condition where available.
4. Reference assembly accession AND exact FASTA package/version/checksum.
5. Sequence accession/contig ID and contig length.
6. Annotation release and exact stable feature ID (gene/transcript/enhancer/peak).
7. Coordinate convention and strand. Preserve source coordinates before conversion.
8. Sample ID, assay, tissue, cell identity, lineage evidence, developmental stage,
   anatomical region and spatial coordinates, each as separate fields.
9. Independent reviewer and review receipt.

## Coordinate conventions
- BED: 0-based, half-open [start,end).
- GFF/GTF: 1-based, closed [start,end].
- GRanges: confirm package semantics; do not infer from file extension.
- VCF: 1-based position; variant REF/ALT must be validated against reference.
- Do not silently convert. Store source_start/source_end and normalized_start/
  normalized_end in separate fields with conversion provenance.

## Exact sequence test
For every interval:
- Validate contig exists in the exact reference FASTA.
- Validate 0 <= start < end <= contig_length after explicit normalization.
- Extract reference slice from the exact FASTA and compute SHA-256.
- Compare to any source-provided sequence only if the source defines one.
- Confirm contig naming/version and reference checksum.
- Reject ambiguous aliases, duplicated IDs, mismatched species, assembly mismatch,
  off-by-one ambiguity, zero-length intervals and sequence mismatch.
- Record PASS per feature; workflow aggregate remains PARTIAL/FAIL if any unresolved
  HOLD records exist. Never hide HOLD counts behind a successful subset.

## Enhancer and peak edge requirements
- Peak overlap with an enhancer is positional overlap, not enhancer activity.
- Enhancer-to-gene links require source-supported link IDs or a separately validated
  inference model, with distance, assay, cell type, time and species recorded.
- ATAC accessibility is not proof of transcription-factor occupancy or causality.
- Expression of a gene is not evidence that a particular enhancer regulates it.
- Do not infer enhancer/peak intervals from scRNA-seq or spatial transcriptomic spots.

## Species/reference firewall for current project
- Existing mouse MELA: mm9 / GCF_000001635.18.
- New WNT2 CPP GSE267719: Mus musculus; reference assembly not yet established.
- New mouse comparator GSE240137: mm10 / refdata-gex-mm10-2020-A (article-reported).
- Existing human HESTA: GRCh38.p12 / GCF_000001405.38.
- New human multiome: GRCh38-2020-A (10x package; article-reported).
- New human Visium: GRCh38-3.0.0 or GRCh38-2020-A by sample/preparation (article-reported).
- No cross-species join, no unverified assembly equivalence, no liftover by default.

## Required status vocabulary
SOURCE_PENDING | ASSEMBLY_PENDING | COORDINATE_CONVENTION_PENDING |
REFERENCE_SLICE_PENDING | PASS | HOLD | CONFLICT | REJECTED

A dataset-level PASS does not imply every feature passes. Keep per-feature status
and unresolved counts visible. Chromosome-room IDs remain NOT_INVENTORIED until
actual room identifiers are discovered in the repository.
