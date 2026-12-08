# HYPOTHALAMUS — Clinical, Data and Model Safety

## Educational boundary
This module is a research and teaching architecture. It is not a diagnostic, treatment, hormone-dosing or clinical decision-support system. It does not establish clinical validity.

## Evidence handling
- Human clinical evidence, human physiology, animal experiments, in-vitro results, reviews and hypotheses must have distinct labels.
- Never transfer an animal circuit finding to humans without qualification.
- Record species, age/developmental stage, sex or reproductive context, nutritional state and time-of-day when these affect interpretation.
- Unknown source or context is HOLD.

## Model safety
- Do not predict patient hormone concentrations or disease states.
- Do not recommend endocrine manipulation, medication, supplements or hormone doses.
- Do not represent a simplified feedback graph as a complete model of human physiology.
- Record all assumptions, units, delays, pulse timing, parameter sources and validation gaps.
- A qualitative diagram is not a validated digital twin.

## Privacy
- Do not ingest identifiable patient records, lab results, genomic data or brain imaging without explicit permission and a lawful, approved purpose.
- Do not infer sensitive traits or diagnose a person from behavioral data.
- Minimize stored data; this specification does not itself guarantee deletion or zero storage in external services.

## Governance
SIMULATION_ONLY / NO_VERSION / ADD_MORE_NEVER_ERASE / VERIFY_BEFORE_INTEGRATION / UNKNOWN_SOURCE_HOLD / PDPA_ZERO_STORE.
