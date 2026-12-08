# N001 Carbon Research Atlas

**Mode:** SIMULATION_ONLY · **Version:** NO_VERSION · **Rule:** ADD_MORE_NEVER_ERASE

## Scientific interpretation
Carbon is an element (C). “Carbon synthesis” must be split into distinct meanings:
1. **Biological carbon fixation:** existing carbon atoms from CO2 are incorporated into organic molecules using energy and reducing power. In oxygenic photosynthesis, water oxidation releases O2 while the Calvin-Benson cycle fixes CO2.
2. **Carbon materials:** feedstock carbon is transformed into graphite, carbon black, graphene, diamond, biochar and related products.
3. **Carbon mineralization:** CO2 is stored as carbonate minerals, not converted into elemental carbon.
4. **Nuclear transmutation:** changing another element's nucleus into carbon is outside ordinary chemistry and biology.

Human cells do not perform photosynthesis or net autotrophic CO2 fixation. Human bicarbonate handling and anaplerotic carboxylation must not be relabeled as autotrophic carbon fixation.

## Research modules
- **Biological:** plants, algae, cyanobacteria and pathway-specific microbial autotrophs; distinguish gross fixation, respiration, photorespiration, export and net exchange.
- **Earth system:** atmosphere, ocean, biosphere, soil, sediments and geological reservoirs.
- **Mineralization:** Ca/Mg/Fe-bearing feedstocks, carbonate formation, dissolved inorganic carbon, product mineralogy and lifecycle impacts.
- **Materials:** graphite, synthetic graphite, carbon black, graphene, carbon nanotubes, diamond, biochar and carbonate minerals.
- **Analytics:** carbon flux, 13C tracer enrichment, inventory, product composition, calibration and atom balance.
- **MRV:** baseline, additionality, lifecycle emissions, leakage, permanence, monitoring, reversal and independent verification.

## Integrated validation
`n001_carbon_data_validation.py` composes Argon -> H2 -> O2/CO2 QC and adds:
- gross/net carbon flux semantics
- timestamped carbon inventory and net pool change
- 13C tracer provenance, baseline and correction checks
- carbon material characterization
- complete-boundary carbon atom balance
- net-removal accounting candidate (not a verified credit)

Schema: `n001_carbon_validation_input.schema.json`
Tests: `tests/test_n001_carbon_data_validation.py`
Workflow: `.github/workflows/n001-integrated-carbon-validation.yml`

## Guardrails
No local experiment, carbon removal credit, permanence, material purity, clinical benefit or elemental transmutation is claimed. A PASS is data QC only. This is not an industrial operating procedure.

## Sources
- NOAA carbon cycle: https://www.noaa.gov/education/resource-collections/climate/carbon-cycle
- NASA carbon cycle: https://science.nasa.gov/earth/earth-observatory/the-carbon-cycle/
- Calvin cycle: https://www.khanacademy.org/science/ap-biology/cell-structure-and-function/photosynthesis/a/calvin-cycle
- CO2 mineral storage review (2024): https://www.sciencedirect.com/science/article/pii/S2213343724029178
- Alkaline-waste mineralization (Nature, 2024): https://www.nature.com/articles/s44296-024-00031-x
- Synthetic graphite technical report: https://netl.doe.gov/sites/default/files/netl-file/24RS_MMT_Rupp.pdf
- Graphene review (2025): https://www.sciencedirect.com/science/article/pii/S1226086X24004982
- CDR MRV technical report (2024): https://ieaghg.org/publications/measurement-reporting-and-verification-and-accounting-for-carbon-dioxide-removal/
- GHG Protocol removals guidance: https://ghgprotocol.org/sites/default/files/2022-12/Land-Sector-and-Removals-Guidance-Pilot-Testing-and-Review-Draft-Part-1.pdf
- EPA AP-42 carbon black: https://www.epa.gov/sites/default/files/2020-10/documents/c06s01.pdf
