# N001 Mercury (Hg) Reference

Record: `N001-HG80-REF-001`  
Atomic number: 80  
Mode: `REFERENCE_ONLY / SIMULATION_ONLY`  
CAS: `7439-97-6`

## Scope
This module separates elemental mercury Hg(0), mercurous compounds containing Hg2(2+), mercuric compounds containing Hg(2+), and organomercury species such as methylmercury and ethylmercury. These forms are not toxicologically interchangeable.

## Key evidence
- WHO describes distinct elemental, inorganic and organic forms with different health effects and exposure pathways.
- Elemental mercury vapor is an important inhalation concern.
- Methylmercury can bioaccumulate in aquatic food webs and is a particular concern for fetal and early-childhood neurodevelopment.
- Some inorganic mercury salts are corrosive and can cause kidney toxicity.
- The Minamata Convention addresses anthropogenic releases and the mercury life cycle.

## N001 boundaries
Mercury is not an essential nutrient. It must not be added as a nutritional mineral or treated as a cofactor for MnSOD, Fe enzymes, Zn enzymes or mitochondrial metabolism. Cross-links to the ion matrix are toxicology-only.

## Safety
This is a toxicology and environmental reference, not an operational guide. It contains no extraction, heating, vapor generation, synthesis, exposure, dosing, household spill cleanup or disposal procedures. For suspected exposure or contamination, use competent public-health, poison-control, occupational-health or environmental authorities.

## Governance
`ADD_MORE_NEVER_ERASE`, `VERIFY_BEFORE_INTEGRATION`, `USER_PROVIDED_NOT_EQUAL_VERIFIED`, `UNKNOWN_SOURCE_HOLD`, `SIMULATION_ONLY`. Synthetic fixtures remain separate from measured environmental or clinical data.

## Validation
Run `python scripts/validate_mercury_reference.py` and `python -m unittest discover -s tests -v`.
