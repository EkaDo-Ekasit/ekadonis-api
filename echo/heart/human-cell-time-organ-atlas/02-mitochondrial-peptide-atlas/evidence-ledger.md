# Evidence ledger — Mitochondrial Peptide Atlas

Review date: 2026-12-08
Status: focused initial public-source scan, not a systematic review.

## E1 — MDPs: Antidiabetic functions and evolutionary perspectives

**Source:** Kal et al. (2024)

Review places MOTS-c in MT-RNR1 and Humanin/SHLP1-6 in MT-RNR2; discusses mitochondrial-specific codon interpretation.

https://pmc.ncbi.nlm.nih.gov/articles/PMC10838678/

## E2 — Mitochondria-derived peptides in healthy ageing and therapy of age-related diseases

**Source:** PubMed

Review describes eight MDPs and the same broad locus mapping.

https://pubmed.ncbi.nlm.nih.gov/37437978/

## E3 — Small peptides: could they have a big role in metabolism and the response to exercise?

**Source:** Physiological Society review

Provides a table with rCRS NC_012920 coordinates and accession mappings; use as secondary reference pending primary-sequence audit.

https://physoc.onlinelibrary.wiley.com/doi/full/10.1113/JP283214


## Room-specific limitations

Do not equate a short ORF within an rRNA annotation with a conventional nuclear protein-coding gene. Mitochondrial genetic code differs from nuclear code. Coordinates and sequence must be checked against NC_012920.1 and primary references. Preclinical findings are not clinical efficacy. Preserve any conflicting source annotation as a discrepancy, not as a silent correction.

## Required next audit
- Retrieve the full source and verify the exact claim and cited primary references.
- Record species, tissue/cell type, assay, sample timing and limitations.
- Prefer primary data for mechanistic or sequence-level claims.
- Keep conflicting annotations as additive discrepancy records.
- Do not infer clinical utility, diagnosis or causality from review-level associations.


## Global primary evidence audit

Shared audit: [PRIMARY_EVIDENCE_AUDIT.json](../PRIMARY_EVIDENCE_AUDIT.json). This room participates in the six-room registry. Grades are node/relationship-specific; no global promotion is implied. `U` remains for unaudited claims; `C` denotes consensus/review guidance only; `B` denotes direct primary experimental/genetic evidence with model limits. `SIMULATION_ONLY`; no clinical or biological execution claims.


## Cross-room MDP genomic-origin audit pointer
[MDP_ORF_NUMT_COORDINATE_AUDIT.json](../MDP_ORF_NUMT_COORDINATE_AUDIT.json)

Status: strand-aware NC_012920.1 candidate interval extraction and translation matching were completed in silico; NUMT exclusion was not run. Genomic-origin status remains U/HOLD. This is a shared provenance pointer; detailed MDP interpretation belongs to Room 02.

Selected intervals reproduce the reported peptide sequences under the standard code; Humanin also has a 21-aa vertebrate-mitochondrial-code form. The sequence input was a public GenBank flatfile mirror carrying the NC_012920.1 header; byte-for-byte comparison with a direct NCBI download was not performed. Genomic-origin status remains U/HOLD until NUMT exclusion and sample-source provenance are assessed.
