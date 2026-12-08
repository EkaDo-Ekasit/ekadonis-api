# N001 Carbon–Hydrogen–Oxygen Coupled Flux Engine (CHO-CFE)

**Mode:** SIMULATION_ONLY · **Version:** NO_VERSION · **Rule:** ADD_MORE_NEVER_ERASE

## Purpose
Compartment-aware offline QC composing the existing carbon → argon → hydrogen → O2/CO2 chain. It separates gross process rates, paired net diagnostics, measured elemental inventories, transfers and compartment balances.

## Scientific model
- CO2 gross fixation, respiration, photorespiration and net uptake are distinct records.
- Gross O2 evolution and O2 uptake are separate measurements; no universal O2:CO2 ratio is assumed.
- H2 molecular production/uptake is distinct from H+ translocation and proton-motive force.
- ATP production/consumption and NADPH production/consumption are separate currencies.
- Idealized C3 Calvin–Benson benchmark: 3 CO2 fixed → 1 net G3P, consuming 9 ATP and 6 NADPH (3 ATP and 2 NADPH per CO2). Not universal for C4, CAM, microbial or nonphotosynthetic systems.
- Compartment inventories report net pool changes, never gross production/uptake.
- C/H/O atom balance requires explicit atom counts and complete boundaries; ambiguous molecular protonation/formulae are not guessed.

## Compartments
Chloroplast stroma, thylakoid lumen/membrane, chloroplast envelope/intermembrane space, cytosol, mitochondrial matrix/intermembrane space/inner membrane, peroxisome, vacuole, apoplast, extracellular space, organism biomass, soil, water column, atmosphere and custom (with definition).

## QC modules
1. Organism/pathway compatibility and human-cell photosynthesis firewall
2. Compartment registry and time-series integrity
3. Gross process flux provenance, units and uncertainty
4. Paired gross-process net diagnostics for CO2, O2, H2, ATP and NADPH
5. Compartment C/H/O inventory changes
6. Transfer endpoint and atom-count validation
7. Per-compartment C/H/O balance with uncertainty tolerance
8. C3 Calvin benchmark comparison
9. H+ versus H2 semantic firewall
10. Upstream carbon, argon, hydrogen and O2/CO2 QC

## Output semantics
A net flux is derived only when both gross counterpart processes exist for the same sample, window, compartment and unit. Missing counterparts are not assumed zero. Net inventory change is not gross flux. H+ is not H2. QC PASS is not proof of pathway operation or causality.

## Files
- Engine: research/mitochondria-vesicle-cell-time/n001_cho_coupled_flux_engine.py
- Schema: research/mitochondria-vesicle-cell-time/n001_cho_coupled_flux_input.schema.json
- Tests: research/mitochondria-vesicle-cell-time/tests/test_n001_cho_coupled_flux_engine.py
- Workflow: .github/workflows/n001-cho-coupled-flux.yml

## Sources
- OpenStax Calvin cycle: https://openstax.org/books/concepts-biology/pages/5-3-the-calvin-cycle
- Photosynthetic gas exchange measurement guide (2024): https://onlinelibrary.wiley.com/doi/10.1111/pce.14815
- Photosynthetic electron transport chain review (2025): https://www.nature.com/articles/s41580-025-00847-y
- NCBI Bookshelf, chloroplasts and photosynthesis: https://www.ncbi.nlm.nih.gov/books/NBK26819/
- Chloroplast compartments and transport: https://pmc.ncbi.nlm.nih.gov/articles/PMC5948301/
- Terrestrial carbon sink and flux definitions: https://doi.org/10.1146/ANNUREV-ENVIRON-102017-030204
- Flux partitioning between photosynthesis and respiration: https://doi.org/10.1111/GCB.15203
