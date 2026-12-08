# N001 — GRCh38.p14 × RHNumtS.2 × MTRNR2L alignment work package

- Mode: SIMULATION_ONLY
- Version: NO_VERSION
- Rule: ADD_MORE_NEVER_ERASE
- Query set: Humanin, MOTS-c, SHLP1–SHLP6 and alternate Humanin candidate.
- Candidate FASTA remains at `research/mitochondria-vesicle-cell-time/MDP_ORF_CANDIDATES_NC_012920_1.fasta`.

## Execution state

This work package defines target datasets and a reproducible comparison design. **No sequence-level alignment was executed in this update.** No identity, coverage, hit count or no-hit result is claimed. NUMT exclusion is NOT PASSED; genomic origin remains U/HOLD.

## GRCh38.p14

NCBI assembly accession: `GCF_000001405.40`.
Source: https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001405.40/

The exact genomic FASTA, sequence-report metadata and SHA-256 checksum still need to be retrieved and recorded. Whole-assembly screening must include primary, alternate, unlocalized, unplaced, decoy and patch sequences supplied by the selected package.

## RHNumtS.2 build compatibility

RHNumtS.2 was originally mapped on **hg18**, not GRCh38.p14. The paper reports 766 high-scoring fragments assembled into 585 NUMT loci. Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC3228558/

Do not compare its original nuclear coordinates directly with GRCh38.p14. Retrieve and preserve the original supplementary workbook; lift hg18 nuclear intervals with a versioned hg18-to-GRCh38 chain; report mapped, split, ambiguous and unmapped records. Separately compare candidate intervals against the catalogue's rCRS mitochondrial coordinates. Retrieval, liftover and candidate-specific overlap are all NOT RUN.

## MTRNR2L paralog set

NCBI GRCh38.p14 coordinates for MTRNR2L1–MTRNR2L13 are recorded in `MTRNR2L_GRCH38_P14_LOCUS_MANIFEST.json`. The manifest stores chromosome RefSeq accession.version, 1-based inclusive interval, strand and source gene record. MTRNR2L6 also includes an alternate-reference locus.

These are annotated target coordinates only. Extract each target sequence from the exact GRCh38.p14 assembly and align all candidate sequences in both orientations. Add ±1 kb flanks where possible. Do not infer transcription, translation or peptide production from gene coordinates.

## Reproducible alignment design

1. Verify candidate FASTA by re-extracting every interval from official NC_012920.1 and comparing SHA-256 checksums.
2. Build a nucleotide search database from the exact GRCh38.p14 assembly package. Keep all primary/alternate/decoy/unplaced records and record database build metadata.
3. Align every query with short-query-appropriate nucleotide parameters. Retain all significant hits, not only the best hit.
4. Extract each MTRNR2L locus and flanks; compare every MDP query to each target and its reverse complement.
5. Retrieve RHNumtS.2 supplementary data; preserve hg18 and rCRS coordinates; lift nuclear coordinates using a named/versioned chain; separately intersect candidate mtDNA coordinates with rCRS NUMT fragments.
6. Record query/target coordinates, strand, percent identity, aligned length, query and target coverage, mismatches, gaps, e-value, bit score, flanking context, tool versions, command lines, checksums and run ID.
7. Publish raw results only after execution. Missing results are NOT_RUN, not zero hits.

## Output schema

`query_id, target_database, target_accession, target_locus, target_start, target_end, target_strand, query_start, query_end, query_length, aligned_length, percent_identity, query_coverage, target_coverage, mismatches, gap_opens, evalue, bit_score, flanking_context_status, source_version, run_id`

## Six-room routing

- Room 01: assembly and nuclear NUMT/paralog loci.
- Room 02: immutable MDP query FASTA and ORF candidate coordinates.
- Room 03: no causal metabolic interpretation from sequence alignment.
- Room 04: genomic alignment does not prove EV/vesicle cargo or delivery.
- Room 05: distinguish MTRNR2L transcript/paralog evidence from mtDNA MDP evidence.
- Room 06: retain tissue, sample provenance, ancestry, age and collection-time metadata; reference absence does not exclude private NUMTs.

## Evidence ledger

| Gate | State |
|---|---|
| GRCh38.p14 assembly accession | Identified |
| Full assembly FASTA and checksum | NOT VERIFIED |
| MTRNR2L1–13 coordinate manifest | CREATED |
| MTRNR2L sequence alignment | NOT RUN |
| RHNumtS.2 supplementary workbook | Retrieval NOT CONFIRMED |
| hg18→GRCh38.p14 liftover | NOT RUN |
| Candidate-specific RHNumtS.2 overlap | NOT RUN |
| Whole-assembly alignment | NOT RUN |
| NUMT exclusion | NOT PASSED |
| Genomic origin | U / HOLD |

A nuclear hit is a competing genomic template, not proof of expression. No hit in a reference assembly/catalogue does not exclude private or individual-specific NUMTs. Sample-level genomic-origin claims require sample provenance and NUMT-aware or orthogonal evidence.

`UNKNOWN_SOURCE=HOLD` · `USER_PROVIDED!=VERIFIED` · `VERIFY_BEFORE_INTEGRATION` · `SIMULATION_ONLY`
