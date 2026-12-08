# Evidence ledger — Organelle & Vesicle Network

Review date: 2026-12-08
Status: focused initial public-source scan, not a systematic review.

## E1 — MISEV2023: Minimal information for studies of extracellular vesicles

**Source:** Welsh et al. (2024)

Consensus guidance recommends operational EV nomenclature and detailed reporting; use exosome only when endosomal biogenesis is established.

https://pmc.ncbi.nlm.nih.gov/articles/PMC10850029/

## E2 — MISEV2023 resource page

**Source:** International Society for Extracellular Vesicles

Official guidance overview covering nomenclature, preanalytics, separation, characterization and functional studies.

https://www.isev.org/misev

## E3 — Mitochondria-Associated Endoplasmic Reticulum Membranes in Health and Diseases

**Source:** Hong & Guo (2025)

Review describes MAM roles in calcium transfer, lipid metabolism, ER stress, mitochondrial dynamics and mitophagy.

https://onlinelibrary.wiley.com/doi/full/10.1002/mco2.70379

## E4 — Channels, Transporters, and Receptors at Membrane Contact Sites

**Source:** Casas & Dickson (2024)

Review of membrane contact sites and ion transport/signaling.

https://journals.sagepub.com/doi/full/10.1177/25152564241305593


## Room-specific limitations

MAM is a specialized ER–mitochondria contact domain, not a separate organelle. EV is the preferred general term; exosome/ectosome imply biogenesis routes that must be demonstrated. EV cargo and functional claims require source, isolation, purity, controls and characterization.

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
