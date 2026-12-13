# N001 Promethium (Pm-61) Reference

Record: `N001-PM61-REF-001`  
Canonical version: `NO_VERSION`  
Mode: `SIMULATION_ONLY`  
Atomic number: 61 · CAS: 7440-12-2

## Element identity
Promethium is a period-6 f-block lanthanide. Its common oxidation state is +3 and its electron configuration is `[Xe] 4f5 6s2`. The bracketed mass notation `[145]` is a representative mass number, not a standard atomic weight.

## Isotope firewall
Promethium has **no stable isotopes**. Every known isotope is radioactive; therefore do not record a stable natural isotope or a standard atomic weight. Important reference isotopes include 147Pm (about 2.623 years), 145Pm (about 17.7 years), 146Pm (about 5.53 years) and 143Pm (about 265 days). Half-lives and decay branches must be tied to evaluated nuclear-data sources.

## Chemistry and biology
The common oxidation state is +3. No known biological role is established. Do not classify Pm3+ as an essential nutrient, physiological ion, mitochondrial cofactor or enzyme cofactor.

## Applications context
- Specialized industrial thickness measurement using 147Pm beta emission
- Specialized radioisotope power-source history and research
- Historical phosphor/luminous-device applications

These are contextual references, not fabrication or operational instructions.

## Radiation-safety boundary
All promethium isotopes are radioactive. Any real material belongs under licensed radiological controls and jurisdiction-specific authorization. This module does not provide production, separation, source preparation, handling, shielding, transport, storage, contamination-control, waste, medical-dose or treatment instructions.

## Synthetic test data
`synthetic_test_fixture` in the JSON record is explicitly synthetic and normalized. It is not a measurement, source certificate, dose estimate or operational model.

## Six-room conceptual routing
See `PROMETHIUM_CROSS_ROOM_MAP.json`. Routing is metadata only; it does not imply actual room-wide deployment or automatic fanout.

## Governance
`ADD_MORE_NEVER_ERASE`, `VERIFY_BEFORE_INTEGRATION`, `UNKNOWN_SOURCE_HOLD`, `SIMULATION_ONLY`, `NO_VERSION`. Preserve source lineage and keep synthetic fixtures separate from measured/reference data.

## Validation
Run `python scripts/validate_promethium_reference.py` and `python -m unittest discover -s tests -v`.
