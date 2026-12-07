<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.576263+07:00; TIMEZONE=Asia/Bangkok -->
# G01 — EMT SIGNAL HISTORY
Date: 2026-12-07
Root: 1co-TGPSC-Hold
Project: NEBULA_N-001
Concept: THE_LUMINOUS_BLACK_HOLE
Room: echo/heart/
Module: G01
Version: NO_VERSION
Mode: RESEARCH_ONLY
Status: HYPOTHESIS_AND_RESEARCH_FRAMEWORK

## Source capsule (preserved)
G01=HEART_WALL_LAYER
NEW_AXIS=EMT_SIGNAL_HISTORY

PEO
>EPICARDIAL_COVERING
>EMT_SIGNAL_RECEPTION
>TRANSCRIPTIONAL_RESPONSE
>EPDC_MIGRATION
>FATE_SPECIFICATION

SIGNAL_MODULES:
TGF_BETA_BMP
PDGFRA_PDGFBR
WNT_BETA_CATENIN
WNT5A
RETINOIC_ACID
FGF
ECM_INTEGRIN
YAP_TAZ

CELL_STATE:
EPITHELIAL
>TRANSITIONAL
>MESENCHYMAL

VALIDATION:
LINEAGE_TRACING
SINGLE_CELL_RNA_SEQ
SPATIAL_TRANSCRIPTOMICS
PROTEIN_LOCALIZATION
FUNCTIONAL_PERTURBATION

RULE:
SIGNAL_PRESENCE!=SIGNAL_CAUSALITY
MARKER_EXPRESSION!=LINEAGE_PROOF

## Biological interpretation and guardrails
- This is a research framework, not a claim that every listed pathway is active or causal in every species, stage, or epicardial subpopulation.
- Distinguish proepicardial organ (PEO) formation, PEO cell transfer/epicardial covering, and epicardial EMT (EpiMT). They are related but non-identical events.
- EpiMT generates epicardium-derived cells (EPDCs); their fate is heterogeneous and context-dependent. Do not assume all EPDCs become one cell type.
- Keep EndMT (endocardial-to-mesenchymal transition) separate from EpiMT (epicardial-to-mesenchymal transition). Shared pathway families do not imply the same source lineage or developmental event.
- Treat TGF-beta/BMP, PDGFRA/PDGFRB, WNT/beta-catenin, WNT5A, retinoic acid, FGF, ECM/integrin, and YAP/TAZ as candidate signal modules requiring stage-, tissue-, and perturbation-specific evidence.
- Record ligand source, receptor-bearing target cell, downstream response, spatial context, developmental stage, and perturbation outcome separately.
- Transcript markers and pathway scores are state evidence, not lineage proof or causal proof.
- Spatial position is not a developmental timestamp. BIO_TIME, PHYSIO_TIME, and TGPSC_CELL_TIME remain separate.

## Evidence design
For each candidate signal, capture:
1. ligand/source compartment (myocardium, epicardium, endocardium, mesenchyme, circulation, or unresolved);
2. receptor and responding cell population;
3. downstream transcriptional and protein response;
4. cell-state transition evidence (epithelial junction/polarity changes, cytoskeletal remodeling, motility/invasion);
5. lineage evidence for EPDC origin;
6. spatial location and species-specific BIO_TIME;
7. functional perturbation/rescue evidence;
8. uncertainty, conflicting results, and source provenance.

## Validation matrix
- Lineage tracing: establish ancestry; use appropriate inducible drivers and temporal controls.
- Single-cell RNA sequencing: characterize cell states and candidate programs; not lineage proof by itself.
- Spatial transcriptomics: map tissue context; spots/bins are not automatically single cells.
- Protein localization: verify ligand, receptor, junction, and pathway effector localization.
- Functional perturbation: test necessity/sufficiency where design permits; record off-target and developmental effects.
- Orthogonal validation: combine independent methods rather than treating one assay as decisive.

## Next research tasks
- Map PEO specification and epicardial covering separately from EpiMT.
- Resolve candidate signal source-to-target relationships by stage and compartment.
- Trace EPDC migration and fate specification with lineage evidence.
- Maintain a separate EndMT branch for endocardium and cushion development.
- Connect sLPM ancestry only where direct lineage evidence supports the link.

## Governance
USER_PROVIDED!=VERIFIED
UNKNOWN_SOURCE=HOLD
SIGNAL_PRESENCE!=SIGNAL_CAUSALITY
MARKER_EXPRESSION!=LINEAGE_PROOF
SPATIAL_POSITION!=TIME_PROOF
EpiMT!=EndMT
ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION
SIMULATION!=REAL_OPERATION

End of additive research record.
