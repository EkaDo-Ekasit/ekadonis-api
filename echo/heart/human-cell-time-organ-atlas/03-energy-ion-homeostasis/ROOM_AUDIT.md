# Room Audit — Energy & Ion Homeostasis

**Branch:** n001-room-evidence-20261208  
**Mode:** SIMULATION_ONLY / NO_VERSION / append-only

## External → internal review

- **VERIFIED SOURCE:** NCBI Bookshelf describes electron transport establishing an electrochemical proton gradient and ATP synthase using proton flow to synthesize ATP; it also describes coupled transport of ADP, phosphate and metabolites. Source ID: `SRC-MITO-OXPHOS-NCBI`.
- **INTERNAL VERIFIED:** Existing room crosslinks include glucose/glycolysis and energy-flow concepts.
- **HOLD:** Do not infer that a generic energy score equals ATP concentration, mitochondrial membrane potential, or phosphate balance.
- **HOLD:** Oxygen availability, substrate flux, proton motive force, ATP/ADP ratio, phosphate transport, and ion homeostasis are distinct variables with different units and measurement methods.

## Missing layer added

Require each variable to declare physical meaning, units, compartment, measurement/model source, temporal resolution, uncertainty, and whether it is measured, literature-derived, or synthetic. Keep stoichiometric models separate from measured data.

## Status

VERIFIED = general oxidative phosphorylation mechanism source and existing room files. SYNTHETIC = none. CI_NOT_RUN = no workflow evidence. HOLD = project-specific quantitative parameters and physiological claims.
