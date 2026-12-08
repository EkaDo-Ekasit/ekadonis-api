# Research addendum — mitochondrial-derived peptide locus discrepancy

Date: 2026-12-08
Atlas: N001-HUMAN-CELL-TIME-ORGAN-ATLAS
Mode: SIMULATION_ONLY
Version: NO_VERSION
Rule: ADD_MORE_NEVER_ERASE

## Finding

Two public sources returned in this review disagree on the mitochondrial rRNA locus assignments for Humanin and SHLP1–SHLP6.

1. The 2023 *Scientific Reports* paper, “Evidence of natural selection in the mitochondrial-derived peptides humanin and SHLP6,” explicitly places Humanin and SHLP1–SHLP6 within MT-RNR2 (mitochondrial 16S rRNA) and MOTS-c within MT-RNR1 (mitochondrial 12S rRNA).
   - https://www.nature.com/articles/s41598-023-41053-0
   - PubMed: https://pubmed.ncbi.nlm.nih.gov/37644144/

2. The 2025 *American Journal of Physiology-Lung Cellular and Molecular Physiology* review table surfaced in this search lists Humanin and SHLP1–SHLP6 as MT-RNR1, while also listing MOTS-c as MT-RNR1.
   - https://journals.physiology.org/doi/full/10.1152/ajplung.00369.2025

## Current interpretation

- The 2023 paper provides an explicit narrative mapping: Humanin/SHLP1–6 → MT-RNR2; MOTS-c → MT-RNR1.
- The 2025 review table is a conflicting secondary-source annotation.
- The atlas must retain both source statements and keep the conflicting assignment in PENDING / SOURCE_DISCREPANCY status.
- Do not claim the conflict is resolved until primary references cited by the 2025 review and the underlying ORF coordinates are checked against a specified mitochondrial reference sequence and annotation release.

## Next verification steps

- Inspect the 2025 review's cited primary references for Humanin and each SHLP.
- Record exact mitochondrial genome accession/version and coordinates, strand, ORF length and peptide sequence.
- Check overlaps with MT-RNR1 and MT-RNR2 annotations, including the exact sequence convention used by each source.
- Distinguish mitochondrial-encoded ORFs from nuclear mitochondrial DNA segments (NUMTs) in any nuclear-genome crosswalk.
- Update the atlas with an additive reconciliation record only after this audit.

## Evidence boundary

This is a literature-source discrepancy, not evidence that either peptide is clinically effective. The 2023 paper notes that biological importance is not equally established for all MDPs. No nucleotide-level sequence comparison was performed in this update.
