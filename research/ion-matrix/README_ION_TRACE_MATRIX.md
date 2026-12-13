# N001 Ion & Trace Element Matrix

**Record:** N001-ION-MATRIX-001  
**Status:** REFERENCE_ONLY · **Mode:** SIMULATION_ONLY · **Version:** NO_VERSION

## Purpose
Cross-link the four existing N001 reference records for Mn, Fe2+, Zn2+, and Ca2+ without copying over or replacing their original files. Focus areas: MnSOD, mitochondrial redox, enzyme cofactor specificity, and mineral homeostasis.

## Four reference records
| Element/ion | Record | Source path | Existing PR |
|---|---|---|---|
| Mn / Mn2+ / Mn3+ | N001-MN-REF-001 | `research/elements/manganese/MANGANESE_REFERENCE.json` | [#33](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/33) |
| Fe2+ / Fe3+ | N001-FE2-REF-001 | `research/ions/iron/FE2_FERROUS_IRON_REFERENCE.json` | [#31](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/31) |
| Zn2+ | N001-ZN2-REF-001 | `research/ions/zinc/ZINC_ION_ZN2_REFERENCE.json` | [#30](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/30) |
| Ca2+ | N001-CA2-REF-001 | `research/ions/calcium/CA2_CALCIUM_ION_REFERENCE.json` | [#32](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/32) |

## Core synthesis

### 1. MnSOD and mitochondrial redox
Mammalian mitochondrial SOD2 (MnSOD) uses manganese at its active site. Catalysis cycles Mn2+/Mn3+ while dismutating superoxide to oxygen and hydrogen peroxide. Downstream peroxide removal depends on other antioxidant systems and compartment-specific context.

Iron is not a general replacement for manganese in human SOD2: iron mis-metallation can inactivate the enzyme. Fe-SOD is a distinct isoform; a limited number of microbial SODs are cambialistic. Do not generalize those exceptions to human mitochondria.

Cu/Zn-SOD (SOD1) uses copper as the catalytic redox metal and zinc as a structural/stabilizing cofactor. Zn2+ is not the redox-cycling metal in SOD1.

### 2. Enzyme cofactor specificity
- Mn: MnSOD/SOD2, arginase and selected Mn-dependent/activated enzyme systems.
- Fe: heme proteins, iron-sulfur clusters, and Fe-dependent enzymes.
- Zn: catalytic Lewis-acid and structural roles in many metalloproteins; also part of Cu/Zn-SOD.
- Ca: principally signaling, protein-binding regulation, neuromuscular/coagulation functions and skeletal mineral; do not treat as a generic substitute cofactor.

Metal identity, oxidation state, ligand environment, protein, tissue and compartment all matter. Total element concentration is not equivalent to free-ion concentration or correctly metallated enzyme.

### 3. Mineral homeostasis
- Ca axis: intestine ↔ kidney ↔ bone, regulated principally by PTH, calcitriol/vitamin D, calcitonin and phosphate-related feedback.
- Fe axis: transferrin transport, ferritin/hemosiderin storage, hepcidin-ferroportin regulation.
- Zn axis: ZIP/SLC39 importers, ZnT/SLC30 exporters and metallothionein buffering.
- Mn axis: intestinal uptake, SLC39A8/SLC39A14-associated transport, SLC30A10-associated efflux and hepatobiliary elimination.

These are distinct homeostatic systems. Shared tissues or transporter families do not establish that the ions substitute for one another or that all pairwise dietary interactions are clinically meaningful.

## Cross-link evidence policy
Every edge in `ION_TRACE_MATRIX.json` has an evidence status, source IDs and a hold boundary. Supported links include Mn–Fe SOD metal specificity, Mn/Fe transport overlap with context, Mn/Zn distinct metalloprotein roles, and separate Ca/phosphate versus trace-metal homeostasis axes.

Direct Ca–Mn, Ca–Zn or Ca–Fe absorption competition is not asserted without specific evidence. No direct peptide-metal binding, vesicle cargo, mitochondrial delivery or causal disease mechanism is inferred.

## Integration status
This matrix branch is based on `n001-bridge-live`. The four source records are currently in separate open PR branches (#30–#33), not yet in the base branch. The matrix records their paths and PR links; it does not claim that all four have already been merged or that every GitHub room/account repository has been updated.

## Sources
- [Mn/Fe SOD metal specificity and oxidative stress](https://pmc.ncbi.nlm.nih.gov/articles/PMC3340200/)
- [Mitochondrial iron interaction with MnSOD](https://pmc.ncbi.nlm.nih.gov/articles/PMC2755670/)
- [Human MnSOD catalytic mechanism](https://pmc.ncbi.nlm.nih.gov/articles/PMC5836015/)
- [MnSOD structure and ROS physiology](https://pmc.ncbi.nlm.nih.gov/articles/PMC9208312/)
- [Metalloproteome and metal speciation review](https://pubs.acs.org/doi/10.1021/acs.chemrev.4c00264)
- [Iron and manganese transport review](https://pubmed.ncbi.nlm.nih.gov/33091506/)
- [Mitochondrial metal transport review](https://pmc.ncbi.nlm.nih.gov/articles/PMC8305404/)
- [NCBI: Physiology, Calcium](https://www.ncbi.nlm.nih.gov/books/NBK482128/)
- [NIH ODS: Iron](https://ods.od.nih.gov/factsheets/iron-healthprofessional/)
- [NIH ODS: Zinc](https://ods.od.nih.gov/factsheets/Zinc-HealthProfessional/)
- [Cell Discovery: Manganese biology, physiology and role in disease (2026)](https://www.nature.com/articles/s41421-026-00894-5)

ADD MORE, NEVER ERASE. VERIFY BEFORE INTEGRATION. UNKNOWN SOURCE = HOLD. SIMULATION ONLY.
