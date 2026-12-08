# Reproducible runbook — MDP vs GRCh38.p14 / RHNumtS.2 / MTRNR2L

## Inputs
- Candidate FASTA: `research/mitochondria-vesicle-cell-time/MDP_ORF_CANDIDATES_NC_012920_1.fasta`
- Assembly: NCBI `GCF_000001405.40` GRCh38.p14 genome package.
- Locus manifest: `research/mitochondria-vesicle-cell-time/MTRNR2L_GRCH38_P14_LOCUS_MANIFEST.json`
- RHNumtS.2 original supplementary workbook plus a versioned hg18-to-GRCh38 chain. The workbook must be preserved unchanged.

## Execution gates
1. Download the exact NCBI assembly package and official `NC_012920.1` FASTA; compute SHA-256 locally and save the command output. Compare candidate extraction to official reference before alignment.
2. Build a nucleotide database from the full assembly FASTA, including alternate/decoy/unplaced records supplied by the chosen package. Record the exact package manifest and sequence accessions.
3. Run short-query nucleotide alignment for every candidate against the whole assembly. Retain all hits and tabular fields: query/subject IDs, identity, alignment length, mismatches, gaps, query/subject start/end, e-value, bit score, query length and subject length.
4. Extract each MTRNR2L locus using the exact accession.version and coordinates in the manifest. Extract strand-aware sequence plus ±1 kb flanks. Compare both orientations; report alignment coverage and identity for every candidate/locus pair.
5. Import the original RHNumtS.2 workbook without editing. Preserve hg18 and rCRS coordinate columns. Lift nuclear intervals to GRCh38.p14 with a named/versioned chain. Record chain version, mapped fraction, split/ambiguous/unmapped intervals and output checksum.
6. Independently intersect each candidate interval with the RHNumtS.2 rCRS coordinates, accounting for strand and circular mtDNA coordinates. Do not treat a failed hg18 liftover as a negative NUMT result.
7. Generate raw TSV/JSON, run metadata, checksums and a concise reviewed report. A missing result is `NOT_RUN`, never zero hits.

## Interpretation rules
- MTRNR2L loci are paralog comparison targets, not proof that the locus encodes a secreted peptide.
- A nuclear alignment hit is a competing genomic template; it does not prove expression.
- No hit in a reference genome/catalogue does not exclude private or individual-specific NUMTs.
- Sample-specific genomic origin requires sample provenance and appropriate read mapping / orthogonal evidence.
- Keep mitochondrial and cytosolic translation models separate; alignment does not settle translation compartment.

## Output paths (create only after actual execution)
- `MDP_GRCh38P14_ALL_HITS.tsv`
- `MDP_MTRNR2L_LOCUS_ALIGNMENT.tsv`
- `MDP_RHNUMTS2_LIFTOVER.tsv`
- `MDP_ALIGNMENT_RUN_METADATA.json`
- `MDP_ALIGNMENT_REVIEW.md`

Do not create empty placeholder outputs or mark any alignment stage complete before execution.
