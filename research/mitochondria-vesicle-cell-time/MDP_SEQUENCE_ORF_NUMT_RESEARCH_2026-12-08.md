# N001 — MDP sequence, ORF, coordinate and NUMT audit

- Project: NEBULA N-001
- Branch: `n001-bridge-live` (never write to `main`)
- Mode: `SIMULATION_ONLY`
- Version: `NO_VERSION`
- Preservation: `ADD_MORE_NEVER_ERASE`
- Reference: Homo sapiens mitochondrion, RefSeq `NC_012920.1` (rCRS; 16,569 bp)
- Coordinates: 1-based, closed intervals; negative-strand candidates are reverse-complemented to coding orientation before translation.

## Result summary

The selected candidate intervals in the existing atlas audit were extracted from a public GenBank flatfile mirror declaring accession.version NC_012920.1 and translated under standard code (NCBI table 1) and vertebrate mitochondrial code (table 2). The reference mirror header was checked; a byte-for-byte checksum comparison against a direct NCBI download was not performed.

| Candidate | Parent rRNA | Selected interval | Strand | Coding length | Standard-code peptide |
|---|---|---:|:---:|---:|---|
| Humanin | MT-RNR2 | 2633–2707 | + | 75 nt | MAPRGFSCLLLLTSEIDLPVKRRA |
| Humanin short form | MT-RNR2 | 2633–2698 | + | 66 nt | MAPRGFSCLLLLTSEIDLPVK |
| MOTS-c | MT-RNR1 | 1343–1393 | + | 51 nt | MRWQEMGYIFYPRKLR |
| SHLP1 | MT-RNR2 | 2485–2559 | − | 75 nt | MCHWAGGASNTGDARGDVFGKQAG |
| SHLP2 | MT-RNR2 | 2088–2168 | − | 81 nt | MGVKFFTLSTRFFPSVQRAVPLWTNS |
| SHLP3 | MT-RNR2 | 1703–1819 | − | 117 nt | MLGYNFSSFPCGTISIAPGFNFYRLYFIWVNGLAKVVW |
| SHLP4 | MT-RNR2 | 2442–2522 | − | 81 nt | MLEVMFLVNRRGKICRVPFTFFNLSL |
| SHLP5 | MT-RNR2 | 2780–2854 | − | 75 nt | MYCSEVGFCSEVAPTEIFNAGLVV |
| SHLP6 | MT-RNR2 | 2990–3052 | + | 63 nt | MLDQDIPMVQPLLKVRLFND |

The complete coding-oriented nucleotide sequences and both translation outputs are stored in `MDP_ORF_NUMT_COORDINATE_AUDIT.json` under `sequence_extraction.candidate_results` and mirrored in the atlas node records.

## Translation-code gate

NCBI table 2 differs from the standard code at relevant codons: ATA=Met, TGA=Trp, and AGA/AGG=stop. In the selected intervals, table 2 produces internal stops or altered amino acids for MOTS-c and SHLP1–4; Humanin has a 21-aa table-2 form distinct from the 24-aa standard-code form. SHLP5 and SHLP6 happen to translate identically under both tables in the selected intervals.

This is not a reason to discard the published peptide candidates. The literature commonly models these MDP sORFs using the standard code and discusses cytosolic translation of exported mitochondrial transcripts; mitochondrial-matrix translation is a distinct alternative that must not be silently assumed. Translation location and initiation evidence remain candidate-specific research questions. A DNA interval inside mtDNA does not, by itself, establish which ribosome translated a peptide.

## Coordinate disagreements preserved

Published coordinate sets differ by several bases for several SHLPs. The selected intervals above are the intervals in the existing reference-mirror extraction that reproduce the reported peptide under the standard-code model (and the alternate short Humanin model). Conflicting literature/computational intervals remain preserved in the JSON audit rather than overwritten or averaged.

## NUMT exclusion — NOT RUN

No GRCh38.p14 primary/alternate/decoy assembly alignment, RHNumtS.2 comparison, MTRNR2L paralog comparison, population-specific NUMT analysis, or sample-level NUMT-aware read mapping was performed in this update.

Known confounders include nuclear mitochondrial DNA segments (NUMTs) and nuclear humanin-like paralogs MTRNR2L1–MTRNR2L13. A reference mtDNA interval match is not sufficient to attribute a measured transcript or peptide in a biological sample uniquely to mtDNA. Absence from a reference NUMT catalogue would not exclude private or individual-specific insertions.

Required next gates:
1. Fetch the official NCBI NC_012920.1 GenBank/FASTA directly and compare sequence checksum with the mirror.
2. Re-extract all intervals from the checksum-verified sequence and independently reproduce the translation output.
3. Align each candidate nucleotide sequence against GRCh38.p14 primary, alternate and decoy contigs; report identity, coverage, orientation, locus and flanking context.
4. Compare against RHNumtS.2 and MTRNR2L1–MTRNR2L13 separately.
5. For sample-level claims, require sample provenance plus NUMT-aware read mapping and/or orthogonal mitochondrial enrichment/long-read evidence.

## Evidence decision

- Prior evidence grade B is retained only for the previously cited primary-study domains; it is not a grade for NUMT exclusion.
- Coordinate validation: B, in-silico reference-mirror interval/translation match, with checksum caveat.
- NUMT exclusion: U / NOT RUN.
- Genomic origin: U / HOLD.
- Wet-lab execution: NOT PERFORMED.
- Clinical validation: NOT ESTABLISHED.
- Do not promote genomic-origin claims until the gates above are documented.

## Cross-room routing

- Room 01 Genome & Epigenome: mtDNA reference intervals and nuclear NUMT/MTRNR2L confounding.
- Room 02 Mitochondrial Peptide Atlas: candidate sequences, ORFs, strands and translation alternatives.
- Room 03 Energy & Ion Homeostasis: metabolic signaling is a research association, not a direct causal edge.
- Room 04 Organelle & Vesicle Network: peptide-as-vesicle-cargo requires direct cargo assay; not inferred from MDP biology.
- Room 05 Organ–Signal Network: receptor/signaling effects remain peptide- and model-specific.
- Room 06 Cell Time & Aging: preserve sample collection, circadian, feeding and age metadata as separate axes; no universal MDP circadian rhythm is asserted.

## Sources

- NCBI RefSeq NC_012920.1: https://www.ncbi.nlm.nih.gov/nuccore/NC_012920.1/
- NCBI genetic codes / table 2: https://www.ncbi.nlm.nih.gov/Taxonomy/Utils/wprintgc.cgi?chapter=tgencodes
- Kim et al. 2020, MDPs in energy metabolism: https://pmc.ncbi.nlm.nih.gov/articles/PMC7750512/
- MDP antidiabetic functions/evolutionary perspectives (2024): https://pmc.ncbi.nlm.nih.gov/articles/PMC10838678/
- Humanin and SHLP6 natural selection study (2023): https://pmc.ncbi.nlm.nih.gov/articles/PMC10465549/
- RHNumtS.2 reference human NUMT catalogue: https://pmc.ncbi.nlm.nih.gov/articles/PMC3228558/
- Nuclear-embedded mitochondrial DNA in 66,083 human genomes (2022): https://pmc.ncbi.nlm.nih.gov/articles/PMC9630118/
- The Mighty NUMT review (2023): https://pmc.ncbi.nlm.nih.gov/articles/PMC10216076/
- MOTS-c primary study (2015): https://pmc.ncbi.nlm.nih.gov/articles/PMC4350682/
- SHLP primary study (2016): https://pmc.ncbi.nlm.nih.gov/articles/PMC4925829/

---
UNKNOWN_SOURCE=HOLD
USER_PROVIDED!=VERIFIED
VERIFY_BEFORE_INTEGRATION
ADD_MORE_NEVER_ERASE
SIMULATION_ONLY
