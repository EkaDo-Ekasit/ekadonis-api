# N001 Cellular Energy and ATP Synthesis System

Date: 2026-12-09  
Mode: SIMULATION_ONLY  
Version: NO_VERSION  
Rule: ADD_MORE_NEVER_ERASE  
Status: SOURCE-ATTRIBUTED LITERATURE SYNTHESIS; SIX-ROOM CROSS-LINKS; NOT CLINICALLY OR BIOLOGICALLY VALIDATED

## Lineage

Canonical module: `N001-CELLULAR-ENERGY-AND-ATP-MODULE-001`  
Preserved prior labels: `N001-ATP-ENERGY-MODEL-001`, `CELL ENERGY CORE — ATP, Mitochondria, Respiration`, `ATP ENERGY NETWORK — Cellular Respiration`.

## Core model

ATP is synthesized through two distinct mechanisms:

1. **Substrate-level phosphorylation** transfers phosphate directly to ADP from a high-energy metabolic intermediate. Glycolysis produces ATP this way; the citric-acid/TCA cycle produces GTP by substrate-level phosphorylation.
2. **Oxidative phosphorylation** uses energy from electron transfer through the respiratory chain to establish an electrochemical proton gradient across the inner mitochondrial membrane. FOF1 ATP synthase uses the proton-motive force to catalyze ADP + Pi → ATP.

ATP hydrolysis (`ATP + H2O → ADP + Pi`) couples its free-energy change to biosynthesis, membrane transport, molecular motors and cellular maintenance. Adenylate kinase reversibly interconverts adenylates (`2 ADP ↔ ATP + AMP`). Creatine kinase/phosphocreatine buffers rapid ATP demand in selected tissues; it is not de novo ATP production.

## Architecture

- **Substrate supply:** glycolysis, pyruvate oxidation, TCA cycle and fatty-acid oxidation.
- **Electron transfer:** NADH/FADH2 → respiratory chain → oxygen as terminal electron acceptor during aerobic respiration.
- **Gradient coupling:** proton-motive force across the inner mitochondrial membrane.
- **ATP synthesis:** FOF1 ATP synthase (Complex V), a rotary molecular machine.
- **Exchange:** mitochondrial ATP/ADP exchange and phosphate import are separate transport steps coupled to mitochondrial energy metabolism.
- **Demand and buffering:** ATP hydrolysis, adenylate interconversion and phosphocreatine buffering.

Do not assume a universal ATP-per-glucose yield. Shuttle systems, substrate, coupling efficiency, cell type and transport costs affect realized yield. ATP concentration, production rate, turnover, energy charge and availability are different quantities.

## Six-room integration

| Room | Integration |
|---|---|
| 01 Genome & Epigenome | ATP synthase subunit genetic origin; nuclear-encoded and mitochondrial-encoded components remain distinct |
| 02 Mitochondrial Peptide Atlas | ATP is a nucleotide/metabolite, not a peptide or MDP |
| 03 Energy & Ion Homeostasis | Glycolysis, TCA, ETC, proton-motive force, ATP synthase, ADP/AMP and ATP hydrolysis |
| 04 Organelle & Vesicle Network | Inner-membrane ATP synthase and ATP/ADP exchange; no assumed EV/exosome cargo |
| 05 Organ–Signal Network | Tissue-specific ATP demand and phosphocreatine buffering; no universal systemic ATP status |
| 06 Cell Time & Aging | Time, timezone, tissue, cell type, feeding and activity context; one timepoint does not establish a rhythm |

## Simulation-only parameter

The prior user-provided `ATP=1.696 (SIM)` is retained as `ATP_SIM_INDEX=1.696`, units unspecified. It is not a biochemical constant, concentration, ATP yield, energy charge, clinical reference or measured flux, and is excluded from biochemical equations.

## Sources

1. NCBI Bookshelf, *The Mechanism of Oxidative Phosphorylation*: https://www.ncbi.nlm.nih.gov/books/NBK9885/
2. NCBI Bookshelf, *Biochemistry, Electron Transport Chain*: https://www.ncbi.nlm.nih.gov/books/NBK526105/
3. NCBI Bookshelf, *Physiology, Adenosine Triphosphate*: https://www.ncbi.nlm.nih.gov/books/NBK553175/
4. *ATP synthase FOF1 structure, function, and structure-based drug design* (2022): https://pmc.ncbi.nlm.nih.gov/articles/PMC11072866/
5. *Assembly of the catalytic module and the rotor of human ATP synthase* (2026): https://pmc.ncbi.nlm.nih.gov/articles/PMC13434801/
6. NCBI Bookshelf, *How Cells Obtain Energy from Food*: https://www.ncbi.nlm.nih.gov/books/NBK26882/

## Preservation and limitations

- USER_PROVIDED != VERIFIED
- UNKNOWN_SOURCE = HOLD
- VERIFY_BEFORE_INTEGRATION
- ADD_MORE_NEVER_ERASE
- SIMULATION_ONLY / NO_VERSION
- No patient-specific diagnosis, treatment or medication advice.
- No clinical, analytical, wet-lab or biological validation is claimed.
- No patient/sample-specific ATP concentration or flux is measured.
- Model-specific evidence and assay/time context remain attached.
