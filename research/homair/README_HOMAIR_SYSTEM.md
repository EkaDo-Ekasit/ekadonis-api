# N001 HOMA-IR Research System

Date: 2026-12-09  
Mode: SIMULATION_ONLY · Version: NO_VERSION · Rule: ADD_MORE_NEVER_ERASE

## Scope and identity
HOMA-IR means **Homeostasis Model Assessment of Insulin Resistance**. It is a calculated surrogate index derived from paired fasting plasma glucose and insulin. It is not a hormone, receptor, gene, direct clamp measurement, or diagnostic criterion for diabetes.

This standalone module separates the HOMA-IR component already present in the combined HOMA-IR + HbA1c module. Canonical node IDs are reused; no duplicate nodes are created. HbA1c remains a distinct complementary measure of chronic glycemic exposure.

## HOMA1-IR
The commonly used linear approximation is:

- Glucose in mmol/L: `HOMA1-IR = fasting insulin (µU/mL) × fasting glucose (mmol/L) / 22.5`
- Glucose in mg/dL: `HOMA1-IR = fasting insulin (µU/mL) × fasting glucose (mg/dL) / 405`

These are HOMA1 approximations, not HOMA2 equations. Oxford notes the linear approximation may differ from the computer-calculated original model, especially at more extreme glucose and insulin values. [Oxford HOMA FAQ](https://www.rdm.ox.ac.uk/about/our-facilities-and-units/DTU/software/homa/faq) · [Use and Abuse of HOMA Modeling](https://diabetesjournals.org/care/article/27/6/1487/22836)

## HOMA2
HOMA2 is an updated nonlinear computer model. It is not valid to calculate HOMA2 by simply applying the HOMA1 formula. Use the model's official documented calculator and input conventions. [Oxford HOMA2 Calculator v2.2.4](https://process.innovation.ox.ac.uk/software/p/2112/homa2-calculator/1)

## Physiology and interpretation
The model describes basal feedback among pancreatic beta-cell insulin secretion, hepatic glucose production/insulin action and peripheral insulin action. HOMA is particularly informative about basal/hepatic insulin resistance; it does not directly measure dynamic skeletal-muscle glucose uptake or tissue-specific insulin action. HOMA-derived beta-cell function is model-based, not direct histology or a dynamic stimulation test.

There is **no universal HOMA-IR cutoff**. Oxford explicitly states there is no absolute value for HOMA indices. Results depend on population, assay, age, body composition, disease state and study design. Insulin assays can show substantial inter-method variability despite claimed traceability, so record assay manufacturer/platform and avoid treating results from different assays as directly interchangeable. [Insulin assay comparability study (2025)](https://pubmed.ncbi.nlm.nih.gov/40802520/)

## Input and provenance contract
Require paired fasting plasma glucose and insulin. Store source values and derived values separately with units, specimen type, fasting duration, collection date/time/timezone, insulin assay platform, calibration/traceability, and relevant illness/medication context when available. Never silently mix units or nonfasting values.

## Clinical boundary
HOMA-IR is not a diabetes diagnostic test and must not independently diagnose diabetes/prediabetes or guide treatment. ADA 2026 diagnosis uses A1C and/or plasma-glucose criteria (fasting plasma glucose, 2-hour OGTT, or random glucose with classic symptoms/crisis) and requires confirmation when hyperglycemia is not unequivocal. [ADA Standards of Care 2026](https://doi.org/10.2337/dc26-s002)

## Six-room integration
1. Genome/Epigenome: pancreatic beta-cell/endocrine context; no unsupported gene claims.
2. Mitochondrial Peptide: explicit firewall—HOMA-IR is not an MDP and does not establish mitochondrial origin.
3. Energy/Ion: fasting glucose-insulin feedback and insulin action.
4. Organelle/Vesicle: no unsupported EV/exosome cargo claims.
5. Organ/Signal: pancreas, liver, skeletal muscle, adipose tissue and assay context.
6. Cell Time/Aging: fasting state, sample timing, longitudinal assay consistency and biological context.

## Validation
Repository validation checks schema, formula/unit documentation, node/source references and six-room crosslinks only. It does not validate biological truth, insulin assay performance, clinical cutoffs or patient outcomes. SIMULATION_ONLY; no wet-lab or clinical validation.
