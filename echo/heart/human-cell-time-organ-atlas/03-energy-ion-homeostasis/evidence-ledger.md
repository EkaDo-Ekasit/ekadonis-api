# Evidence ledger — Energy & Ion Homeostasis

Review date: 2026-12-08
Status: focused initial public-source scan, not a systematic review.

## E1 — Biochemistry / oxidative phosphorylation overview

**Source:** NCBI Bookshelf

Foundational reference collection; individual chapter-level citations should be attached when specific mechanisms are asserted.

https://www.ncbi.nlm.nih.gov/books/

## E2 — Biology 2e — Cellular respiration

**Source:** OpenStax

Educational reference for glycolysis, citric acid cycle and oxidative phosphorylation.

https://openstax.org/books/biology-2e/pages/7-introduction

## E3 — Channels, Transporters, and Receptors at Membrane Contact Sites

**Source:** Review (2024)

Reviews ion channels, transporters and calcium signaling at membrane contact sites.

https://journals.sagepub.com/doi/full/10.1177/25152564241305593


## Room-specific limitations

The node map is a conceptual pathway scaffold, not a quantitative flux model. ATP/ADP/AMP, NAD+/NADH, pH, phosphate, membrane potential and ion gradients require compartment, assay, sampling time and cell type. A blood concentration is not a direct readout of intracellular organelle function.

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
