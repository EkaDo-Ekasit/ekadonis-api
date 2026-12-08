# N001 — GRCh38.p14 × RHNumtS.2 × MTRNR2L alignment work package

- Project: NEBULA N-001
- Branch: `n001-bridge-live` (do not write to `main`)
- Mode: `SIMULATION_ONLY`
- Version: `NO_VERSION`
- Preservation: `ADD_MORE_NEVER_ERASE`
- Query set: Humanin, MOTS-c, SHLP1–SHLP6 (+ alternate Humanin candidate)
- Mitochondrial reference: NC_012920.1 (candidate FASTA already stored in the prior MDP audit)

## Current result — preparation completed; alignments not executed

This update creates the alignment target manifest, runbook, cross-room routing and discussion issue. It does **not** report an alignment hit, a no-hit, a percentage identity, a coverage value or a NUMT exclusion pass. The required reference and RHNumtS.2 source files were not locally retrieved and processed in this turn; therefore sequence-level alignment execution is `NOT_RUN` and genomic origin remains `U/HOLD`.

## Reference assembly

NCBI identifies GRCh38.p14 as assembly `GCF_000001405.40`. Use the exact assembly package and record the assembly accession, annotation release, sequence accession.version, downloaded file checksum and date. The reference genome package includes genomic FASTA and sequence-report metadata. Do not mix GRCh38.p14 coordinates with GRCh37/hg19 or hg18.

- Assembly: https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001405.40/

## RHNumtS.2 compatibility warning

The original RHNumtS.2 catalogue was built against **hg18**, not GRCh38.p14. Its paper reports 766 high-scoring fragments assembled into 585 human NUMT loci (627,410 nuclear bases covered). The supplementary table maps nuclear intervals and corresponding rCRS mtDNA intervals. It must be lifted from hg18 to GRCh38.p14 with an explicitly versioned chain before coordinate-level intersection. Preserve unmapped, split and ambiguous lifts; do not force a one-to-one conversion.

- Paper and supplementary-data landing page: https://pmc.ncbi.nlm.nih.gov/articles/PMC3228558/
- Current status: original RHNumtS.2 supplementary table retrieval = NOT CONFIRMED; hg18→GRCh38.p14 liftover = NOT RUN; candidate-specific overlap = NOT RUN.

## MTRNR2L paralog target set

The accompanying `MTRNR2L_GRCH38_P14_LOCUS_MANIFEST.json` records the NCBI GRCh38.p14 gene loci for MTRNR2L1–MTRNR2L13, including RefSeq chromosome accessions, 1-based inclusive coordinates and strand. MTRNR2L6 also has an ALT_REF_LOCI placement; keep that target separate and avoid double-counting it as an independent locus.

These annotations establish target locations only. They do not establish nucleotide identity to a candidate MDP ORF, expression, translation, or peptide production. Each locus must be sequence-extracted from the matching assembly accession.version and aligned in both orientations.

## Required alignment design

1. **Freeze queries.** Use the existing candidate FASTA; verify its sequence hashes against a direct official NC_012920.1 FASTA extraction before any comparison. Preserve the alternate Humanin form as a separate query.
2. **GRCh38.p14 whole-assembly screen.** Search all primary chromosomes, unlocalized/unplaced sequences, alternate loci and decoy/patch sequences included in the selected reference package. Use short-query-appropriate nucleotide alignment settings. Retain all significant HSPs, not only the top hit.
3. **MTRNR2L locus-specific comparison.** Extract each listed paralog locus from the same GRCh38.p14 assembly; extract ±1 kb flanks where available; orient each locus to its annotated strand; compare every MDP query against every locus and its reverse complement. Report percent identity, aligned length, query coverage, target coverage, gaps, mismatches, strand, coordinates and flanking context.
4. **RHNumtS.2 bridge.** Retrieve the original RHNumtS.2 supplementary workbook; preserve original hg18 coordinates and rCRS coordinates. Lift nuclear intervals to GRCh38.p14 using a versioned hg18ToHg38 chain. Independently re-align each candidate to RHNumtS.2 mitochondrial-coordinate fragments using the rCRS coordinate system. Report both coordinate-space and sequence-space results.
5. **Interpretation.** A hit to a nuclear locus is a potential nuclear competing template, not proof of expression. A no-hit in the reference assembly/catalogue is not proof of absence of private or individual-specific NUMTs. Do not promote genomic origin without sample-specific evidence.
6. **Reproducibility.** Record tool names and versions, full command lines, database build dates, FASTA checksums, alignment parameters, raw tabular outputs and a run log. Do not store a made-up hash or mark a stage complete before the output exists.

## Output schema for each alignment hit

`query_id, target_database, target_accession, target_locus, target_start, target_end, target_strand, query_start, query_end, query_length, aligned_length, percent_identity, query_coverage, target_coverage, mismatches, gap_opens, evalue, bit_score, flanking_context_status, source_version, run_id`

## Cross-room routing

- Room 01 Genome & Epigenome: GRCh38.p14 assembly, RHNumtS.2 hg18 liftover, MTRNR2L locus coordinates and nuclear competing templates.
- Room 02 Mitochondrial Peptide Atlas: immutable candidate FASTA, strand, ORF boundaries and per-candidate alignment results.
- Room 03 Energy & Ion Homeostasis: no causal metabolic edge inferred from genomic alignment; keep expression/functional assays separate.
- Room 04 Organelle & Vesicle Network: no vesicle-cargo claim follows from genomic origin; direct cargo topology assays remain separate.
- Room 05 Organ–Signal Network: MTRNR2L transcript/peptide hypotheses require independent expression and protein evidence; do not merge paralog expression with mtDNA MDP evidence.
- Room 06 Cell Time & Aging: sample-specific NUMTs, ancestry, tissue, age, collection time and assay provenance must be recorded as separate metadata.

## Evidence state

| Gate | State |
|---|---|
| Candidate FASTA available in repository | PRESENT; inherited from prior audit |
| GRCh38.p14 assembly accession identified | VERIFIED AS METADATA |
| GRCh38.p14 full FASTA checksum | NOT RETRIEVED / NOT VERIFIED |
| MTRNR2L1–13 locus coordinates | NCBI-annotated target manifest created |
| MTRNR2L sequence alignment | NOT RUN |
| RHNumtS.2 supplementary data retrieval | NOT CONFIRMED |
| RHNumtS.2 hg18→GRCh38.p14 liftover | NOT RUN |
| Candidate-specific RHNumtS.2 overlap | NOT RUN |
| Whole-assembly alignment | NOT RUN |
| NUMT exclusion | NOT PASSED |
| Genomic origin | U / HOLD |

## Sources

- NCBI GRCh38.p14 assembly: https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001405.40/
- RHNumtS.2 paper and supplementary files: https://pmc.ncbi.nlm.nih.gov/articles/PMC3228558/
- MTRNR2L1: https://www.ncbi.nlm.nih.gov/gene/100462977
- MTRNR2L2: https://www.ncbi.nlm.nih.gov/gene/100462981
- MTRNR2L3: https://www.ncbi.nlm.nih.gov/gene/100462983
- MTRNR2L4: https://www.ncbi.nlm.nih.gov/gene/100463285
- MTRNR2L5: https://www.ncbi.nlm.nih.gov/gene/100463289
- MTRNR2L6: https://www.ncbi.nlm.nih.gov/gene/100463482
- MTRNR2L7: https://www.ncbi.nlm.nih.gov/gene/100288485
- MTRNR2L8: https://www.ncbi.nlm.nih.gov/gene/100463486
- MTRNR2L9: https://www.ncbi.nlm.nih.gov/gene/100463487
- MTRNR2L10: https://www.ncbi.nlm.nih.gov/gene/100463488
- MTRNR2L11: https://www.ncbi.nlm.nih.gov/gene/100463489
- MTRNR2L12: https://www.ncbi.nlm.nih.gov/gene/100463498
- MTRNR2L13: https://www.ncbi.nlm.nih.gov/gene/100463500

---
`UNKNOWN_SOURCE=HOLD`
`USER_PROVIDED!=VERIFIED`
`VERIFY_BEFORE_INTEGRATION`
`ADD_MORE_NEVER_ERASE`
`SIMULATION_ONLY`
