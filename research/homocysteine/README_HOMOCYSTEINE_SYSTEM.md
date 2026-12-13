# Total Homocysteine (tHcy) Research System

- Record: `N001-HOMOCYSTEINE-SYSTEM-001`
- Mode: `SIMULATION_ONLY`
- Version: `NO_VERSION`
- Rule: `ADD_MORE_NEVER_ERASE`
- Status: source-attributed literature synthesis; six-room cross-links; not clinically validated.

## Core biology
Homocysteine is a sulfur-containing intermediate in methionine metabolism. Its two major disposal routes are remethylation to methionine and transsulfuration toward cystathionine/cysteine. Remethylation depends on 5-methyltetrahydrofolate and vitamin B12-dependent methionine synthase (MTR); MTHFR generates 5-MTHF and MTRR supports methionine synthase cofactor regeneration. Transsulfuration begins with CBS and is vitamin B6-dependent; riboflavin (B2) is relevant to MTHFR cofactor biology.

## Laboratory contract
Use total homocysteine (tHcy), not free homocystine. Record specimen (plasma/serum), units (commonly µmol/L), assay/method, local age-appropriate reference interval, collection time and cell-separation time. The 2026 remethylation guideline recommends plasma centrifugation within one hour and storage at +4°C or frozen until analysis. Follow the performing laboratory's own validated handling and stability instructions; delayed cell separation can artifactually raise results.

## Interpretation guardrails
- Interpret elevated tHcy with folate, B12, B6, renal function, age, smoking, thyroid status, diet, medications and clinical context.
- MMA can help distinguish B12-related functional deficiency from folate deficiency, but is not a stand-alone diagnosis.
- Consider methionine, folate, B12, holotranscobalamin, MMA and creatinine/cystatin C when clinically indicated, especially in suspected remethylation disorders.
- There is no universal tHcy cutoff for this project; use the assay's local reference interval and age context.
- Cardiovascular association/mechanisms do not establish causality or prove that lowering tHcy prevents events in unselected populations.
- tHcy alone does not diagnose vitamin deficiency, homocystinuria, kidney disease, thrombosis or cardiovascular disease.
- This is not a treatment protocol; do not recommend folate-only correction without considering B12 status.

## Six-room integration
- Room 01: `echo/heart/human-cell-time-organ-atlas/01-genome-epigenome-atlas/HOMOCYSTEINE_CROSSLINKS_20261209.json`
- Room 02: `echo/heart/human-cell-time-organ-atlas/02-mitochondrial-peptide-atlas/HOMOCYSTEINE_CROSSLINKS_20261209.json`
- Room 03: `echo/heart/human-cell-time-organ-atlas/03-energy-ion-homeostasis/HOMOCYSTEINE_CROSSLINKS_20261209.json`
- Room 04: `echo/heart/human-cell-time-organ-atlas/04-organelle-vesicle-network/HOMOCYSTEINE_CROSSLINKS_20261209.json`
- Room 05: `echo/heart/human-cell-time-organ-atlas/05-organ-signal-network/HOMOCYSTEINE_CROSSLINKS_20261209.json`
- Room 06: `echo/heart/human-cell-time-organ-atlas/06-cell-time-aging-atlas/HOMOCYSTEINE_CROSSLINKS_20261209.json`

## Identity firewall
Homocysteine is a methionine-cycle metabolite, not a mitochondrial-derived peptide. No mitochondrial origin, EV/exosome cargo, or direct mitochondrial dysfunction is inferred from tHcy.

## Sources
- SRC_HCY_REMT_GUIDELINE_2026: First Revision of the Guidelines for the Diagnosis and Management of Remethylation Disorders (2026) — https://doi.org/10.1002/jimd.70177
- SRC_HCY_CV_REVIEW_2025: Homocysteine in the Cardiovascular Setting: What to Know, What to Do, and What Not to Do (2025) — https://pmc.ncbi.nlm.nih.gov/articles/PMC12564181/
- SRC_MAYO_HCYSP_2026: Mayo Clinic Laboratories: Homocysteine, Total, Plasma (HCYSP) (2026) — https://www.mayocliniclabs.com/test-catalog/overview/80379
- SRC_B12_BIOMARKER_REVIEW_2024: The application and interpretation of laboratory biomarkers for the evaluation of vitamin B12 status (2024) — https://journals.sagepub.com/doi/10.1177/00045632241292432
- SRC_HOMOCYSTINURIA_REVIEW_2022: Homocystinuria diagnosis and management: it is not all classical (2022) — https://jcp.bmj.com/content/75/11/744.full.pdf

## Governance
`USER_PROVIDED != VERIFIED`; `UNKNOWN_SOURCE = HOLD`; `ASSOCIATION != CAUSATION`; `SIMULATION != BIOLOGICAL_EXECUTION`; `ADD_MORE_NEVER_ERASE`. No patient-specific diagnosis, triage, treatment advice, clinical validation or wet-lab validation is claimed.
