# N001 Holmium (Ho-67) Reference

Record: `N001-HO67-REF-001`  
Canonical version: `NO_VERSION`  
Mode: `SIMULATION_ONLY`  
Atomic number: 67 · CAS: 7440-60-0 · PubChem CID: 23988

## Element identity
Holmium is a rare-earth lanthanide, period 6, f-block. Its common oxidation state is +3; electron configuration is [Xe] 4f11 6s2. The standard atomic weight is 164.930329(5).

## Isotope firewall
Naturally occurring holmium is monoisotopic: stable 165Ho has natural abundance 100%. Radioactive 166Ho (half-life about 26.8 h) is a distinct radionuclide. 163Ho is also radioactive. Never collapse isotope identity, abundance, half-life, activity or regulatory status into one field.

## Applications
- Specialized magnetic materials and research
- Ho-doped solid-state laser materials, including Ho:YAG
- Neutron-absorbing materials
- 166Ho-loaded microspheres in transarterial radioembolization in some jurisdictions; current authorization and clinical indications must be checked locally

## Biological and nutritional boundary
No established essential biological role is known. Do not classify holmium as a nutrient, essential trace element, mitochondrial cofactor or physiological ion.

## Safety boundaries
Hazards depend on chemical form, physical form, route, quantity and isotope. A solid-metal SDS cannot be generalized to dust, salts, aerosols or radionuclides. Radioactive holmium requires licensed radiological controls. This module is not an operational handling, synthesis, irradiation, medical dosing or treatment guide.

## Cross-room routing
See `HOLMIUM_CROSS_ROOM_MAP.json` for additive conceptual links to M01–M06 and adjacent lanthanide, ion-matrix and mitochondrial research modules. Routing does not imply installation or validation of every destination room.

## Governance
`ADD_MORE_NEVER_ERASE`, `VERIFY_BEFORE_INTEGRATION`, `UNKNOWN_SOURCE_HOLD`, `SIMULATION_ONLY`, `NO_VERSION`. Preserve source lineage. Synthetic fixtures remain separate from measured/reference data.

## Validation
Run `python scripts/validate_holmium_reference.py` and `python -m unittest discover -s tests -v`.
