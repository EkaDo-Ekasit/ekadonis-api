# N001 Research Cycle 02 — Human Mitochondria / Organ / Cell-Time
Date: 2026-12-08
Mode: SIMULATION_ONLY
Version: NO_VERSION
Rule: ADD_MORE_NEVER_ERASE
Branch: n001-bridge-live

## Scope
Append-only six-room re-audit of the existing Human–Mitochondria–Organ–Cell-Time atlas. No previous source, term, node or relationship is removed.

## New evidence anchors
- Mitochondrial calcium signaling review (2025): https://www.nature.com/articles/s41580-024-00820-1
- Mitochondria–lysosome crosstalk review (published 2026-11-17): https://link.springer.com/article/10.1038/s44321-026-00556-9
- MDP locus review (2024): https://pmc.ncbi.nlm.nih.gov/articles/PMC10838678/
- Humanin/SHLP6 conservation analysis (2023): https://www.nature.com/articles/s41598-023-41053-0

## Room-by-room review
- 01 Genome & Epigenome: separate mtDNA, nuclear genome, NUMTs and MTRNR2L paralogs; no sample-specific NUMT exclusion passed.
- 02 Mitochondrial Peptides: Humanin/SHLP1–6 → MT-RNR2; MOTS-c → MT-RNR1. Translation and origin are independent gates.
- 03 Energy & Ion Homeostasis: glucose, O2, NAD+/NADH, ATP/ADP/AMP, phosphate, H+, Na+/K+-ATPase and Ca2+ require assay, compartment, units and time.
- 04 Organelle & Vesicle: add lysosome contact/signaling/trafficking context; do not infer MDP cargo in EVs/exosomes.
- 05 Organ & Signal: preserve liver, kidney, heart, gut, hippocampus, retina, auditory system, adrenal gland, placenta and umbilical cord as distinct tissues/provenance.
- 06 Cell Time & Aging: record developmental/gestational age, circadian phase, feeding/exercise/stress, collection timestamp/timezone, tissue and cell type.

## Ambiguity holds
AMPs (AMP vs antimicrobial peptides), Exosomes Quinn (Quinn unresolved), PRP, Function, Na+-k+plum, bird species and Auditury anatomical subregion remain HOLD. Original strings are preserved; normalized labels are derivatives.

## Evidence and execution gates
- MDP candidate locus mapping: literature-supported, not proof of endogenous translation in any particular sample.
- Calcium and mitochondria–lysosome reviews: general mechanism context, not MDP-specific causality.
- Full MDP alignment: NOT_RUN.
- RHNumtS.2 original hg18 workbook: DOWNLOAD_PENDING.
- Complete GRCh38.p14 package: DOWNLOAD_PENDING.
- hg18→GRCh38 liftover: NOT_RUN.
- NUMT exclusion: NOT_PASSED.
- Sample-specific genomic origin: U/HOLD.
- Latest artifact query for workflow run 48090425531 returned zero artifacts.

## Plugin boundary
GitHub + public web research used. Private Gmail/Outlook/Slack/Calendar/Binance/travel/music accounts were not accessed. No outbound messages, bookings, trades, playlists or deployments. Data analysis was not run because no structured assay dataset was supplied/connected. Supabase/Vercel projects are not assumed connected.
