# N001 — MAM Dynamic Equilibrium and ATP Reserve Capacity
Date: 2026-12-09
Mode: SIMULATION_ONLY
Version: NO_VERSION
Branch: n001-mam-mdei-atp-reserve-20261209
Rule: ADD_MORE_NEVER_ERASE
Parent branch: n001-bridge-live
Discussion: https://github.com/EkaDo-Ekasit/ekadonis-api/issues/122

## 1. Purpose
Establish a shared, time-resolved research contract for ER–mitochondria contact
architecture, calcium transfer, mitochondrial ATP production and cardiac-cell
workload adaptation. MDEI is a proposed composite research index. ATP Reserve
Capacity is a separate workload-reserve readout.

"Dynamic equilibrium" here means a context-dependent, time-varying functional
balance. It is not thermodynamic equilibrium, a universal set point, or a
validated clinical biomarker.

## 2. Four core variables
- D: distribution of ER–mitochondria membrane gap distances (nm), not only a
  single mean. Record quantiles, contact class, method and segmentation rule.
- A: contact area or contact fraction, with denominator explicit (e.g. contact
  area / mitochondrial outer-membrane surface area). Preserve absolute area too.
- C: mitochondrial Ca2+ transfer/uptake flux (amount/time/cell or normalized
  mitochondrial mass), distinguished from cytosolic or matrix Ca2+ concentration.
  Record peak, integral, pulse frequency, decay and compartment.
- P: ATP synthesis rate (amount/time/cell or normalized protein/cell count),
  distinguishing mitochondrial OXPHOS-linked ATP from glycolytic ATP where the
  assay supports it. ATP pool and OCR are not ATP synthesis rate.

Required context: species, model, tissue, cell type, cell state, substrate,
oxygenation, temperature, pacing/workload, assay, calibration, compartment,
normalization, event timestamp/timezone, replicate and uncertainty.

## 3. Proposed MDEI
Map each core dimension to a prespecified, context-specific suitability score
in [0,1]:
- S_D: suitability of the observed distance distribution for the stated
  biological context and assay.
- S_A: suitability of contact extent/area for that context, not "more is better".
- S_C: suitability of Ca2+ transfer dynamics relative to workload and calcium
  homeostasis; penalize both insufficient transfer and overload.
- S_P: adequacy of ATP supply relative to ATP demand and energy-state guardrails,
  not the largest absolute ATP rate.

MDEI = (S_D * S_A * S_C * S_P)^(1/4)

Equal weighting is a transparent initial convention, not an empirically fitted
weight set. Scores and calibration functions must be preregistered for each
cell/model/condition using independent reference data. Do not transfer a
cardiomyocyte calibration to neurons, renal cells or lymphatic endothelial cells.

If any required score is missing, uncalibrated, or non-comparable:
MDEI_STATUS = NOT_CALCULABLE. Do not impute, silently reweight, or report a
partial score as the full index. Always publish all four component scores
beside the composite. Report uncertainty and sensitivity to score functions.

## 4. ATP Reserve Capacity (separate companion metric)
ATP Reserve Capacity (ARC) is defined operationally as:
ARC = J_ATP,max_workload - J_ATP,basal

Both rates must be direct or validated ATP synthesis-rate estimates from the
same preparation, assay platform, cell/protein normalization, substrate and
oxygen conditions, with a defined physiological workload protocol. Report
absolute ARC and, only when basal rate is nonzero and comparability is valid,
fractional reserve = ARC / J_ATP,basal.

Do not equate ARC with:
- spare respiratory capacity (maximal OCR - basal OCR);
- ATP concentration/pool or ATP/ADP ratio;
- ATP consumption rate;
- uncoupler-driven maximal OCR (uncoupling disrupts ATP-synthesis coupling);
- phosphocreatine reserve without explicit conversion/model validation.

Maximal workload must be defined as a viable, assay-validated physiological
challenge. If ATP synthesis rate is not measured, ARC = NOT_MEASURED.

## 5. Dynamic protocol
Use shared event phases:
BASELINE -> WORKLOAD_PERTURBATION -> RESPONSE -> WASHOUT_STOP -> RECOVERY.

Measure D/A at structural timepoints appropriate to the method; record C and P
with sufficient temporal resolution to capture calcium transients and ATP
response. Add workload, pacing, oxygen/substrate, temperature and recovery
metadata. Do not assume all modalities can be sampled simultaneously.

## 6. Interpretation and guardrails
- Contact abundance alone does not establish functional coupling.
- MAM spacing is heterogeneous and context-dependent; literature ranges are
  descriptive, not universal target values.
- Calcium is a signal/regulator, not ATP fuel. Excess mitochondrial Ca2+ can
  impair membrane potential, increase ROS and promote permeability transition.
- ATP pool != ATP flux; OCR != ATP synthesis rate; ATP production != ATP available.
- A high MDEI does not prove causality, health, clinical benefit or survival.
- A low ARC may reflect substrate, oxygen, assay, cell viability or workload
  constraints; interpret with controls and orthogonal readouts.
- Separate human, animal and cell-culture evidence; no cross-species pooling
  without an explicit harmonization plan.
- No patient-level inference, diagnosis, treatment, wet-lab execution or
  clinical validation is claimed by this repository module.

## 7. Cross-room routing
01 Genome & Epigenome: gene/protein identity, species, isoform and provenance.
02 Mitochondrial Peptides: keep MDP claims separate from MAM mechanisms.
03 Energy & Ion Homeostasis: Ca2+, ATP/ADP, phosphate, NADH, respiration, ARC.
04 Organelle & Vesicle: ER morphology, MAM geometry, contact proteins, autophagy.
05 Organ–Signal: tissue-specific links and cardiac workload context.
06 Cell Time & Aging: event time, circadian phase, perturbation and recovery.

## 8. Evidence anchors
- Bui & Santerre (2025), MAM molecular organization and function:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC12767778/
- Cardiovascular ER–mitochondria crosstalk review (2025):
  https://pmc.ncbi.nlm.nih.gov/articles/PMC12329649/
- Cardiac SR–mitochondria contacts review (2025):
  https://pubmed.ncbi.nlm.nih.gov/41294815/
- Mitochondrial calcium exchange review:
  https://pmc.ncbi.nlm.nih.gov/articles/PMC8816638/
- Csordas et al. (2010), local calcium microdomains:
  https://doi.org/10.1016/j.molcel.2010.06.029
- RTN4/GRP75/ERLIN2, contact sites and mtDNA replication (2026):
  https://pmc.ncbi.nlm.nih.gov/articles/PMC13109723/

## 9. Validation status
This branch defines research metadata, equations and governance only.
No experimental MAM geometry, Ca2+ flux, ATP synthesis-rate or ARC dataset was
supplied or analyzed. MDEI and ARC remain PROPOSED / NOT_VALIDATED.
Structural software validation, if added, validates file/schema consistency
only; it does not validate biological truth.


## Additional cardiac evidence anchors — 2026-12-09 refresh

- Tang et al. (2026), *Dynamic imbalance of mitochondria-associated ER membranes in cardiovascular disease*: https://doi.org/10.3389/fcell.2026.1931748. Context-dependent MAM changes link Ca2+ transfer, ROS, mitochondrial potential, ATP production and cell fate; review-level synthesis, not a universal target range.
- *Role of cardiac ion pumps, channels, and exchangers on regulation of mitochondrial bioenergetics* (2026): https://doi.org/10.1152/ajpcell.00305.2026. Describes how mitochondrial Ca2+ overload can impair ΔΨm/ΔpH, redox state and ATP synthesis, and contribute to mPTP opening and cell death.
- *Cardiac SR-Mitochondria Contacts—Impact on Cardiac Physiology and Mitochondrial Fitness* (2025): https://pmc.ncbi.nlm.nih.gov/articles/PMC12651723/. Cardiac SR–mitochondria contact composition and function are tissue-specific; avoid transferring liver/brain calibration to cardiomyocytes.
- Balderas et al. (2024), *Mitochondrial Calcium Regulation of Cardiac Metabolism in Health and Disease*: https://doi.org/10.1152/physiol.00014.2024. Physiological Ca2+ supports NADH/ATP generation; insufficient uptake and overload have distinct consequences.

These sources strengthen the rationale for context-specific MDEI component calibration. They do not validate the proposed MDEI equation or provide a measured ARC for the user's system.
