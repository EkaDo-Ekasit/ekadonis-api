# N001 Hydrogen Research System
Mode: SIMULATION_ONLY | NO_VERSION | ADD_MORE_NEVER_ERASE

## Scope
Hydrogen is not one interchangeable data type. Keep H (element/atom), H2 (molecular gas), H+ (proton), and H- (hydride) separate. This atlas covers production pathways, microbial H2 cycling, metrology, energy/carbon accounting and safety evidence.

## Pathway map
- Water electrolysis: AWE, PEMWE, AEMWE, SOEC. Overall idealized reaction: 2 H2O -> 2 H2 + O2.
- Photoelectrochemical and photocatalytic water splitting: distinguish overall unbiased water splitting from sacrificial-agent-assisted H2 evolution.
- Biological photolysis: photosynthetic microorganisms and hydrogenases; oxygen sensitivity and productivity are constraints.
- Dark fermentation: organic substrate conversion by microbial communities; yields depend on substrate and product spectrum.
- Thermochemical/fossil routes: SMR, gasification, methane pyrolysis and thermochemical cycles; report upstream and process emissions.
- Biomass/waste and industrial by-product recovery: define feedstock and allocation boundaries.

Recent reviews compare these pathways using technology readiness, energy efficiency, cost, durability and lifecycle emissions. No single pathway is universally best; system boundaries and energy source determine the comparison [SRC_H2_PRODUCTION_REVIEW_2026; SRC_WATER_SPLITTING_COMPARISON_2025; SRC_RENEWABLE_H2_REVIEW_2025].

## Human biology firewall
Human host proton/redox chemistry must not be called molecular H2 production without direct evidence. Gut microbes can produce and consume H2 through hydrogenases. A 2025 Nature Microbiology study identified group B [FeFe]-hydrogenases as major contributors to H2 production in studied healthy gut communities, with other microbes consuming H2. Gene abundance/transcripts are not equivalent to measured flux or clinical benefit [SRC_GUT_HYDROGENASE_2025].

## Measurement architecture
Keep separate streams for:
1. H2 concentration over time
2. H2 production and uptake flux
3. gas composition and dry/wet basis
4. temperature, pressure, flow and headspace
5. substrate/product and electron balance
6. energy input, LHV/HHV and system efficiency

GC with validated separation/detection, GC-MS where validated, MIMS where appropriate, and calibrated monitoring sensors have different roles. Calibration, blanks, matrix effects, detection limits, sampling-line recovery, pressure/temperature corrections and uncertainty budgets are required. Recent GC-MS work discusses interference and limitations of conventional TCD/RGA approaches [SRC_H2_GC_MS_2026].

## Accounting
- Balance route-specific reactions; do not assume a universal H2 yield.
- State LHV or HHV and whether efficiency is cell, stack or system level.
- Include electricity/heat, compression, drying, purification and auxiliary loads.
- Carbon intensity must include feedstock, power mix, upstream methane leakage, capture rate and allocation method.
- Close hydrogen-atom, carbon, oxygen, water, substrate, product, gas/liquid and accumulation terms.

## Safety boundary
Hydrogen has low ignition energy and a broad flammability range; leaks, nearly invisible flames, oxygen displacement, material compatibility and pressure hazards matter. Engineering controls, ventilation, leak/flame detection, compatible certified materials and applicable codes are essential [SRC_HYDROGEN_SAFETY_DOE_2026]. This atlas is not a production, storage or handling procedure.

## Six-room crosslinks
01 Genome/Epigenome: hydrogenase gene families, annotation, phylogeny, metagenome and transcript evidence.
02 Mitochondrial Peptide: separate H2 research from MDP translation; no claim that Humanin/SHLP/MOTS-c produce H2.
03 Energy/Ion: proton/electron transfer, ferredoxin, redox, electrolysis and energy accounting.
04 Organelle/Vesicle: gas diffusion and compartment questions; no assumption that vesicles carry H2.
05 Organ/Signal: gut microbial H2 cycling and host-microbe hypotheses; distinguish association from causal host effects.
06 Cell Time/Aging: time-resolved flux with diet, feeding, circadian, medication and microbiome covariates.

## Evidence rules
- USER_PROVIDED != VERIFIED; UNKNOWN_SOURCE = HOLD.
- Gene presence != expression != enzyme activity != H2 flux != host effect.
- Microbial H2 evidence is not human host biosynthesis.
- Preserve raw data and provenance; store corrections and derived results separately.
- Clinical/therapeutic efficacy is not established by microbial associations or preclinical studies.


## Integrated Hydrogen Data Validation Engine (append-only)

- Engine: `n001_hydrogen_data_validation.py`; composes the existing O2/CO2/isotope engine without replacing it.
- H2 inventory: time-resolved headspace amount from measured H2 mole fraction, absolute pressure, headspace volume and temperature; dissolved H2 only when supplied as measured inventory.
- Flux partition: separate method-backed gross production and uptake streams. Net inventory change is explicitly not gross production or gross uptake.
- Gas composition: explicit H2 component, named mole fractions and wet/dry basis.
- Calibration: reuses the existing base engine calibration contract and provenance checks.
- Hydrogenase evidence: gene, transcript, protein and activity levels remain distinct; molecular evidence is not flux.
- Hydrogen atom balance: mol H atoms in = out + accumulation within uncertainty tolerance and a complete boundary.
- Discussion board: https://github.com/EkaDo-Ekasit/ekadonis-api/issues/15
- Status: code and schema authored; tests/CI not yet verified; no experimental data or calibration run supplied.
