# N001 Zn2+ — Zinc(II) Ion Reference

**Record:** N001-ZN2-REF-001  
**Status:** REFERENCE_ONLY  
**Mode:** SIMULATION_ONLY  
**Version:** NO_VERSION

## Identity and species distinction
- `Zn`: neutral elemental zinc metal.
- `Zn2+`: zinc(II) cation, carrying a +2 charge; a common oxidation state in biological and aqueous contexts.
- `ZnO`: zinc oxide, a distinct compound.
- `ZnSO4`: zinc sulfate, a distinct salt.

Do not use these formulas interchangeably. The chemical form and matrix matter when discussing properties, exposure, or biological availability.

## Biological context
Zinc is an essential trace element involved in the catalytic activity of hundreds of enzymes and in protein and DNA synthesis, immune function, wound healing, cell signaling, and cell division. In specific proteins, Zn2+ may have structural or catalytic roles. These roles depend on the exact protein, binding site, and cellular context.

Zinc homeostasis includes intestinal absorption, gastrointestinal secretion/reabsorption, and tissue distribution. General zinc biology does not establish a specific effect on an individual peptide, mitochondrial pathway, vesicle, organ, or disease. Every proposed NEBULA cross-link requires its own evidence.

## Laboratory interpretation
Serum or plasma zinc can be used in clinical assessment, but values are influenced by age, sex, collection time, infection, hormonal status, and catabolic state. A single serum/plasma result is not a standalone diagnosis and does not directly measure intracellular Zn2+ concentration.

Preserve specimen type, collection time, method, units, reference interval, calibration and QA/QC, hemolysis/contamination flags, uncertainty, laboratory, and clinical context.

## Safety
Both inadequate and excessive zinc intake can be harmful. Excess intake can cause gastrointestinal symptoms; sustained high intake can interfere with copper absorption and affect immune function and HDL cholesterol. High occupational exposure to zinc dust or fumes can cause metal fume fever.

This reference is not an individual supplement prescription, treatment plan, or clinical diagnosis. Follow current official guidance and qualified professional judgment.

## Evidence governance
- Preserve source, retrieval date, chemical species, matrix, units, method, reference conditions, uncertainty, and lineage.
- Keep measured observations separate from `SYNTHETIC` fixtures.
- Synthetic values are test-only and must never be presented as patient or laboratory observations.
- Unknown provenance = `HOLD`.

## Hard exclusions
No chemical synthesis/preparation instructions, extraction/purification procedures, reagent/reaction workflows, unverified supplement dosing or treatment advice, diagnosis from a single laboratory value, or physical laboratory execution.

## Sources
- NIH ODS — [Zinc: Health Professional Fact Sheet](https://ods.od.nih.gov/factsheets/Zinc-HealthProfessional/)
- ATSDR — [Toxicological Profile for Zinc](https://www.atsdr.cdc.gov/toxprofiles/tp60.pdf)
- ATSDR — [Zinc ToxFAQs](https://wwwn.cdc.gov/Tsp/ToxFAQs/ToxFAQsDetails.aspx?faqid=301&toxid=54)
- RSC — [Zinc element information](https://periodic-table.rsc.org/element/30/zin)

ADD MORE, NEVER ERASE. VERIFY BEFORE INTEGRATION. SIMULATION ONLY.


## Cross-link: N001 Ion & Trace Element Matrix

This source record is indexed by **N001-ION-MATRIX-001** at `research/ion-matrix/ION_TRACE_MATRIX.json`. The matrix connects this record with Mn, Fe2+, Zn2+, and Ca2+ while preserving each source record and its provenance. Matrix PR: [#34](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/34). Status: `CROSS_LINK_PENDING_MERGE`; the matrix and source record branches are separate until reviewed and merged.
