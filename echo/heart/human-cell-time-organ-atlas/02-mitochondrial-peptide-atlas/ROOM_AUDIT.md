# Room Audit — Mitochondrial Peptide Atlas

**Branch:** n001-room-evidence-20261208  
**Mode:** SIMULATION_ONLY / NO_VERSION / append-only

## External → internal review

- **VERIFIED SOURCE:** Reviews identify Humanin and SHLP1–6 as mitochondrial-derived peptide candidates associated with MT-RNR2, and MOTS-c with MT-RNR1. Source IDs: `SRC-MDP-ENERGY-2020`, `SRC-MDP-ORIGIN-2024`.
- **VERIFIED SOURCE:** NCBI accession `NC_012920.1` is the mitochondrial reference sequence used for coordinate work. Source ID: `SRC-NCBI-MT-REFSEQ`.
- **INTERNAL VERIFIED:** Existing room crosslinks include MT-RNR2/Humanin and related MDP links.
- **HOLD:** Published candidate origins are not enough to validate all ORF coordinates, peptide translation, expression, or function in a specific tissue.
- **HOLD:** NUMT exclusion, strand assignment, overlapping RNA-gene context, and mitochondrial genetic code must be documented per peptide before canonical sequence release.

## Missing layer added

Require each peptide record to carry source accession.version, coordinates, strand, frame, genetic code table, nucleotide sequence, translated sequence, NUMT screen result, evidence class, and independent reviewer. Preserve candidate sequence claims separately from experimentally detected peptides.

## Status

VERIFIED = cited review-level origin statements and existing room files. SYNTHETIC = none. CI_NOT_RUN = no workflow evidence. HOLD = exact coordinate/NUMT validation and biological validation.
