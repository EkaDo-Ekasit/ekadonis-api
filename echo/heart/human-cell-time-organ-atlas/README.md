# N001-HUMAN-CELL-TIME-ORGAN-ATLAS

EVENT = ADDITIONAL_RESEARCH_NODES_RECEIVED
MODE = SIMULATION_ONLY
VERSION = NO_VERSION
RULE = ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION = TRUE

## Purpose

A versionless, append-only research atlas linking human nuclear and mitochondrial genomes, mitochondrial-derived peptides, cellular energy and ion homeostasis, organelles, signaling, organ systems, laboratory observations, and biological time.

This directory is a research specification and evidence register. It is not a biological model validated for clinical use, a diagnostic instrument, a therapeutic protocol, a wet-lab execution record, or a live autonomous runtime.

## Room map

- `nodes.json`: canonical node inventory supplied by the owner, with normalized labels and evidence state.
- `crosslinks.json`: typed, directional and non-causal research relationships.
- `evidence-ledger.md`: public literature review, source disagreements and evidence limits.
- `time-model.json`: developmental, circadian, metabolic, immune, repair and aging time dimensions.
- `unknown-hold.md`: unresolved terms and blocked integrations.

## Core topology

`Genome / Epigenome → Transcript / Translation → Peptide & Protein → Organelle → Cell State → Tissue / Organ → Systemic Feedback`

Cross-links describe candidate biological relationships, not proven causal chains. Each link must retain its source, species, model, assay, time context and evidence grade.

## Important gene/peptide mapping

The 2023 comparative/evolutionary study describes Humanin and SHLP1–SHLP6 as mitochondrial-derived peptide ORFs located within MT-RNR2 (12S/16S naming must be interpreted carefully: MT-RNR2 is mitochondrial 16S rRNA); MOTS-c is located within MT-RNR1 (mitochondrial 12S rRNA). This mapping is supported by the source listed in the evidence ledger. A 2025 review table surfaced in the current search appears to assign Humanin/SHLPs to MT-RNR1, creating a source-level discrepancy; retain the discrepancy rather than silently harmonizing it. See the evidence ledger.

## Evidence vocabulary

- SOURCE_VERIFIED: claim directly supported by a cited public source within its stated scope.
- GITHUB_OBSERVED: file, branch, issue or commit observed in the repository.
- USER_REPORTED: supplied by the owner, not independently verified.
- SIMULATION_ONLY: conceptual or computational representation.
- PENDING: requires further verification.
- NOT_FOUND_IN_SCOPE: not found in the searched scope; not proof of non-existence.
- UNKNOWN_HOLD: unresolved identity, definition, provenance or mapping.

## Integration gates

SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD

No node is upgraded to verified merely because it was supplied by the owner. Association is not causation; preclinical evidence is not clinical validation; a biomarker is not organ function; simulation is not biological execution.

## Preservation

Original owner payload is retained in the initial event record. Additions must be appended or introduced as new files/records. Do not delete, overwrite, rename or assign a numbered version to the canonical owner payload. No clinical, therapeutic, diagnostic or execution claims are authorized by this atlas.

## Scope of this GitHub update

This commit creates a dedicated atlas room on `n001-bridge-live`. It does not rewrite every unrelated repository room, deploy a service, start a biological process, modify Supabase, send external messages, or change `main`.

## Additional organ-domain module

- [07 — Liver Knowledge Atlas](./07-liver-atlas/README.md): source-traceable human liver anatomy, cell ecosystem, zonation, blood/bile flow, metabolic functions and regeneration research. This is an additive module; the original six rooms retain their names and lineage.

## Additional organ-domain module

- [08 — Human Esophagus Knowledge Atlas](./08-esophagus-atlas/README.md): human esophageal wall histology, epithelial cell atlas, regional muscle composition, swallowing/peristalsis, sphincter physiology and mucosal immune interface. Additive; Liver Atlas and the six shared rooms remain preserved.

## Additional organ-domain module

- [09 — Human Large Intestine Knowledge Atlas](./09-large-intestine-atlas/README.md): cecum/colon/rectum/anal canal anatomy, crypt epithelial cells, two-layer mucus barrier, water/electrolyte and SCFA transport, microbiota and motility. Additive; earlier rooms and organ atlases remain preserved.

## Additional organ-domain module

- [10 — Human Kidney Tissue Knowledge Atlas](./10-kidney-atlas/README.md): renal cortex/medulla, nephron segments, glomerular filtration barrier, tubular cell populations, renal microvasculature, interstitium, immune niches and collecting system. Additive; six shared rooms and prior organ atlases remain preserved.
