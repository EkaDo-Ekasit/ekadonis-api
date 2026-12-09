# N001 HOMA-IR + HbA1c Integrated Metabolic Assessment

Date: 2026-12-09  
Mode: SIMULATION_ONLY  
Version: NO_VERSION  
Rule: ADD_MORE_NEVER_ERASE  
Status: SOURCE-ATTRIBUTED RESEARCH MODULE; SIX-ROOM CROSS-LINKS; NOT CLINICALLY VALIDATED

## Naming
User supplied: "HomoIR HbA1C". Normalized as **HOMA-IR + HbA1c**, the likely intended pairing. HOMA-IR means Homeostasis Model Assessment of Insulin Resistance. It is a calculated index, not a hormone receptor or a single hormone. The original wording is retained as provenance.

## HOMA-IR
The original HOMA model estimates basal insulin resistance and beta-cell function from fasting glucose and insulin concentrations (Matthews et al., 1985).

HOMA1-IR approximate formulas:
- With glucose in mmol/L: `HOMA1-IR = fasting insulin (µU/mL) × fasting glucose (mmol/L) / 22.5`
- With glucose in mg/dL: `HOMA1-IR = fasting insulin (µU/mL) × fasting glucose (mg/dL) / 405`

HOMA2 is an updated nonlinear computer model. It is not the same calculation as HOMA1; use the validated HOMA2 model/calculator and its documented inputs rather than substituting the HOMA1 approximation. HOMA-IR is a surrogate of basal physiology, not a direct euglycemic clamp measurement. Insulin assay non-harmonization, biological variation, fasting conditions, population and study design affect comparability. There is no universal HOMA-IR diagnostic cutoff.

Sources: [Matthews et al., 1985 / PMID 3899825](https://pubmed.ncbi.nlm.nih.gov/3899825/) · [Use and Abuse of HOMA Modeling](https://diabetesjournals.org/care/article-abstract/27/6/1487/22836) · [Insulin resistance biomarkers review (2024)](https://journals.sagepub.com/doi/full/10.1177/03000605241285550)

## HbA1c
HbA1c is glycated hemoglobin A and reflects weighted glycemic exposure over roughly 2–3 months, with stronger weighting of recent weeks. It depends on red-cell lifespan and turnover.

ADA 2026 diagnostic context for nonpregnant adults:
- Below prediabetes range: <5.7% (<39 mmol/mol)
- Prediabetes range: 5.7–6.4% (39–47 mmol/mol)
- Diabetes threshold: ≥6.5% (≥48 mmol/mol)

Use an NGSP-certified laboratory method traceable to the DCCT reference assay. In the absence of unequivocal hyperglycemia, confirm diagnosis with two abnormal results as specified by the guideline. [ADA Standards of Care 2026](https://doi.org/10.2337/dc26-s002)

IFCC/NGSP master equations:
- IFCC mmol/mol = 10.93 × NGSP % − 23.5
- NGSP % = 0.0915 × IFCC mmol/mol + 2.15
[IFCC master equations](https://www.ifcchba1c.org/GeneralInformation.aspx?I=8)

Hemoglobin variants can cause method-specific interference. Altered erythrocyte lifespan/turnover can distort HbA1c even when the assay itself is analytically sound. When the HbA1c–glycemia relationship is unreliable, use plasma glucose criteria for diagnosis and consider glycated albumin or fructosamine for selected monitoring contexts. [NGSP interference table](https://ngsp.org/interf.asp) · [Laboratory analysis guideline](https://doi.org/10.2337/dci23-0036)

## Joint interpretation
HOMA-IR and HbA1c are complementary but non-equivalent:
- HOMA-IR: fasting basal glucose–insulin homeostasis / estimated insulin resistance.
- HbA1c: weighted chronic glycemic exposure / hemoglobin glycation and red-cell biology.

A high HOMA-IR with normal HbA1c may be compatible with compensated insulin resistance; high values in both may be concordant metabolic signals; high HbA1c with a low/normal HOMA-IR may require consideration of postprandial hyperglycemia, beta-cell function, fasting limitations or HbA1c interference. These are hypothesis-generating patterns, not diagnoses.

## Six-room links
1. Genome & Epigenome: endocrine pancreas / erythrocyte and hemoglobin context; no unsupported gene claims.
2. Mitochondrial Peptide Atlas: identity firewall; neither HOMA-IR nor HbA1c is an MDP.
3. Energy & Ion Homeostasis: fasting glucose-insulin feedback and tissue insulin action.
4. Organelle & Vesicle Network: erythrocyte turnover and preanalytical/biological context only; no EV cargo inference.
5. Organ–Signal Network: pancreas, liver, skeletal muscle, adipose, fasting insulin/glucose and laboratory biomarkers.
6. Cell Time & Aging: fasting state, sample collection timing, red-cell lifespan and longitudinal interpretation.

## Safety and validation
Educational research architecture only. No patient-specific diagnosis, treatment or medication recommendation. No universal HOMA-IR cutoff. Do not conflate HOMA1 with HOMA2. HbA1c is unreliable in selected altered-RBC-turnover or hemoglobin-variant contexts. SIMULATION_ONLY; no wet-lab, analytical or clinical validation is claimed.
