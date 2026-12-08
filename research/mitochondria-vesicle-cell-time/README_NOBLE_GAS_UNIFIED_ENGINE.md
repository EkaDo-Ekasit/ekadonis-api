# N001 Noble Gas Unified Engine — He / Ne / Ar

**Mode:** SIMULATION_ONLY · **Version:** NO_VERSION · **Rule:** ADD_MORE_NEVER_ERASE

## Purpose
A unified, offline research data-QC layer for helium (He), neon (Ne) and argon (Ar). It deliberately separates four evidence layers:

1. **Bulk gas:** species mole fractions, wet/dry basis, composition closure and calibration.
2. **Isotope signature:** gas-specific isotope ratios, standards, mass bias, blank and interference corrections.
3. **Inventory:** time-resolved species inventory from absolute P, V, T, measured mole fraction and compressibility factor Z; dissolved amounts are included only when measured.
4. **Recovery efficiency:** molar target-species recovery = target-species moles in product / target-species moles in feed. Product purity and energy intensity are separate metrics.

## Gas-specific isotope systems
- He: 3He/4He; often reported as R/Ra relative to atmospheric helium. Atmospheric, crustal and mantle contributions differ.
- Ne: 20Ne/22Ne and 21Ne/22Ne; atmospheric, nucleogenic, cosmogenic and mantle components may differ.
- Ar: 40Ar/36Ar and 38Ar/36Ar; radiogenic 40Ar and nucleogenic/physical fractionation can alter terrestrial samples.

Reference values are context and comparison anchors, not hard-coded acceptance limits. The atmospheric 40Ar/36Ar ratio is commonly cited as 298.56(31), while CIAAW emphasizes broad terrestrial variability. Always record the actual reference material and its certified values.

## Inventory model
For gas species i in a measured headspace:

n_i = y_i P V / (Z R T) + n_i,dissolved

- P must be absolute pressure (Pa).
- V in m³; T in K; Z is an explicit positive compressibility factor; R = 8.31446261815324 Pa·m³·mol⁻¹·K⁻¹.
- y_i is the measured species mole fraction on a declared basis.
- Dissolved inventory is included only when supplied as measured mol.
- Derived time difference is net inventory change, not gross generation, uptake, inflow or outflow.

## Recovery model
For each gas independently:
- recovery fraction = product target-species mol / feed target-species mol
- species balance residual = feed − product − tail − measured loss − accumulation
- product purity = measured product mole fraction (separate from recovery)
- optional specific energy = kWh / recovered target-species mol (separate from molar recovery)

The engine requires explicit process boundary, all species streams, uncertainty tolerance and nonnegative measured amounts. It never assumes a recovery percentage from literature or process type.

## Integrated upstream chain
Set `run_upstream_validation=true` and provide the complete upstream input contract to compose the existing Neon → Argon → Hydrogen → O₂/CO₂ validators. For isolated He/Ne/Ar unit tests set it to false; this emits a visible warning and does not silently claim upstream validation.

## Software
- Engine: `n001_noble_gas_unified_engine.py`
- Schema: `n001_noble_gas_unified_input.schema.json`
- Tests: `tests/test_n001_noble_gas_unified_engine.py`
- Workflow: `.github/workflows/n001-noble-gas-unified.yml`

## Research sources
- USGS stable noble gas isotope abundance table: https://pubs.usgs.gov/ds/2006/202/htdocs/Noble%20Isotope%20abundance.htm
- USGS helium and rare-gas resources: https://www.usgs.gov/centers/national-minerals-information-center/helium-and-rare-gases-statistics-and-information
- CIAAW Argon isotope composition and terrestrial variability: https://www.ciaaw.org/argon.htm
- USGS groundwater noble gas and isotope methods: https://pubs.usgs.gov/sir/2010/5030/pdf/sir2010-5030.pdf
- Stanley et al. 2009, automated noble-gas concentration and isotope analysis: https://doi.org/10.1029/2009GC002429
- Ritter et al. 2021, cosmogenic Ne extraction, calibration and interference: https://doi.org/10.5194/gchron-3-421-2021
- USGS helium supply and isotope context: https://www.usgs.gov/centers/national-minerals-information-center/helium-and-rare-gases-statistics-and-information
- 2025 helium recovery process integration: https://doi.org/10.1016/j.seppur.2025.131547
- 2024 helium extraction and purification: https://doi.org/10.1016/j.jgsce.2024.205278
- Argon cryogenic air separation review: https://www.sciencedirect.com/science/article/pii/S0263876222002842
- Cryogenic air separation rare-gas coproduct context: https://www.michell.com/downloads/appnotes/Oxygen_measurements_in_air_separation_plants.pdf

## Limitations
No actual He/Ne/Ar sample, instrument calibration certificate, isotope-ratio dataset, process stream data, energy meter data or plant balance was supplied. Literature performance values are not used as operational targets. CI validates software logic only, not gas purity, process safety, geological source, age or commercial recovery performance.
