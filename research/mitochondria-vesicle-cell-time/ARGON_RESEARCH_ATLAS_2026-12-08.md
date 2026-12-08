# N001 Argon Research Atlas

**Mode:** SIMULATION_ONLY · **Version:** NO_VERSION · **Rule:** ADD_MORE_NEVER_ERASE

## Core interpretation
Argon (Ar) is a noble element (atomic number 18), present in air at approximately 0.93%. It is recovered industrially from air-separation streams, commonly through cryogenic separation/rectification; it is not synthesized by ordinary biological metabolism or ordinary chemical reaction from O2, CO2 or H2.

## Research tracks
- **Industrial recovery:** atmospheric feed, air-separation stream, cryogenic rectification, purity and contaminant specification. This atlas records process concepts, not operating instructions.
- **Bulk gas analytics:** component mole fractions, wet/dry basis, detector calibration, blanks, recovery, LOD/LOQ and uncertainty.
- **Inventory and flux:** Ar inventory from mole fraction, absolute pressure, headspace volume and temperature. Optional dissolved Ar is included only if independently measured. Net inventory change is not gross source or sink flux.
- **Isotope geochemistry:** 40K decay to radiogenic 40Ar; K-Ar and 40Ar/39Ar methods require reference standards, atmospheric/excess/radiogenic corrections, interference assessment and closed-system assumptions.
- **Biological context:** investigational preclinical/limited clinical literature only; no clinical treatment or inhalation claim.

## Integrated validation engine
- `n001_argon_data_validation.py` composes the existing H2 engine, which in turn composes the O2/CO2 engine.
- Checks time series, Ar gas composition, wet/dry basis, calibration provenance and fit, Ar inventory, isotope-ratio metadata/correction flags, and Ar mass balance.
- Schema: `n001_argon_validation_input.schema.json`
- Tests: `tests/test_n001_argon_data_validation.py`
- Workflow: `.github/workflows/n001-integrated-argon-validation.yml`

## Six-room links
Genome/species context; mitochondrial peptide mechanism firewall; energy and gas inventory; organelle/gas compartment distinction; organ-level investigational literature boundary; cell-time metadata and time series.

## Sources
- USGS Argon isotopes: https://wwwrcamnl.wr.usgs.gov/isoig/period/ar_iig.html
- USGS 40Ar/39Ar geochronology: https://www.usgs.gov/usgs-triga-reactor/neutron-irradiations-argon-isotopic-dating
- METI industrial gas separation roadmap: https://www.meti.go.jp/policy/energy_environment/global_warming/transition/transition_finance_technology_roadmap_chemistry_eng.pdf
- 2025 argon geochronology review: https://academic.oup.com/nsr/article/12/9/nwaf277/8193693
- USGS isotope reference standards: https://pmc.ncbi.nlm.nih.gov/articles/PMC4657784/
- 2024 systematic review: https://pubmed.ncbi.nlm.nih.gov/38691938/

**Limitations:** no local Ar samples, detector calibration, isotope run, industrial purity test, clinical validation or CI pass is claimed. QC PASS is not a certification.
