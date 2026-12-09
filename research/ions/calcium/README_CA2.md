# N001 Ca2+ — Calcium Ion Reference

**Record:** N001-CA2-REF-001  
**Status:** REFERENCE_ONLY · **Mode:** SIMULATION_ONLY · **Version:** NO_VERSION

## Identity and species firewall
- `Ca`: neutral elemental calcium metal.
- `Ca2+`: divalent calcium(II) cation; free/ionized calcium is biologically active in many physiological processes.
- `CaCO3` and `Ca3(PO4)2`: distinct salts/minerals.
- `Ca10(PO4)6(OH)2`: hydroxyapatite, a major mineral phase of bone and teeth.
- Protein-bound calcium is not the same fraction as free ionized calcium.

## Physiological reference
Approximately 99% of total body calcium is stored in the skeleton, largely as hydroxyapatite. Circulating calcium occurs as ionized, protein-bound, and complexed fractions. Ionized calcium is the biologically active fraction.

Calcium supports skeletal mineralization, skeletal/smooth/cardiac muscle contraction, neuromuscular transmission, blood coagulation, hormone/neurotransmitter secretion, and intracellular signaling. Homeostasis is coordinated through PTH, vitamin D metabolites including calcitriol, kidney handling, intestinal absorption, and bone remodeling.

## Cellular Ca2+ signaling
Resting free cytosolic Ca2+ is typically around ~100 nM, far below extracellular levels commonly around ~1–2 mM. These are broad reference magnitudes, not universal constants or clinical reference intervals.

Signals arise from extracellular entry and release from intracellular stores, especially the ER/SR. Entry routes include voltage-gated, receptor-operated, and store-operated channels. IP3 receptors and ryanodine receptors mediate intracellular release. PMCA, SERCA, Na+/Ca2+ exchangers, buffers, and organelle uptake help restore or shape signals.

Mitochondria can take up and buffer Ca2+ in a context-dependent manner. ER-mitochondria contacts participate in regulated signaling. This does not establish that all cellular calcium is routed to mitochondria or vesicles.

## Clinical laboratory context
Potential measures include total serum calcium, ionized calcium, albumin, phosphate, magnesium, creatinine/eGFR, PTH, and 25-hydroxyvitamin D when clinically indicated. Total calcium includes multiple fractions. Ionized calcium is sensitive to sample handling and pH. Albumin-adjustment formulas are estimates and may be unreliable in some settings.

Preserve specimen type, collection time, collection/transport conditions, pH or air-exposure flag where relevant, method, units, reference interval, albumin, hemolysis flag, calibration/QA/QC, uncertainty, and laboratory identity. This reference is not a diagnostic algorithm or individual supplement recommendation.

## Safety and evidence governance
Low ionized calcium can increase neuromuscular excitability; high calcium can affect renal, gastrointestinal, neurologic, and cardiac function. Both require interpretation in clinical context. Excessive supplement intake can cause adverse effects and interactions; no dosing advice is provided.

Keep measured observations separate from `SYNTHETIC` fixtures. Synthetic values are test-only and must never be presented as patient/laboratory observations. Unknown provenance = `HOLD`.

## Cross-link policy
Potential evidence-linked conceptual references: bone/mineral, phosphate balance, kidney, intestine, PTH/vitamin D, muscle/heart, neuron, ER, mitochondria, vesicle, and cell-time rooms. Do not infer direct peptide binding, vesicle cargo transport, mitochondrial delivery, causal signaling, therapeutic effect, or disease mechanism without direct evidence.

## Hard exclusions
No calcium metal/salt synthesis or preparation, extraction/purification procedures, unverified supplement dosing/treatment, diagnosis from a single lab marker, clinical sample-handling protocols, or physical laboratory execution.

## Sources
- NIH ODS — [Calcium: Health Professional Fact Sheet](https://ods.od.nih.gov/factsheets/Calcium-HealthProfessional/)
- NCBI Bookshelf — [Physiology, Calcium](https://www.ncbi.nlm.nih.gov/books/NBK482128/)
- NCBI Bookshelf — [Calcium Homeostasis and Disorders](https://www.ncbi.nlm.nih.gov/books/NBK557683/)
- NCBI Bookshelf — [Ca2+ Signaling](https://www.ncbi.nlm.nih.gov/books/NBK27950/)
- RSC — [Calcium element information](https://periodic-table.rsc.org/element/20)
- PubChem — [Calcium Cation](https://pubchem.ncbi.nlm.nih.gov/compound/calcium_ion)

ADD MORE, NEVER ERASE. VERIFY BEFORE INTEGRATION. SIMULATION ONLY.


## Cross-link: N001 Ion & Trace Element Matrix

This source record is indexed by **N001-ION-MATRIX-001** at `research/ion-matrix/ION_TRACE_MATRIX.json`. The matrix connects this record with Mn, Fe2+, Zn2+, and Ca2+ while preserving each source record and its provenance. Matrix PR: [#34](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/34). Status: `CROSS_LINK_PENDING_MERGE`; the matrix and source record branches are separate until reviewed and merged.
