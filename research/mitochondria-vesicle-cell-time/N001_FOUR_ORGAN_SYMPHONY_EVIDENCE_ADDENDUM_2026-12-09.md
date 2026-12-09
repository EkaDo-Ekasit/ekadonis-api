# N001 Four-Organ Symphony — External Evidence Reconciliation Addendum
Date: 2026-12-09 (Asia/Bangkok)
Record: N001-FOUR-ORGAN-SYMPHONY-EVIDENCE-ADDENDUM-2026-12-09
Parent: research/mitochondria-vesicle-cell-time/N001_FOUR_SYSTEM_12_RECIPROCAL_CROSSTALK_MATRIX_NO_VERSION.md
Mode: RESEARCH_ONLY / SIMULATION_ONLY
Version: NO_VERSION
Policy: ADD_MORE_NEVER_ERASE
Branch: n001-bridge-live

## 1. Purpose and relationship to existing work

This addendum supplements, and does not replace, the existing Four-System
12 Reciprocal Inter-Organ Crosstalk Matrix, its JSON edge/review register,
and N001_TIME_SERIES_DATA_SCHEMA.json. The canonical matrix already defines
12 directed biological edges and 12 separate directed data/provenance reviews.
All 12 reviews remain PENDING unless a later, attributable review record says
otherwise. This addendum is not a second matrix and does not promote any review.

## 2. Integrated physiological synthesis

The four systems are coupled through several distinct communication media:

1. HEART — pressure generation, cardiac output, perfusion, venous pressure,
   cardiac afferent signals and cardiac lymphatic drainage.
2. BRAIN — central autonomic integration, sympathetic/parasympathetic output,
   baroreflex processing, thirst/osmolality regulation and neuroendocrine
   control.
3. KIDNEY — renal perfusion and autoregulation, filtration, tubular transport,
   renin release, electrolyte/osmolality control and local interstitial
   clearance.
4. LYMPHATIC — collection of interstitial fluid, macromolecules and immune
   cells; local organ drainage; return of lymph to venous circulation; and
   immune surveillance.

Three coupled but non-interchangeable layers are required:
- HEMODYNAMIC: cardiac output, arterial/venous pressure, renal perfusion,
  capillary filtration and organ perfusion.
- NEURAL_ENDOCRINE: baroreflex, autonomic outflow, renal nerves, RAAS,
  vasopressin, natriuretic peptides and context-specific inflammatory signals.
- INTERSTITIAL_LYMPHATIC: local interstitial pressure/composition, lymph
  formation and drainage, immune-cell traffic and venous return.

ATP is a fourth, intracellular energetic layer, not a circulating inter-organ
currency. Each sampled cell/tissue has local ATP production and consumption.
ATP concentration/pool, ATP turnover/flux, oxygen consumption and glycolytic
rate are different measurements and must not be substituted for one another.
Lymph is not an ATP delivery route between organs.

## 3. External source reconciliation

The following peer-reviewed sources add independent support or useful
qualification to existing edges. They are supplementary sources, not proof
that every mechanism is equally established in humans.

- SRC_RENAL_LYMPHATICS_DONNAN_2021
  Donnan MD, Kenig-Kozlovsky Y, Quaggin SE. "The lymphatics in kidney health
  and disease." Nature Reviews Nephrology 17, 655–675 (2021).
  DOI: https://doi.org/10.1038/s41581-021-00438-y
  Supports renal lymphatic roles in interstitial fluid and immune-cell
  clearance; notes that lymphangiogenesis can be protective or can amplify
  inflammation/fibrosis depending on context.

- SRC_RENAL_LYMPHATIC_DYNAMICS_SHELTON_2020
  Shelton EL et al. "Renal lymphatic vessel dynamics." American Journal of
  Physiology-Renal Physiology 319(6) (2020).
  DOI: https://doi.org/10.1152/ajprenal.00322.2020
  Supports renal lymphatic drainage of excess interstitial fluid, solutes,
  macromolecules and cells; highlights limited knowledge of regulatory
  pathways and the importance of pressure, endothelial, neuronal and ion
  channel influences.

- SRC_LYMPHATIC_KIDNEY_DISEASE_BAKER_2023
  Baker ML, Cantley LG. "The Lymphatic System in Kidney Disease."
  Kidney360 4(6), e841–e850 (2023).
  DOI: https://doi.org/10.34067/KID.0000000000000120
  Supports lymphatic drainage and immune surveillance as linked but distinct
  functions; describes how heart-failure-related venous pressure can impair
  lymphatic clearance and contribute to edema/cardiorenal dysfunction.

- SRC_HEART_FAILURE_LYMPHATIC_JACC_2021
  "Pathophysiology of the Lymphatic System in Patients With Heart Failure:
  JACC State-of-the-Art Review." JACC (2021).
  DOI: https://doi.org/10.1016/j.jacc.2021.05.021
  Supports a feedback model in which elevated venous pressure impedes
  lymphatic drainage, interstitial edema affects organ function, and renal
  dysfunction can worsen fluid retention. This is a pathophysiological
  synthesis, not a universal causal sequence for every patient.

- SRC_AUTONOMIC_CARDIAC_HAFEZ_2025
  Hafez OA, Chang RB. "Regulation of Cardiac Function by the Autonomic
  Nervous System." Physiology 40(3) (2025).
  DOI: https://doi.org/10.1152/physiol.00018.2024
  Supports multi-level cardiac autonomic regulation, including sensory,
  sympathetic, parasympathetic and intrinsic cardiac neural circuits.

- SRC_BRAIN_HEART_AXIS_VALENZA_2025
  Valenza G, Matić Z, Catrambone V. "The brain–heart axis: integrative
  cooperation of neural, mechanical and biochemical pathways."
  Nature Reviews Cardiology 22, 537–550 (2025).
  DOI: https://doi.org/10.1038/s41569-025-01140-3
  Supports bidirectional brain-heart communication through neural,
  mechanical and biochemical pathways. This source is already present in
  the canonical matrix; it is restated here only to show its role in the
  integrated synthesis, not registered as a duplicate source.

## 4. Cross-system interpretation

- HEART ↔ BRAIN: beat-to-beat neural and mechanical feedback; cerebral
  perfusion and autonomic output must be measured as distinct variables.
- HEART ↔ KIDNEY: perfusion, venous congestion, natriuretic peptides,
  RAAS/SNS and volume/electrolyte feedback; avoid one-direction-only models.
- HEART ↔ LYMPHATIC: cardiac interstitial drainage and immune traffic;
  increased venous pressure may reduce lymphatic return.
- BRAIN ↔ KIDNEY: autonomic renal efferents, renal sensory afferents,
  vasopressin, thirst and osmolality regulation.
- BRAIN ↔ LYMPHATIC: distinguish glymphatic/CSF movement within CNS
  compartments from meningeal lymphatic vessel drainage and immune traffic.
- KIDNEY ↔ LYMPHATIC: renal cortical/interstitial fluid, proteins, solutes
  and immune-cell drainage; net effect of lymphatic remodelling is
  context-dependent.

## 5. Time and data contract

Preserve the existing time-series schema. Never collapse these separate axes:
- source/event time;
- observation/recorded time;
- ingestion time;
- relative time since defined perturbation;
- circadian/zeitgeber phase;
- developmental stage and chronological age.

Retain original timezone and source timestamp. Late-arriving observations
append with their original event time and a separate ingestion time.
Do not auto-align mismatched timestamps or infer simultaneity from nearby
recorded times.

For comparisons, require matching or explicitly modelled species, tissue,
cell identity, compartment, assay, units, normalization, sampling phase,
perturbation and quality status. Missing assays remain MISSING or HOLD;
do not impute a measured value.

## 6. Review and validation state

- Existing directed edge register: 12 edges; retained unchanged.
- Existing reciprocal data/provenance review register: 12; ALL PENDING.
- Existing time-series schema: retained unchanged.
- New source references in this addendum: 5 supplementary unique sources;
  1 existing brain-heart source cited contextually, not duplicated.
- Primary organ assays: NOT PROVIDED in this addendum.
- Raw multi-organ time-series: NOT PROVIDED.
- Independent reciprocal reviewers: NOT ASSIGNED.
- Biological causality and clinical validation: NOT ESTABLISHED.

A review may assess source provenance, timeline, species, cell identity,
compartment, assay method, units and comparability. A metadata review does
not certify causal physiology or clinical utility.

## 7. Research gaps / next gates

1. Obtain primary organ-specific datasets and assay methods for each system.
2. Validate time origins, sample matching, species and developmental stage.
3. Separate local cellular ATP pool/turnover from systemic oxygen and substrate
   delivery.
4. Add cardiac and renal lymphatic measurements only where the study actually
   reports them.
5. Evaluate disease-state feedback separately from healthy baseline physiology.
6. Require independent review of each of the 12 directed data/provenance
   records before any integration-ready status.

## 8. Governance

USER_PROVIDED != VERIFIED
ASSOCIATION != CAUSATION
PRECLINICAL != CLINICAL
ATP_POOL != ATP_FLUX
LYMPH != INTERORGAN_ATP_TRANSPORT
UNKNOWN_SOURCE = HOLD
SIMULATION != BIOLOGICAL_EXECUTION
ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION
NO_AUTOMATIC_APPROVAL

This is a literature-grounded documentary synthesis only. No experiment,
clinical assessment, live biological monitoring, database migration,
external synchronization or autonomous room-wide fanout was performed.
