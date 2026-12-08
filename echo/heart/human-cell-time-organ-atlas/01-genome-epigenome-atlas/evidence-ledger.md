# Evidence ledger — Genome & Epigenome Atlas

Review date: 2026-12-08
Status: focused initial public-source scan, not a systematic review.

## E1 — NHGRI overview and ENCODE Portal

**Source:** ENCODE

Public consortium resource for human and mouse functional genomic elements and experimental data.

https://www.genome.gov/Funded-Programs-Projects/ENCODE-Project-ENCyclopedia-Of-DNA-Elements

## E2 — Integrative analysis of 111 reference human epigenomes

**Source:** Roadmap Epigenomics Consortium (2015)

Reference maps include histone marks, DNA accessibility, DNA methylation and RNA expression across primary cells/tissues.

https://www.nature.com/articles/nature14248

## E3 — Homo sapiens mitochondrion complete genome NC_012920.1

**Source:** NCBI RefSeq

Candidate human mtDNA reference sequence; exact feature and coordinate verification remains a separate task.

https://www.ncbi.nlm.nih.gov/nuccore/NC_012920.1


## Room-specific limitations

Do not conflate GRCh38 nuclear coordinates with mitochondrial coordinates. Every coordinate record must state assembly/accession.version, strand, feature, coordinate convention and source. Distinguish mitochondrial loci from nuclear mitochondrial DNA segments (NUMTs). Epigenomic marks are tissue-, cell-state- and assay-specific; presence is not proof of regulatory causality.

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

Status: literature-reported amino-acid sequences and coordinate variants catalogued; direct NC_012920.1 nucleotide extraction/alignment and NUMT exclusion were not performed. Genomic-origin status remains U/HOLD. This is a shared provenance pointer; detailed MDP interpretation belongs to Room 02.
