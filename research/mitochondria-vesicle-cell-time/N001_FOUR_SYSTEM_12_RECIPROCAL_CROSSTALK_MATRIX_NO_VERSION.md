# N001 — FOUR-SYSTEM 12 RECIPROCAL INTER-ORGAN CROSSTALK MATRIX
Date: 2026-12-09
Mode: SIMULATION_ONLY
Version: NO_VERSION
Branch: n001-bridge-live
Rule: ADD_MORE_NEVER_ERASE

## Purpose
Integrate HEART, BRAIN, KIDNEY and LYMPHATIC as a bidirectional, time-resolved
organ communication network. Four systems produce 6 unordered pairs and 12
directed biological edges. A separate 12-entry directed review register
records whether each system has reviewed the other three systems' metadata.

## Evidence-led interpretation
The heart–brain axis is bidirectional through neural, mechanical and biochemical
pathways. The heart–kidney axis includes hemodynamic, neurohormonal, endocrine
and inflammatory routes. Cardiac lymphatics contribute to myocardial fluid,
waste and immune-cell drainage. The kidney–brain axis includes renal efferent
and afferent neural signalling plus systemic metabolic and inflammatory routes.
The brain–lymphatic connection includes glymphatic/CSF transport and meningeal
lymphatic drainage. Renal lymphatics participate in local interstitial-fluid,
protein and immune-cell handling.

These edges are not equally mature. Directly described physiology is separated
from emerging or context-dependent effects. The evidence grade is a project-local
screening label, not formal GRADE and not a clinical evidence rating.

## Twelve directed edges

| ID | Direction | Main pathways | Evidence status |
|---|---|---|---|
| X12-01 | HEART → BRAIN | Cardiac afferents/baroreflex, cerebral perfusion, humoral and inflammatory signals | Established physiology; mechanism context-dependent |
| X12-02 | BRAIN → HEART | Sympathetic/parasympathetic control, HPA/neurohumoral and neuroimmune signalling | Established physiology; mechanism context-dependent |
| X12-03 | HEART → KIDNEY | Cardiac output, renal perfusion, venous congestion, ANP/BNP | Established cardiorenal axis |
| X12-04 | KIDNEY → HEART | RAAS/SNS, volume/electrolytes, FGF23/Klotho, uremic solutes and inflammation | Established axis; mediator-specific uncertainty |
| X12-05 | HEART → LYMPHATIC | Cardiac interstitial fluid/waste/immune drainage; cardiac lymphatic remodelling | Direct cardiac-lymphatic evidence |
| X12-06 | LYMPHATIC → HEART | Drainage, immune-cell traffic, myocardial edema, collagen/lipid handling | Local axis supported; systemic causality not established |
| X12-07 | BRAIN → KIDNEY | Central autonomic efferents, vasopressin, thirst/osmolality regulation | Established neurohumoral control |
| X12-08 | KIDNEY → BRAIN | Renal sensory afferents, uremic solutes, osmolality and inflammation | Bidirectional axis supported; many human causal links limited |
| X12-09 | BRAIN → LYMPHATIC | Glymphatic/CSF-to-meningeal lymphatic drainage; antigen/solute transport | Supported CNS drainage axis; methods and translation evolving |
| X12-10 | LYMPHATIC → BRAIN | Meningeal lymphatic immune surveillance and antigen/immune-cell traffic | Emerging neuroimmune link; effects context-dependent |
| X12-11 | KIDNEY → LYMPHATIC | Renal interstitial fluid/protein/cytokine/immune-cell drainage; injury-associated lymphangiogenesis | Supported renal lymphatic physiology |
| X12-12 | LYMPHATIC → KIDNEY | Local drainage and interstitial clearance; lymphatic remodelling may alter inflammation/fibrosis | Local role supported; net effect context-dependent |

See the JSON companion for edge-level readouts, source IDs and limitations.

## Time-series coupling
Use the common event phases:
BASELINE → PERTURBATION → RESPONSE → WASHOUT_STOP → RECOVERY.

Every event must retain study, sample, replicate, condition, system, tissue/cell
identity, event time, recorded time, timezone, relative time, declared time
origin, circadian/zeitgeber context where available, measurement method, unit,
compartment, normalization, quality and provenance.

Recommended local readout families:
- HEART: HR, BP, cardiac output, Ca2+ transient, force/relaxation, PCr/ATP,
  ATP turnover, OCR and corrected glycoPER.
- BRAIN: firing/synaptic output, EEG or defined neural activity, cerebral
  perfusion, autonomic activity, cell-resolved ATP/ADP, CSF/solute clearance.
- KIDNEY: renal blood flow, GFR context, segment-specific Na+ transport,
  Na+/K+-ATPase workload, oxygen cost, renin/aldosterone and osmolality.
- LYMPHATIC: lymph flow, drainage tracer clearance, interstitial fluid,
  LEC identity/state, migration, vessel density and immune-cell traffic.

These are candidate variables, not a mandatory universal assay panel. Choose
timepoints and sampling intervals per model and validated assay kinetics. Keep
circadian phase distinct from time since perturbation.

## Twelve directed reciprocal reviews
The governance register contains 12 reviews: HEART reviews BRAIN/KIDNEY/LYMPHATIC;
BRAIN reviews HEART/KIDNEY/LYMPHATIC; KIDNEY reviews HEART/BRAIN/LYMPHATIC;
LYMPHATIC reviews HEART/BRAIN/KIDNEY.

Statuses are PENDING, APPROVE, REVISE or HOLD. APPROVE is restricted to
timeline, provenance, cell identity, units and comparability. It does not
certify a biological claim. A system is ready for integrated synthesis only
after it has submitted all three outgoing reviews and received three incoming
APPROVE results. Any HOLD blocks integration. REVISE requires a linked,
append-only correction.

## Six-room routing
- Room 01 Genome & Epigenome: cell identity, species, tissue and mediator provenance.
- Room 02 Mitochondrial Peptide: only source-supported MDP links; no inferred cargo.
- Room 03 Energy & Ion Homeostasis: local ATP/ADP, ion transport and workload.
- Room 04 Organelle & Vesicle: EV cargo only after characterization.
- Room 05 Organ–Signal: all 12 directed inter-organ links.
- Room 06 Cell Time & Aging: common time axis, circadian and recovery metadata.

## Critical firewalls
- ATP pool is not ATP flux; OCR alone is not ATP synthesis rate.
- ECAR is not glycolysis-specific; prefer corrected PER/glycoPER and orthogonal
  flux evidence.
- Lymph is not an ATP delivery route between organs. ATP production/use remains
  local to the cells being studied.
- Structural links and co-occurrence do not establish causality.
- Brain glymphatic transport and meningeal lymphatic drainage are distinct
  anatomical processes.
- Renal lymphangiogenesis can be context-dependent; do not label it universally
  protective or harmful.
- No patient-level inference, diagnosis, treatment or clinical validation.

## Source register
- SRC_BRAIN_HEART_2025: The brain–heart axis: integrative cooperation of neural, mechanical and biochemical pathways (2025) — https://www.nature.com/articles/s41569-025-01140-3
- SRC_BRAIN_HEART_2026: Bidirectional brain–heart interactions in health and disease (2026) — https://www.nature.com/articles/s41582-025-01180-w
- SRC_HEART_KIDNEY_2025: Inter-organ crosstalk: The kidney's role in systemic health and disease (2025) — https://onlinelibrary.wiley.com/doi/full/10.1111/joim.70015
- SRC_HEART_KIDNEY_2026: The Heart–Kidney Axis in Heart Failure and Chronic Kidney Disease (2026) — https://pmc.ncbi.nlm.nih.gov/articles/PMC13604364/
- SRC_CARDIAC_LYMPHATICS_2026: Cardiac lymphatic dysfunction and repair in cardiovascular disease (2026) — https://www.nature.com/articles/s41569-026-01271-1
- SRC_LEC_METABOLISM_2024: The role of lymphatic endothelial cell metabolism in lymphangiogenesis and disease (2024) — https://www.frontiersin.org/journals/cardiovascular-medicine/articles/10.3389/fcvm.2024.1392816/full
- SRC_RENAL_NERVES_2025: Renal nerves in physiology, pathophysiology and interoception (2025) — https://www.nature.com/articles/s41581-024-00893-3
- SRC_KIDNEY_BRAIN_2026: Afferent Renal Nerves Extend the Landscape of the Kidney-Brain Axis in Health and Disease (2026) — https://pubmed.ncbi.nlm.nih.gov/42970315/
- SRC_CSF_LYMPHATICS_2025: Cerebrospinal fluid draining lymphatics in health and disease: advances and controversies (2025) — https://www.nature.com/articles/s44161-025-00705-2
- SRC_MENINGEAL_LYMPHATICS_2025: Role of meningeal lymphatic vessels in brain homeostasis (2025) — https://pubmed.ncbi.nlm.nih.gov/40612953/
- SRC_RENAL_LYMPHATICS_2024: Lymphatic System and the Kidney: From Lymphangiogenesis to Renal Inflammation and Fibrosis Development (2024) — https://pmc.ncbi.nlm.nih.gov/articles/PMC10932264/

## Current state
All 12 directed review entries are PENDING. This is a literature-grounded
architecture and schema extension only. No experiment was run and no measured
time-series data were supplied. No automatic cross-system approval is asserted.

 
## Append-only local cellular energy mechanism pointer — 2026-12-09

The HEART cardiomyocyte readout family may link to the proposed [MAM Dynamic Equilibrium module](N001_MAM_DYNAMIC_EQUILIBRIUM_NO_VERSION.md) for cell-local ER/SR–mitochondria geometry, Ca2+ transfer, ATP synthesis-rate and ATP Reserve Capacity. This is a cell/organelle mechanism pointer, not an additional inter-organ ATP transport edge. ATP is produced and consumed locally; lymph is not an ATP delivery route. Brain, kidney and lymphatic cell contexts require their own calibration and evidence; cardiac score functions must not be transferred across tissues. Discussion: https://github.com/EkaDo-Ekasit/ekadonis-api/issues/122.
