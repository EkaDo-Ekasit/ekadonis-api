# Human–Mitochondria–Organ–Cell-Time Research Atlas
Date: 2026-12-08
Mode: SIMULATION_ONLY
Version: NO_VERSION
Rule: ADD_MORE_NEVER_ERASE
Branch: n001-bridge-live

## Purpose
A research index connecting mitochondrial-derived peptide candidates, human genome, metabolism, organelles, extracellular vesicles, organ systems, endocrine/immune signals and cell-time metadata across all six N001 rooms. The map is a literature-indexing architecture, not a validated unified biological pathway.

## MDP origin map
| Candidate | Reported mtDNA region | Evidence note |
|---|---|---|
| Humanin | MT-RNR2 (16S rRNA) | Literature-supported candidate sORF; translation and sample-specific origin are separate questions |
| SHLP1–6 | MT-RNR2 (16S rRNA) | Reported candidate sORFs; evidence strength differs by peptide |
| MOTS-c | MT-RNR1 (12S rRNA) | Literature-supported candidate sORF |

A 2024 review lists the peptide candidates and mitochondrial-code context. Comparative work reports stronger conservation evidence for Humanin and SHLP6 than for several other SHLPs. This prevents treating all eight candidates as equally validated. Sources: [2024 MDP review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10838678/), [2023 conservation study](https://www.nature.com/articles/s41598-023-41053-0), [NCBI MT-RNR2 record](https://www.ncbi.nlm.nih.gov/gene/4550).

**Important distinction:** a candidate ORF inside an rRNA locus does not alone prove endogenous translation, tissue-specific expression, circulating peptide, exosome loading, biological function or the genomic origin of a measured sequence. NUMT/MTRNR2L screening remains a separate, currently uncompleted evidence gate.

## System map by room

### Room 01 — Genome & Epigenome Atlas
- Human nuclear genome and mitochondrial reference sequence (NC_012920.1)
- MT-RNR1 / MT-RNR2 candidate regions; short ORFs and mitochondrial genetic code
- NUMT screening, RHNumtS.2 hg18 source, GRCh38.p14 liftover and MTRNR2L1–13 paralog comparison
- Epigenetic context: DNA methylation, histone modifications, chromatin accessibility and cell-type specificity
- Bird comparison stays behind a species firewall; do not mix avian and human evidence.

### Room 02 — Mitochondrial Peptide Atlas
- Humanin and SHLP1–6 → MT-RNR2
- MOTS-c → MT-RNR1
- Peptide sequence, translation model, assay type, tissue, sample collection time and species must be recorded independently.
- Evidence is peptide-specific; Humanin/SHLP6 conservation signals are stronger than several other SHLPs.

### Room 03 — Energy & Ion Homeostasis
- Glucose, oxygen, glycolysis, TCA cycle, electron transport and oxidative phosphorylation
- NAD+ / NADH, ATP / ADP / AMP, proton gradient (H+), phosphate, Ca2+ and Na+/K+ ATPase
- Treat measured concentration, flux, compartment and timepoint as different data types. Do not infer ATP production directly from MDP annotation.

### Room 04 — Organelle & Vesicle Network
- Mitochondria ↔ ER contact sites / MAM (MERC), calcium and lipid exchange, redox signaling
- Golgi, vesicle, endosome, multivesicular body, lysosome, extracellular vesicles and exosomes
- General MAM literature supports inter-organelle communication; it does not establish MDP cargo transport.
- Exosome is a biogenesis-defined EV subtype. Generic EV isolation or size alone does not establish exosome identity. See [MISEV2023 consensus](https://www.isev.org/misev).

### Room 05 — Organ–Signal Network
- Organs/tissues: liver, kidney, heart, gut, hippocampus, retina, auditory system, adrenal gland and umbilical cord
- Signals/markers: Klotho, FGF23, phosphate, vitamin D, serotonin, growth hormone, FT3, IGF1, IFN-alpha, hsCRP, CBC and PRP
- Klotho–FGF23–kidney–phosphate–vitamin D forms an established endocrine/renal/bone research axis; directions and tissue source must be annotated precisely. [NCBI Bookshelf reference](https://www.ncbi.nlm.nih.gov/books/NBK279023/)
- Retina has a public human single-cell / chromatin atlas resource: [NCBI BioProject PRJNA1104225](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1104225). Broader organ atlas discovery starts at the [Human Cell Atlas portal](https://data.humancellatlas.org/).

### Room 06 — Cell Time & Aging Atlas
- Developmental, circadian, metabolic, immune, repair and aging time
- Record timestamp, timezone, zeitgeber/circadian phase, feeding state, exercise/stress context, tissue, cell type and age.
- Umbilical cord data require fetal/maternal/cord-blood provenance separation.
- Do not infer circadian oscillation from a single timepoint or exercise-associated change.

## Original terms preserved / normalization holds
- `Gogi complex` → normalized provisionally to `GOLGI_COMPLEX`; original spelling retained.
- `Ratina-eye` → `RETINA`; `Auditury` → `AUDITORY_SYSTEM`; `Na+-k+plum` → provisional `NA_K_ATPASE`.
- `AMPs` is ambiguous: adenosine monophosphate (AMP) vs antimicrobial peptides (AMPs). HOLD.
- `Exosomes Quinn`: preserve original phrase; `Exosomes` maps provisionally to EXOSOME; `Quinn` remains UNKNOWN_HOLD.
- `Function`, `PRP`, and `Bird` require additional meaning/species/context before evidence integration.

## External evidence anchors
1. [Mitochondrial-derived peptides: Antidiabetic functions and evolutionary perspectives (2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10838678/)
2. [Evidence of natural selection in Humanin and SHLP6 (2023)](https://www.nature.com/articles/s41598-023-41053-0)
3. [NCBI MT-RNR2 gene record](https://www.ncbi.nlm.nih.gov/gene/4550)
4. [Human Cell Atlas Data Portal](https://data.humancellatlas.org/)
5. [Human retina single-cell atlas, PRJNA1104225](https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1104225)
6. [NCBI Bookshelf: Calcium and Phosphate Homeostasis](https://www.ncbi.nlm.nih.gov/books/NBK279023/)
7. [Mitochondria-associated membranes review (2025)](https://febs.onlinelibrary.wiley.com/doi/full/10.1002/2211-5463.70121)
8. [Mitochondria inter-organellar cross-talk review (2026)](https://pmc.ncbi.nlm.nih.gov/articles/PMC13319017/)

## Evidence state
- MDP gene-region assignments: SUPPORTED_BY_REVIEW / PRIMARY LITERATURE; not proof of all downstream biology.
- Tissue/organ atlas links: SOURCE DISCOVERY INDEXED; dataset-level review still required.
- MAM / organelle cross-talk: SUPPORTED_GENERAL_MECHANISM; not a specific MDP cargo route.
- NUMT exclusion: NOT_PASSED.
- MDP sequence alignment against full GRCh38.p14, RHNumtS.2 and MTRNR2L1–13: NOT_RUN.
- Sample-specific genomic origin: U/HOLD.
- Clinical efficacy or treatment claims: NOT_ESTABLISHED_BY_THIS_ATLAS.

## Plugin boundary
Use GitHub for repository and issue-board persistence; Data for structured dataset analysis when source tables are available. Gmail/Outlook/Slack/Calendar are not automatically mined because private account content is not necessary to establish these biological facts. Binance, Skyscanner and Flight Network are unrelated to this biology research task. Spotify is not available in the current connector catalog; Supabase and Vercel remain scaffold-only without connected projects.

## Preservation rules
`USER_PROVIDED != VERIFIED`
`UNKNOWN_SOURCE = HOLD`
`ADD_MORE_NEVER_ERASE`
`SIMULATION_ONLY`
Original terms remain preserved; normalized records are derivatives. Cross-links are structural or literature-context links, not proof of causality.
