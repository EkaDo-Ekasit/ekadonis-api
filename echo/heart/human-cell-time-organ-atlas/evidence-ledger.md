# Evidence ledger — N001 Human Cell Time Organ Atlas

Review date: 2026-12-08 (Asia/Bangkok)
Mode: SIMULATION_ONLY
Status: preliminary public-source review; not a systematic review.

## EVIDENCE-001 — mitochondrial-derived peptide loci

**SOURCE_VERIFIED within the scope of the cited paper:** A 2023 *Scientific Reports* study describes eight mitochondrial-derived peptides: Humanin, MOTS-c and SHLP1–SHLP6. It places Humanin and SHLP1–SHLP6 in the MT-RNR2 sequence context and MOTS-c in MT-RNR1. It also cautions that biological importance is not equally established across all peptides; conservation signals differ among family members.

Source: https://www.nature.com/articles/s41598-023-41053-0

**Source discrepancy / HOLD:** A 2025 review table returned in this search appears to list Humanin and SHLP1–6 as MT-RNR1-derived. This conflicts with the 2023 *Scientific Reports* paper and the conventional locus mapping recorded above. Do not silently merge the conflicting annotation. Preserve the claim as a source discrepancy pending examination of the review's cited primary references and sequence coordinates.

Source: https://journals.physiology.org/doi/full/10.1152/ajplung.00369.2025

**Additional review context:** A 2024 review describes Humanin, MOTS-c and SHLP1–6 as the eight currently discussed MDPs and summarizes metabolic, neuroprotective and apoptosis-related findings. Review-level synthesis is not proof of clinical efficacy.

Source: https://www.sciencedirect.com/science/article/pii/S0196978123002127

## EVIDENCE-002 — FGF23 / Klotho / phosphate / vitamin D axis

**SOURCE_VERIFIED within review scope:** Bone-derived FGF23 acts with α-Klotho and FGFR signaling in the kidney to regulate phosphate excretion and reduce active vitamin D levels. This axis interacts with PTH, calcium and intestinal mineral absorption. Tissue and disease context matter; circulating FGF23 alone is not a complete measure of organ function.

Source: https://www.nature.com/articles/s41581-022-00665-x

Supporting review: https://pubmed.ncbi.nlm.nih.gov/22298654/

## EVIDENCE-003 — MDP translation and clinical boundary

MDP findings include cell and animal model evidence; the 2023 evolutionary analysis explicitly notes that biological importance is uncertain for several members. Do not translate preclinical effects into human treatment claims or assume that circulating peptide concentration establishes tissue-level activity.

Source: https://pubmed.ncbi.nlm.nih.gov/37644144/

## Data-quality and genomic verification gates

Before asserting exact genomic coordinates or a reference-genome match, record:
- assembly accession and version (for example, GRCh38 with exact patch/release);
- mitochondrial reference sequence accession/version;
- feature coordinates, strand, ORF boundaries and translation convention;
- transcript/feature provenance and primary publication;
- whether the sequence overlaps a canonical rRNA annotation;
- peptide sequence and length as stated by the primary source;
- species and any nuclear mitochondrial DNA segment (NUMT) exclusion strategy.

No nucleotide-level coordinate verification was performed in this update. No genome browser, FASTA alignment or sequence analysis was run. These claims remain PENDING.

## Explicit limits

- Search results are a focused initial scan, not exhaustive systematic coverage.
- A review article is secondary evidence.
- Association is not causation.
- Preclinical is not clinical.
- Biomarker is not organ function.
- Simulation is not biological execution.
- The terms EXOSOMES_QUINN and AMPS_MEANING remain UNKNOWN_HOLD.
