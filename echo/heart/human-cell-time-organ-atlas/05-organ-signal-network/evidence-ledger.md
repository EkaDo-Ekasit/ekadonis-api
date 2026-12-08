# Evidence ledger — Organ–Signal Network

Review date: 2026-12-08. Focused public-source scan, not systematic review.

## E1 — FGF23 and phosphate homeostasis
Agoro & White (2023), *Regulation of FGF23 production and phosphate metabolism by bone–kidney interactions*. Bone-derived FGF23 acts through FGFR/α-Klotho in kidney to promote phosphaturia and reduce circulating active vitamin D.
https://www.nature.com/articles/s41581-022-00665-x

## E2 — Cardiorenal signaling
Edmonston et al. (2024), *FGF23 and klotho at the intersection of kidney and cardiovascular disease*. Reviews mineral homeostasis and cardiovascular-kidney interactions; soluble Klotho may act as a circulating co-receptor in some tissues.
https://www.nature.com/articles/s41569-023-00903-0

## E3 — Mitochondrial peptide systemic signaling (review-level)
Kal et al. (2024), *Mitochondrial-derived peptides: Antidiabetic functions and evolutionary perspectives*. Summarizes proposed metabolic and systemic MDP roles; this is not proof of clinical efficacy.
https://pmc.ncbi.nlm.nih.gov/articles/PMC10838678/

## Limitations
Clarify PRP, HS_CRP and FT3 before expansion. hs-CRP and CBC are laboratory biomarkers, not organ function. Clarify tissue/source/compartment for serotonin. Record species, tissue, assay, sample time and evidence grade for every organ-signal edge. No individual diagnosis or treatment inference.


## Global primary evidence audit

Shared audit: [PRIMARY_EVIDENCE_AUDIT.json](../PRIMARY_EVIDENCE_AUDIT.json). This room participates in the six-room registry. Grades are node/relationship-specific; no global promotion is implied. `U` remains for unaudited claims; `C` denotes consensus/review guidance only; `B` denotes direct primary experimental/genetic evidence with model limits. `SIMULATION_ONLY`; no clinical or biological execution claims.


## Cross-room MDP genomic-origin audit pointer
[MDP_ORF_NUMT_COORDINATE_AUDIT.json](../MDP_ORF_NUMT_COORDINATE_AUDIT.json)

Status: strand-aware NC_012920.1 candidate interval extraction and translation matching were completed in silico; NUMT exclusion was not run. Genomic-origin status remains U/HOLD. This is a shared provenance pointer; detailed MDP interpretation belongs to Room 02.

Selected intervals reproduce the reported peptide sequences under the standard code; Humanin also has a 21-aa vertebrate-mitochondrial-code form. The sequence input was a public GenBank flatfile mirror carrying the NC_012920.1 header; byte-for-byte comparison with a direct NCBI download was not performed. Genomic-origin status remains U/HOLD until NUMT exclusion and sample-source provenance are assessed.
