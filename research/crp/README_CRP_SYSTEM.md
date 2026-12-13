# N001 C-reactive Protein (CRP) System

Date: 2026-12-09  
Mode: SIMULATION_ONLY  
Version: NO_VERSION  
Rule: ADD_MORE_NEVER_ERASE  
Status: SOURCE-ATTRIBUTED RESEARCH MODULE; SIX-ROOM CROSS-LINKS; NOT CLINICALLY VALIDATED

## Scope and identity

This module models C-reactive protein (CRP), its gene, hepatic acute-phase production, immune signaling and laboratory measurement. CRP is a protein encoded by the nuclear CRP gene on chromosome 1q23.2 (NCBI Gene ID 1401); it is a pentraxin-family protein, not a mitochondrial-derived peptide (MDP). Do not conflate CRP protein, CRP gene, conventional CRP assay and high-sensitivity CRP (hsCRP) assay.

## Core biological pathway

1. Infection, tissue injury or another inflammatory stimulus activates innate immune signaling.
2. IL-6 is the dominant circulating hepatic acute-phase transcriptional signal; IL-1β and TNF may contribute as context-dependent co-signals.
3. Hepatocytes predominantly synthesize circulating CRP.
4. Circulating CRP is classically a pentamer of five identical subunits. CRP binds selected ligands including phosphocholine and interacts with complement pathways including C1q.
5. Tissue-associated conformational/monomeric CRP forms are described in literature, but routine serum CRP assays do not necessarily distinguish these forms.

CRP rises within hours after an acute-phase stimulus and often peaks around 24–48 hours; the circulating half-life is approximately 19 hours. These are approximate general kinetics, not a patient-specific prediction. CRP is nonspecific and cannot independently identify a pathogen, anatomical source or cause of inflammation.

## Laboratory architecture

- **Conventional CRP:** used in selected settings to detect or monitor systemic inflammatory processes. Common automated methods include immunoturbidimetry and nephelometry.
- **hsCRP:** a more sensitive assay for measuring lower CRP concentrations; it measures the same protein and is used selectively as a cardiovascular risk modifier in clinically stable adults, not as a standalone diagnosis.
- Verify units, method, platform, specimen type, reference interval/decision limit, analytical range, dilution flags and collection time. Typical reporting uses mg/L; 1 mg/dL = 10 mg/L.
- Acute infection, injury or other active inflammation can transiently elevate hsCRP and confound baseline cardiovascular risk assessment. Repeat testing decisions belong to the clinical pathway.
- Biological variation, method differences, matrix effects, hook/prozone effects and nonspecific reactions may affect results. Liver dysfunction can blunt the CRP response.
- A normal CRP does not exclude every active disease or localized inflammatory process.

## Six-room integration

| Room | CRP research link |
|---|---|
| 01 Genome & Epigenome | Nuclear CRP gene, chromosome 1q23.2, IL-6 and hepatocyte transcription |
| 02 Mitochondrial Peptide Atlas | Identity firewall: CRP is not an MDP and has no MT-RNR1/MT-RNR2 origin |
| 03 Energy & Ion Homeostasis | Acute-phase and complement context; no direct ATP-flux inference |
| 04 Organelle & Vesicle Network | Pentameric circulating protein; no assumed EV/exosome cargo |
| 05 Organ–Signal Network | Cytokine-to-liver signaling, hepatic CRP synthesis, ligand recognition and complement |
| 06 Cell Time & Aging | Time-dependent acute-phase rise/clearance, collection time and illness confounding |

## 2026 hsCRP guideline addendum

See [CRP / hsCRP Guideline Addendum](CRP_HSCRP_GUIDELINE_ADDENDUM_20261209.md). The 2026 ACC/AHA multisociety dyslipidemia guideline records hsCRP ≥2 mg/L on more than one occasion as a risk enhancer. In adults without established ASCVD with a borderline 10-year PREVENT-ASCVD estimate (3% to <5%), hsCRP ≥2 mg/L on two successive occasions without an identifiable underlying cause can support consideration of high-intensity statin therapy (Class 2a). This is a narrowly scoped clinician-led risk-assessment recommendation, not a universal diagnostic threshold or treatment rule for an isolated CRP result. Do not conflate it with the 2025 ACC relative-risk bands (<1, 1–3, >3 mg/L) or with the >10 mg/L acute-phase confounding caution. See the addendum for primary sources and boundaries.

## Evidence and safety boundaries

- CRP is a nonspecific biomarker; it does not independently diagnose infection, identify a pathogen, localize inflammation or determine antibiotic need.
- hsCRP is not a different protein; it is an assay with greater sensitivity at low concentrations.
- Do not infer clinical state from one value without assay, specimen, unit and context.
- No patient-specific diagnosis, treatment or medication recommendation is made.
- No mitochondrial peptide origin, exosome cargo, causal cross-talk or sample-specific biological activity is asserted.
- Software tests validate repository structure only, not biological truth, assay performance or clinical validity.

## Sources

1. NCBI Gene 1401, CRP: https://www.ncbi.nlm.nih.gov/gene/1401
2. Mayo Clinic Laboratories, CRP Serum: https://www.mayocliniclabs.com/test-catalog/Overview/9731
3. Clinical Chemistry and Laboratory Medicine (2023), CRP production and kinetics: https://www.degruyterbrill.com/document/doi/10.1515/cclm-2023-0086/pdf
4. NCBI Bookshelf, C-Reactive Protein: Clinical Relevance and Interpretation (2025): https://www.ncbi.nlm.nih.gov/books/NBK441843/
5. CRP structure, function and regulation review (2024): https://pmc.ncbi.nlm.nih.gov/articles/PMC11211361/
6. Mayo Clinic Laboratories, CRP assay method: https://www.mayocliniclabs.com/test-catalog/Overview/800164
7. ACC 2025 Scientific Statement: https://www.jacc.org/doi/10.1016/j.jacc.2025.08.047
8. AHA hsCRP Toolkit: https://professional.heart.org/en/-/media/PHD-Files/Education/hsCRP-Toolkit-for-Professionals.pdf
9. CRP analytical interference case report (2024): https://www.sciencedirect.com/science/article/pii/S0009912024000754
10. 2026 ACC/AHA multisociety Dyslipidemia Guideline: https://doi.org/10.1016/j.jacc.2025.11.016

## Preservation

`USER_PROVIDED != VERIFIED`  
`UNKNOWN_SOURCE = HOLD`  
`VERIFY_BEFORE_INTEGRATION`  
`ADD_MORE_NEVER_ERASE`  
`SIMULATION_ONLY`

This module is scoped to the existing N001 six-room research atlas in `EkaDo-Ekasit/ekadonis-api`. It does not imply changes to unrelated repositories, private mailboxes, calendars, travel, finance, music or production systems.
