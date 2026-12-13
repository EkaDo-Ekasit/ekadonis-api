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


## Append-only research cycle 02 — six-room re-audit (2026-12-08)

### New external evidence anchors
- [Mitochondrial calcium signalling review (2025)](https://www.nature.com/articles/s41580-024-00820-1): mitochondria participate in local and global Ca2+ signaling through uptake and release; Ca2+ signals regulate metabolism, vesicle fusion and contraction. This is general cell biology, not evidence that MDPs directly control Ca2+.
- [Mitochondria–lysosome crosstalk review (17 Nov 2026)](https://link.springer.com/article/10.1038/s44321-026-00556-9): reviews contact sites, signaling and selective vesicular trafficking. It does not demonstrate Humanin/SHLP/MOTS-c cargo transfer.
- [MDP review (2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10838678/) and [conservation analysis (2023)](https://www.nature.com/articles/s41598-023-41053-0) remain the anchors for locus mapping and peptide-specific evolutionary evidence.

### Six-room append-only review
1. **Room 01 — Genome & Epigenome:** keep mtDNA, nuclear genome, NUMTs and MTRNR2L paralogs as separate sequence-origin hypotheses. No sample-specific NUMT exclusion has passed.
2. **Room 02 — Mitochondrial Peptides:** Humanin/SHLP1–6 → MT-RNR2; MOTS-c → MT-RNR1. Translation, tissue expression, peptide detection and genomic origin remain separate evidence gates.
3. **Room 03 — Energy & Ions:** glucose, O2, NAD+/NADH, ATP/ADP/AMP, phosphate, H+, Na+/K+-ATPase and Ca2+ require compartment, assay, units, flux/concentration distinction and timestamp.
4. **Room 04 — Organelle & Vesicles:** extend the network to lysosome contact/signaling and selective vesicular trafficking. MAM/MERC and mitochondria–lysosome crosstalk are general mechanisms, not proof of MDP loading into EVs/exosomes.
5. **Room 05 — Organ & Signals:** retain liver, kidney, heart, gut, hippocampus, retina, auditory system, adrenal gland, placenta and umbilical cord as distinct tissue contexts. Placenta, fetal/maternal sides and cord blood must not be conflated.
6. **Room 06 — Cell Time & Aging:** capture gestational/developmental age, circadian phase, feeding/exercise/stress, collection timestamp/timezone, tissue and cell type; one timepoint cannot establish a rhythm.

### Preserved ambiguity / holds
- AMPs: AMP (adenosine monophosphate) vs antimicrobial peptides — HOLD.
- Exosomes Quinn: preserve exact phrase; Quinn remains unresolved.
- PRP, Function, Na+-k+plum, bird species and Auditury anatomical subregion — HOLD pending clarification.
- Original terms remain unchanged in the source record; normalized labels are derivatives only.

### Gate status at this cycle
- Full MDP alignment vs complete GRCh38.p14, RHNumtS.2 and MTRNR2L1–13: **NOT_RUN**.
- RHNumtS.2 original hg18 workbook and complete GRCh38.p14 package: **DOWNLOAD_PENDING** (latest artifact query for workflow run 48090425531 returned zero artifacts).
- Liftover: **NOT_RUN**; NUMT exclusion: **NOT_PASSED**; sample-specific genomic origin: **U/HOLD**.
- No clinical efficacy, diagnostic use or treatment conclusion is established by this atlas.

### Plugin boundary
GitHub repository and Issue #9 are used for persistence; public web research supplies evidence anchors. Private Gmail, Outlook, Slack, Calendar, Binance, travel and music account data were not accessed because they are not needed for this biology index. No messages, bookings, trades or playlists were created. No Data analysis was run because no structured assay dataset was supplied/connected. Supabase/Vercel are not treated as connected projects.


## Append-only research cycle 02 — six-room re-audit (2026-12-08)

### New evidence anchors
- [Mitochondrial calcium signalling review (2025)](https://www.nature.com/articles/s41580-024-00820-1): mitochondrial Ca2+ uptake/release participates in local and global calcium signals; this is general cell biology, not evidence that MDPs directly control Ca2+.
- [Mitochondria–lysosome crosstalk review (17 Nov 2026)](https://link.springer.com/article/10.1038/s44321-026-00556-9): reviews contact sites, signaling and selective vesicular trafficking; it does not demonstrate MDP cargo transfer.
- [MDP review (2024)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10838678/) and [conservation analysis (2023)](https://www.nature.com/articles/s41598-023-41053-0) remain the anchors for locus mapping and peptide-specific evolutionary evidence.

### Six-room review
1. **Room 01 — Genome & Epigenome:** keep mtDNA, nuclear genome, NUMTs and MTRNR2L paralogs as separate sequence-origin hypotheses; no sample-specific NUMT exclusion has passed.
2. **Room 02 — Mitochondrial Peptides:** Humanin/SHLP1–6 → MT-RNR2; MOTS-c → MT-RNR1. Translation, tissue expression, peptide detection and genomic origin remain separate gates.
3. **Room 03 — Energy & Ions:** glucose, O2, NAD+/NADH, ATP/ADP/AMP, phosphate, H+, Na+/K+-ATPase and Ca2+ require compartment, assay, units, flux/concentration distinction and timestamp.
4. **Room 04 — Organelle & Vesicles:** add lysosome contact/signaling and selective vesicular trafficking; general MAM/MERC and mitochondria–lysosome crosstalk do not prove MDP loading into EVs/exosomes.
5. **Room 05 — Organ & Signals:** retain liver, kidney, heart, gut, hippocampus, retina, auditory system, adrenal gland, placenta and umbilical cord as distinct tissue contexts. Do not conflate placenta, fetal/maternal sides and cord blood.
6. **Room 06 — Cell Time & Aging:** capture gestational/developmental age, circadian phase, feeding/exercise/stress, collection timestamp/timezone, tissue and cell type; one timepoint cannot establish a rhythm.

### Preserved ambiguity / holds
AMPs (adenosine monophosphate vs antimicrobial peptides), Exosomes Quinn (Quinn unresolved), PRP, Function, Na+-k+plum, bird species and Auditury anatomical subregion remain HOLD. Original terms remain intact; normalized labels are derivatives only.

### Gate status
Full MDP alignment NOT_RUN; RHNumtS.2 original hg18 workbook and complete GRCh38.p14 package DOWNLOAD_PENDING; liftover NOT_RUN; NUMT exclusion NOT_PASSED; sample-specific genomic origin U/HOLD. Latest artifact query for workflow run 48090425531 returned zero artifacts. No clinical efficacy, diagnostic use or treatment conclusion is established by this atlas.


## Append-only module: Amino Acid Biosynthesis

The dedicated module is [AMINO_ACID_BIOSYNTHESIS_ATLAS_2026-12-08.md](AMINO_ACID_BIOSYNTHESIS_ATLAS_2026-12-08.md), with a machine-readable companion JSON. Human essential amino acids (nine) are diet-dependent; endogenous pathways make selected nonessential amino acids from glycolysis/TCA intermediates and nitrogen donors. Plant/microbial shikimate, branched-chain and aspartate-family pathways are kept behind the species firewall. Amino-acid substrate supply for MDP translation is distinct from MDP translation itself. No sample-specific metabolomics or isotope-tracing flux data were supplied, so flux/activity remains unmeasured.


## Append-only module: CO2 × Water Oxidation × O2 Evolution

See [CO2_WATER_O2_PHOTOSYNTHESIS_ATLAS_2026-12-08.md](CO2_WATER_O2_PHOTOSYNTHESIS_ATLAS_2026-12-08.md) and its machine-readable JSON. Core correction: oxygenic photosynthesis releases O2 from water oxidation at PSII; CO2 is fixed by the Calvin–Benson cycle. These are distinct but energy-coupled reaction modules. This is a plant/algae/cyanobacteria branch, not a human-cell pathway.


## Append-only module: IGF-1 Growth-Factor System (2026-12-09)

See [N001 IGF-1 System](../igf1/README_IGF1_SYSTEM.md) and [machine-readable IGF-1 model](../igf1/IGF1_SYSTEM.json). The module distinguishes the nuclear IGF1 gene, IGF-1 peptide, GH-driven hepatic and local tissue production, IGFBP/ALS transport, IGF1R, and the PI3K-AKT-mTOR and RAS-MAPK branches. IGF-1 is not an MDP and is not assigned to MT-RNR1/MT-RNR2. Six room crosslinks are appended; room links are literature-context relationships, not proof of sample-specific activity or causality. Serum interpretation remains assay- and age-reference-dependent; no enhancement dosing, treatment, or clinical advice is included.

## Append-only module: Free Triiodothyronine (fT3) System (2026-12-09)

See [N001 fT3 System](../ft3/README_FT3_SYSTEM.md) and [machine-readable fT3 model](../ft3/FT3_SYSTEM.json). The module distinguishes unbound fT3 from total T3, T4, FT4 and inactive reverse T3; maps HPT-axis regulation, DIO1/DIO2 T4-to-T3 conversion, DIO3 inactivation, TBG/transthyretin/albumin binding, MCT8/MCT10/OATP1C1 transport and THRA/THRB receptor action. It explicitly records the limitations and method dependence of fT3 assays, the selective role of T3 testing, and the need for assay/platform-specific interpretation. Six room crosslinks are appended. fT3 is not an MDP; no mitochondrial encoding, exosome cargo, patient-specific hormone status or clinical diagnosis is inferred.


## Append-only module: C-reactive Protein (CRP) System (2026-12-09)

See [N001 CRP System](../crp/README_CRP_SYSTEM.md) and [machine-readable CRP model](../crp/CRP_SYSTEM.json). The module distinguishes the nuclear CRP gene, circulating pentameric CRP, tissue-associated conformational forms, conventional CRP and hsCRP assay contexts. It maps IL-6-dominant hepatocyte acute-phase synthesis, IL-1β/TNF co-signaling, ligand recognition, complement interaction, time-dependent kinetics and laboratory assay limitations. Six room crosslinks are appended. CRP is not an MDP; no mitochondrial encoding, exosome cargo, patient-specific diagnosis or treatment is inferred.


## Append-only module: CK-MB System (2026-12-09)

See [N001 CK-MB System](../ckmb/README_CKMB_SYSTEM.md) and [machine-readable model](../ckmb/CKMB_SYSTEM.json). The module distinguishes CK-MB M+B heterodimer from CKM/CKB genes, maps phosphocreatine–ATP energy buffering, CK-MB mass versus activity assays, assay interference and noncardiac confounders, and adds six room cross-links. Cardiac troponin is preferred for myocardial injury/MI assessment; CK-MB alone is not diagnostic. SIMULATION_ONLY; no patient-specific diagnosis or clinical validation.

## Append-only module: Cardiac Troponin I (cTnI / hs-cTnI) System (2026-12-09)

See [N001 Troponin I System](../troponini/README_TROPONINI_SYSTEM.md) and [machine-readable model](../troponini/TROPONINI_SYSTEM.json). The module maps nuclear TNNI3 (NCBI Gene 7137; 19q13.42), cardiac troponin complex and calcium-regulated thin-filament function, conventional versus high-sensitivity cTnI assays, assay-specific 99th percentile URLs and serial deltas, myocardial injury versus MI, non-ACS causes and macrotroponin/heterophile/analytical interference. Six room cross-links are appended. cTnI is not an MDP; no mitochondrial origin, EV/exosome cargo or sample-specific causality is inferred. SIMULATION_ONLY; no patient-specific diagnosis, treatment or clinical validation.


## Append-only module: HOMA-IR + HbA1c Integrated Metabolic Assessment (2026-12-09)

See [HOMA-IR + HbA1c System](../homair_hba1c/README_HOMAIR_HBA1C_SYSTEM.md) and [machine-readable model](../homair_hba1c/HOMAIR_HBA1C_SYSTEM.json). User wording "HomoIR HbA1C" is preserved as provenance and normalized to likely intended HOMA-IR + HbA1c. HOMA1-IR uses fasting insulin × fasting glucose / 22.5 (mmol/L) or /405 (mg/dL); HOMA2 is a separate nonlinear computer model. No universal HOMA-IR cutoff is asserted. HbA1c captures weighted glycemic exposure over ~2–3 months and requires NGSP/DCCT traceability; method-specific hemoglobin-variant interference and altered RBC turnover are recorded. Six-room links appended. SIMULATION_ONLY; no patient-specific diagnosis or clinical validation.


## Append-only module: standalone HOMA-IR (2026-12-09)

See [HOMA-IR Research System](../homair/README_HOMAIR_SYSTEM.md) and [machine-readable model](../homair/HOMAIR_SYSTEM.json). HOMA-IR is a basal fasting glucose–insulin surrogate index, not a hormone/receptor or diabetes diagnostic criterion. HOMA1 formulas use FPI × FPG / 22.5 (mmol/L) or /405 (mg/dL); HOMA2 is a separate nonlinear computer model. Oxford documentation states there is no absolute universal HOMA index value. Insulin assay inter-method variability and input provenance are explicit. Six-room links appended; canonical nodes reused from the combined HOMA-IR + HbA1c module. SIMULATION_ONLY; not clinically validated.


## Homocysteine / methionine-cycle module (2026-12-09)
- Total homocysteine (tHcy) is a circulating biomarker of methionine-cycle status, not a hormone or mitochondrial-derived peptide.
- Remethylation uses 5-MTHF and B12-dependent MTR; MTHFR generates 5-MTHF and MTRR supports MTR cofactor regeneration. Transsulfuration begins with CBS and is B6-dependent; B2 is relevant to MTHFR cofactor biology.
- Interpret tHcy with folate, B12, B6, renal function, age, smoking, thyroid, medications and clinical context; MMA can help evaluate B12-related functional deficiency.
- The 2026 remethylation guideline recommends plasma centrifugation within one hour and storage at +4°C or frozen until analysis; follow the performing laboratory's validated specimen instructions.
- No universal tHcy cutoff; do not infer cardiovascular causality or event prevention from lowering tHcy in unselected populations.
- Six-room cross-links and source provenance: `research/homocysteine/HOMOCYSTEINE_SYSTEM.json` and `echo/heart/human-cell-time-organ-atlas/**/HOMOCYSTEINE_CROSSLINKS_20261209.json`.
- Sources: [2026 remethylation guideline](https://doi.org/10.1002/jimd.70177), [2025 cardiovascular review](https://pmc.ncbi.nlm.nih.gov/articles/PMC12564181/), [Mayo HCYSP catalog](https://www.mayocliniclabs.com/test-catalog/overview/80379), [2024 B12 biomarker review](https://journals.sagepub.com/doi/10.1177/00045632241292432), [2022 homocystinuria review](https://jcp.bmj.com/content/75/11/744.full.pdf).


## Phosphate Homeostasis System — 2026-12-09

- Module: `research/phosphate/PHOSPHATE_SYSTEM.json` and `research/phosphate/README_PHOSPHATE_SYSTEM.md`.
- Six-room cross-links: `PHOSPHATE_CROSSLINKS_20261209.json` in rooms 01–06.
- Append-only registry update: 21 new nodes, 27 new relationships and 9 new source records. Existing node, relationship and source IDs are preserved.
- Reuses existing atlas nodes for `PHOSPHATE`, `PHOSPHATE_BALANCE`, `FGF23`, `KLOTHO`, `VITAMIN_D`, `KIDNEY`, `GUT`, `BONE_OSTEOCYTE`, `ATP` and `ADP`; no duplicate canonical nodes were created.
- Core physiology: intestinal NaPi-IIb/SLC34A2 uptake; renal proximal-tubule NaPi-IIa/SLC34A1 and NaPi-IIc/SLC34A3 handling; PTH–FGF23–Klotho–calcitriol feedback; bone mineral exchange; intracellular PiT1/PiT2; mitochondrial SLC25A3 phosphate import for oxidative phosphorylation.
- Laboratory boundary: serum phosphate is a time-sensitive compartmental concentration, not total-body phosphate stores, intracellular phosphate or mitochondrial ATP flux. Use age- and assay-specific reference intervals and record collection time.
- CKD-MBD boundary: KDIGO context emphasizes serial phosphate, calcium, PTH and alkaline phosphatase trends; this module does not prescribe treatment.
- Mode: `SIMULATION_ONLY`; version: `NO_VERSION`; no clinical, analytical or wet-lab validation claimed.


## Append-only module: Cellular Energy and ATP Synthesis System (2026-12-09)

See [N001 Cellular Energy and ATP Synthesis System](../atp/README_ATP_SYNTHESIS_SYSTEM.md) and [machine-readable model](../atp/ATP_SYNTHESIS_SYSTEM.json). The module distinguishes substrate-level phosphorylation from oxidative phosphorylation; maps glycolysis, TCA cycle, respiratory electron transfer, proton-motive force and FOF1 ATP synthase; and records ATP hydrolysis, adenylate kinase interconversion, mitochondrial ATP/ADP exchange and phosphocreatine buffering. Six room cross-links are appended. Existing canonical glycolysis, TCA, electron transport, proton gradient, oxidative phosphorylation, ATP, ADP, AMP, phosphate, mitochondrial matrix phosphate and phosphocreatine-shuttle nodes are reused; no duplicate canonical nodes are created. ATP concentration, production rate, turnover, energy charge and availability remain separate quantities. The user-provided `ATP=1.696 (SIM)` is preserved with unspecified units and excluded from biochemical equations. Literature synthesis only; no sample-specific ATP flux, wet-lab or clinical validation is claimed.


## ATP Cross-System Integration — 2026-12-09

- Module: `research/atp/ATP_CROSS_SYSTEM_INTEGRATION.json` and `research/atp/README_ATP_CROSS_SYSTEM_INTEGRATION.md`.
- Six append-only room addenda: `ATP_CROSS_SYSTEM_CROSSLINKS_20261209.json` in rooms 01–06; original ATP/CRP/CK-MB/HOMA/phosphate room files remain unchanged.
- Integrates existing ATP, phosphate, CK-MB, CRP, HOMA-IR/HbA1c and mitochondrial/cell-time modules without duplicating canonical node identities.
- Adds 3 interpretive/context nodes, 10 cross-system relationships and 1 new circadian review source; all other source references reuse the existing source ledger.
- Key boundaries: serum phosphate ≠ matrix Pi or ATP flux; CK-MB assay ≠ ATP flux and hs-cTn remains preferred for myocardial injury; CRP is nonspecific; HOMA-IR is a fasting surrogate, not a diabetes diagnosis or mitochondrial ATP measurement; one timepoint does not establish circadian rhythm.
- Source: [2024 circadian coordination review](https://pubmed.ncbi.nlm.nih.gov/38721230/).
- SIMULATION_ONLY / NO_VERSION / ADD_MORE_NEVER_ERASE; no patient-specific, wet-lab or clinical validation.
