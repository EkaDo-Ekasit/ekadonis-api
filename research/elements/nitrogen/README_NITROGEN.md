# N001 Nitrogen Reference

**Record:** N001-NITROGEN-REF-001  
**Status:** REFERENCE_ONLY  
**Mode:** SIMULATION_ONLY  
**Version:** NO_VERSION

## Identity
- Element: Nitrogen
- Symbol: `N`
- Atomic number: `7`
- Standard atomic weight: approximately `14.007`
- Main atmospheric molecular form: `N2` (dinitrogen)
- Atmospheric abundance: approximately `78%` by volume.

## Species firewall
- `N`: atomic nitrogen.
- `N2`: molecular nitrogen, the major form in Earth's atmosphere.
- `NH3`: ammonia, a separate compound with different hazards.
- `NOx`: nitrogen oxides, a separate family of reactive compounds.
- `NO3-` and `NO2-`: nitrate and nitrite ions.

Do not treat these species as interchangeable. Nitrogen is **not a noble gas** and must not be added to the noble-gas operational engine.

## Properties and safety
Nitrogen gas is colourless and odourless. Although not toxic in the usual chemical sense, it can displace oxygen and create an oxygen-deficient atmosphere that causes asphyxiation. Odour cannot warn of oxygen deficiency.

Liquid nitrogen is cryogenic (boiling point near -195.8 °C at atmospheric pressure). Contact can cause severe cold injury; rapid vaporization can create pressure and oxygen-displacement hazards.

For a suspected oxygen-deficient atmosphere, do not enter and do not attempt rescue. Call emergency responders trained and equipped for the hazard. This record is not a confined-space entry, rescue, or cryogenic handling procedure.

## Nitrogen cycle
Conceptual stages:
1. Biological nitrogen fixation
2. Assimilation
3. Ammonification
4. Nitrification
5. Denitrification

Microbial processes move nitrogen among atmospheric, soil, water, and biological pools. This is a conceptual reference, not an operational protocol.

## Biological relevance
Nitrogen is part of amino acids, proteins, nucleic acids, and other biomolecules. Most organisms access usable nitrogen through nitrogen-containing compounds; nitrogen-fixing organisms are a notable exception in their ability to convert atmospheric N2 into biologically usable forms.

This general fact does not establish a specific peptide function, clinical effect, or causal mechanism in any NEBULA module.

## Evidence governance
- Preserve source, retrieval date, units, reference conditions, uncertainty, and transformation lineage.
- Keep measured observations separate from `SYNTHETIC` fixtures.
- Never present generated fixtures as atmospheric measurements.
- Unknown provenance = `HOLD`.

## Hard exclusions
No ammonia synthesis or production instructions, nitrogen-fixation process optimization, reactive nitrogen compound synthesis, pressurized or cryogenic system build instructions, confined-space entry/rescue procedures, or physical laboratory/plant execution.

## Sources
- PubChem — [Nitrogen element data](https://pubchem.ncbi.nlm.nih.gov/element/Nitrogen)
- PubChem — [Molecular nitrogen (N2), CID 947](https://pubchem.ncbi.nlm.nih.gov/compound/nitrogen)
- Royal Society of Chemistry — [Nitrogen](https://periodic-table.rsc.org/element/7/nitrogen)
- CDC/NIOSH — [NIOSH Pocket Guide](https://www.cdc.gov/niosh/npg/)

ADD MORE, NEVER ERASE. VERIFY BEFORE INTEGRATION. SIMULATION ONLY.
