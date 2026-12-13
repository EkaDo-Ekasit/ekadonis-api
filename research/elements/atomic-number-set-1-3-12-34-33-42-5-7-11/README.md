# N001 Atomic Number Element Set

Record: `N001-ELEMENT-SET-001`  
Mode: `REFERENCE_ONLY / SIMULATION_ONLY`  
Input atomic numbers: 1, 3, 12, 34, 33, 42, 5, 7, 11.

## Scope

This dataset records Hydrogen, Lithium, Magnesium, Selenium, Arsenic, Molybdenum, Boron, Nitrogen and Sodium. It keeps element identity separate from ions, molecules, oxidation states, compounds and biological cofactors.

## Evidence boundaries

- Atomic identities and standard atomic weights are anchored to the NIST periodic table.
- Biological statements are scoped to cited NIH ODS and WHO/ATSDR references.
- Boron is not classified as an essential human nutrient by NIH ODS.
- Lithium is not asserted to be an essential human nutrient; medicinal lithium salts are pharmacologically distinct.
- Arsenic is toxicology/public-health reference only; inorganic and organic species are not conflated.
- N2 is not interchangeable with nitrogen incorporated into biomolecules.
- Elemental Na and Mg metals are not interchangeable with physiological Na+ and Mg2+.

## Safety

Reference-only. No synthesis, preparation, handling, exposure, dosing, clinical treatment, or home remediation procedures are provided. In particular, arsenic is a high-hazard toxicology subject; lithium medicines are not nutritional supplements.

## Governance

`ADD_MORE_NEVER_ERASE`, `VERIFY_BEFORE_INTEGRATION`, `USER_PROVIDED_NOT_EQUAL_VERIFIED`, `UNKNOWN_SOURCE_HOLD`, `SIMULATION_ONLY`. Synthetic fixtures must remain separate from measured data.

## Validation

Run `python -m unittest discover -s tests -v` and `python scripts/validate_element_set.py`.
