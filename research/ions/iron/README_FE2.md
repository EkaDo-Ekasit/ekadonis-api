# N001 Fe2+ — Ferrous Iron Reference

**Record:** N001-FE2-REF-001  
**Status:** REFERENCE_ONLY · **Mode:** SIMULATION_ONLY · **Version:** NO_VERSION

## Identity and species firewall
- `Fe`: neutral elemental iron.
- `Fe2+`: iron(II), ferrous ion; divalent, reduced state.
- `Fe3+`: iron(III), ferric ion; trivalent, oxidized state.
- `FeO` and `Fe2O3`: distinct iron oxide compounds.
- Heme-bound iron and iron-sulfur (`Fe-S`) clusters are protein-associated cofactors, not interchangeable with free/labile Fe2+.

Fe2+ and Fe3+ interconvert by one-electron transfer. Oxidation state, ligand environment, and protein binding determine chemical behavior.

## Biological reference
Iron in heme supports hemoglobin oxygen transport and myoglobin oxygen storage. Heme groups and Fe-S clusters also participate in mitochondrial electron transfer and oxidative phosphorylation. Iron-dependent enzymes contribute to redox metabolism and DNA metabolism.

Iron homeostasis includes intestinal uptake, transferrin transport, cellular utilization, ferritin storage, macrophage recycling, and hepcidin/ferroportin regulation. General biology does not prove a specific Fe2+ transport route into mitochondria or vesicles, nor direct binding/signaling with any particular N001 peptide.

## Redox and safety boundary
Labile Fe2+ can catalyze conversion of hydrogen peroxide into highly reactive hydroxyl radicals. Uncontrolled labile iron can contribute to oxidative damage to lipids, proteins, and DNA. This is included as a high-level mechanism only; no reaction protocol or operational chemistry is provided. Protein-bound heme/Fe-S iron must not be conflated with free/labile iron.

## Clinical laboratory context
Commonly interpreted measures include CBC/hemoglobin, serum iron, transferrin or TIBC, transferrin saturation, and ferritin. No single marker independently defines iron status in every context. Ferritin reflects iron stores but may rise with inflammation; serum iron varies and should be interpreted with the complete profile and clinical context.

Preserve specimen type, collection time, method, units, method-specific reference interval, transferrin/TIBC, ferritin, inflammation context, hemolysis flag, calibration/QA/QC, uncertainty, and laboratory identity. This record is not a diagnostic algorithm or individual supplement recommendation.

## Evidence governance
- Keep measured observations separate from `SYNTHETIC` fixtures.
- Synthetic values are test-only and must never be presented as patient/laboratory observations.
- Preserve source, retrieval date, chemical species, matrix, units, method, reference conditions, uncertainty, and lineage.
- Unknown provenance = `HOLD`.

## Cross-link policy
Potential evidence-linked conceptual links: hemoglobin/O2, mitochondria, heme and Fe-S enzymes, genome/DNA metabolism, liver, marrow, macrophage recycling, and cell-time rooms. Do not infer direct peptide binding, mitochondrial import, vesicle transport, causal signaling, therapeutic effect, or disease mechanism without direct evidence.

## Hard exclusions
No iron salt synthesis/preparation, extraction/purification procedures, reactive chemistry or Fenton reaction protocols, unverified supplement dosing/treatment, diagnosis from a single laboratory marker, or physical laboratory execution.

## Sources
- NIH ODS — [Iron: Health Professional Fact Sheet](https://ods.od.nih.gov/factsheets/iron-HealthProfessional/)
- NIH/NLM — [Molecular Mechanisms of Iron and Heme Metabolism](https://pubmed.ncbi.nlm.nih.gov/35508203/)
- UK SACN — [Iron and Health](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/339309/SACN_Iron_and_Health_Report.pdf)
- EFSA — [Scientific opinion on iron upper intake level](https://efsa.onlinelibrary.wiley.com/doi/10.2903/j.efsa.2024.8819)

ADD MORE, NEVER ERASE. VERIFY BEFORE INTEGRATION. SIMULATION ONLY.


## Cross-link: N001 Ion & Trace Element Matrix

This source record is indexed by **N001-ION-MATRIX-001** at `research/ion-matrix/ION_TRACE_MATRIX.json`. The matrix connects this record with Mn, Fe2+, Zn2+, and Ca2+ while preserving each source record and its provenance. Matrix PR: [#34](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/34). Status: `CROSS_LINK_PENDING_MERGE`; the matrix and source record branches are separate until reviewed and merged.
