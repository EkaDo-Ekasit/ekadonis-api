# N001 Mn — Manganese Element Reference

**Record:** N001-MN-REF-001  
**Status:** REFERENCE_ONLY · **Mode:** SIMULATION_ONLY · **Version:** NO_VERSION

## Identity and species firewall
- `Mn`: elemental manganese metal.
- `Mn2+`: manganese(II), an important biologically relevant oxidation state.
- `Mn3+`: manganese(III), redox-active; biological behavior depends on ligands and protein context.
- `MnO2`: manganese dioxide, a distinct inorganic oxide.
- `MnSO4`: a distinct manganese salt.
- `MnSOD`: mitochondrial manganese superoxide dismutase, a protein enzyme with a manganese active site.

Elemental Mn, free/complexed Mn2+, Mn3+, oxides, salts, and enzyme-bound manganese are not interchangeable. Total manganese is not equivalent to free intracellular Mn2+.

## Biological roles
Manganese is an essential trace element and cofactor/activator for several enzymes, including MnSOD, arginase, and pyruvate carboxylase. These systems contribute to amino-acid, carbohydrate/glucose, cholesterol, and urea-cycle metabolism.

MnSOD is a mitochondrial antioxidant enzyme that converts superoxide to hydrogen peroxide. Other antioxidant systems handle downstream peroxide removal. This does not mean that increasing free manganese increases mitochondrial performance.

Manganese-dependent enzyme systems also contribute to bone/cartilage formation, immune function, reproduction, wound healing, and hemostasis with vitamin K. These general roles do not establish a specific effect on an individual N001 peptide, organelle, or disease.

## Homeostasis
Dietary manganese is absorbed in the small intestine; absorption is limited and regulated. In blood, manganese may associate with transferrin, albumin, and alpha-2-macroglobulin. The liver participates in handling and distribution. Biliary excretion into feces is the major elimination route; urinary excretion is comparatively small.

Transport proteins including SLC30A10, SLC39A8, and SLC39A14 contribute to manganese homeostasis in context-dependent ways. Do not infer a specific organelle transport route without direct evidence for the cell type and transporter.

## Laboratory and evidence context
Manganese status is difficult to assess and no single routinely accepted biomarker reliably represents whole-body or tissue status in all contexts. Whole blood, serum, plasma, urine, and occupational/environmental samples answer different questions. Blood manganese does not directly measure free intracellular Mn2+, mitochondrial manganese, or MnSOD activity.

Preserve specimen type, collection time, collection materials/contamination control, method, units, reference interval, exposure context, occupational history, calibration/QA/QC, uncertainty, and laboratory identity.

## Safety
Manganese is essential at appropriate exposure levels, but excessive exposure can cause neurotoxicity. Occupational inhalation of manganese-containing dusts/fumes and certain environmental exposures require exposure-specific assessment. Clinically established deficiency in humans is rare and evidence is limited.

This reference provides no handling, chemical preparation, remediation, exposure-limit, treatment, or supplement-dosing protocol.

## Evidence governance
- Keep measured observations separate from `SYNTHETIC` fixtures.
- Synthetic values are test-only and must never be presented as patient or laboratory observations.
- Preserve source, retrieval date, species, oxidation state, matrix/compartment, units, method, reference conditions, uncertainty, and lineage.
- Unknown provenance = `HOLD`.

## Cross-link policy
Potential evidence-linked conceptual references: mitochondria/MnSOD, amino-acid and carbohydrate metabolism, urea cycle, bone/cartilage, liver, intestine, brain, immune function, and cell-time rooms. Do not infer Mn delivery to mitochondria, vesicle cargo transport, direct peptide binding, causal signaling, therapeutic benefit, or disease mechanism without direct evidence.

## Hard exclusions
No manganese metal/salt synthesis or preparation, extraction/purification/concentration, reactive chemistry protocols, industrial/lab process parameters, unverified supplement dosing/treatment, diagnosis from a single biomarker, or physical lab execution.

## Sources
- NIH ODS — [Manganese: Health Professional Fact Sheet](https://ods.od.nih.gov/factsheets/Manganese-HealthProfessional/)
- ATSDR — [Toxicological Profile for Manganese](https://www.atsdr.cdc.gov/ToxProfiles/tp151.pdf)
- ATSDR — [Manganese ToxFAQs](https://wwwn.cdc.gov/TSP/ToxFAQs/ToxFAQsDetails.aspx?faqid=101&toxid=23)
- PubChem — [Manganese(II) cation](https://pubchem.ncbi.nlm.nih.gov/compound/manganese%20%28II%29)
- Nordic Nutrition Recommendations — [Manganese scoping review](https://pmc.ncbi.nlm.nih.gov/articles/PMC10845892/)
- Oregon State University — [Manganese](https://lpi.oregonstate.edu/mic/minerals/manganese)

ADD MORE, NEVER ERASE. VERIFY BEFORE INTEGRATION. SIMULATION ONLY.


## Cross-link: N001 Ion & Trace Element Matrix

This source record is indexed by **N001-ION-MATRIX-001** at `research/ion-matrix/ION_TRACE_MATRIX.json`. The matrix connects this record with Mn, Fe2+, Zn2+, and Ca2+ while preserving each source record and its provenance. Matrix PR: [#34](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/34). Status: `CROSS_LINK_PENDING_MERGE`; the matrix and source record branches are separate until reviewed and merged.
