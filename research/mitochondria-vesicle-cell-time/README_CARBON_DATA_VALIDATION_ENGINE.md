# N001 Carbon Data Validation Engine

Integrated carbon extension: Carbon -> Argon -> H2 -> O2/CO2/isotope QC.

## Scope
- Biological carbon fixation: photosynthetic Calvin-Benson cycle and microbial autotrophy.
- CO2 exchange, gross fixation, respiration, net ecosystem exchange, organic carbon pools and export.
- Carbon mineralization to carbonate minerals; explicitly distinct from elemental carbon formation.
- Material classes: graphite, carbon black, graphene, diamond, biochar, carbonate minerals and organic biomass.
- 13C tracer provenance, baseline, reference material and correction flags.
- Carbon atom inventory and system-boundary mass balance.
- CDR/MRV accounting candidate with baseline, lifecycle emissions, leakage, storage pathway and permanence monitoring.

## Key scientific distinctions
- Carbon fixation relocates existing carbon atoms from CO2 to organic compounds; it does not create the element carbon.
- Human cells do not photosynthesize or perform net autotrophic CO2 fixation.
- Gross fixation is not net ecosystem removal; respiration and other losses must be separated.
- Carbon mineralization creates carbonate minerals, not elemental graphite/diamond.
- A calculated net-removal candidate is not a verified carbon credit.

## Run
`python n001_carbon_data_validation.py input.json --output report.json`

Offline research QC only. No instrument control, industrial process recipe, carbon credit issuance, clinical claim or permanence certification.


## 13C scale and calibration traceability
Carbon flux rows must reference a carbon calibration record with instrument, method, standard, timestamp and at least two reference/observed points. Delta-13C records must declare the scale (VPDB or VPDB-LSVEC); do not silently combine scales within one calibration batch. IAEA-603 is an example certified reference material. Consult the current IAEA/CIAAW guidance for appropriate materials and scale traceability.
