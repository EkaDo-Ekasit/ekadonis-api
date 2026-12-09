# N001 ATP Cross-System Integration

Date: 2026-12-09  
Mode: SIMULATION_ONLY  
Version: NO_VERSION  
Rule: ADD_MORE_NEVER_ERASE  
Status: SOURCE-ATTRIBUTED CROSS-MODULE SYNTHESIS; SIX ROOM ADDENDA; NOT CLINICALLY OR BIOLOGICALLY VALIDATED

## Purpose

Append an evidence-qualified integration layer across the existing ATP, phosphate, CK-MB, CRP, HOMA-IR/HbA1c and mitochondrial/cell-time modules. This layer reuses canonical node identities and preserves the original modules and their lineage. It does not combine parallel pull-request branches by force.

## Integrated physiology

1. **Phosphate → mitochondrial ATP synthesis:** SLC25A3/PiC imports inorganic phosphate across the inner mitochondrial membrane. Matrix Pi is a substrate for oxidative phosphorylation and ATP synthase. Serum phosphate is not matrix Pi or ATP flux.
2. **Phosphocreatine ↔ CK:** Creatine kinase catalyzes reversible phosphate transfer that buffers rapid ATP demand. CK-MB is an isoenzyme; a circulating CK-MB assay is not a direct intracellular ATP measurement.
3. **CRP:** CRP is a liver-derived, nonspecific acute-phase protein. It cannot identify the cause or anatomical source of inflammation and is not an ATP/mitochondrial flux proxy.
4. **HOMA-IR:** HOMA1-IR is a fasting glucose–insulin surrogate (FPI × FPG / 22.5 for glucose mmol/L, or /405 for mg/dL, with insulin in µU/mL). HOMA2 is a separate nonlinear computer model. Neither directly measures mitochondrial ATP synthesis; no universal HOMA-IR cutoff is asserted.
5. **Cell-Time:** Circadian clocks regulate aspects of mitochondrial oxidative phosphorylation, biogenesis and morphology. Serum phosphate also varies by time of day. One timepoint cannot establish a circadian rhythm or ATP flux.

## Cross-system edges

- SLC25A3 → ATP synthase: matrix Pi substrate delivery.
- CK-MB → ATP: reversible phosphocreatine/ATP-buffering enzyme context, not a circulating biomarker-to-flux equation.
- CK-MB, CRP and HOMA-IR → interpretation firewall: distinct measurands and surrogate roles.
- Serum phosphate and HOMA-IR → time/metadata context.
- Circadian time → mitochondrial energy context → oxidative phosphorylation.

## Room addenda

Each room receives a new `ATP_CROSS_SYSTEM_CROSSLINKS_20261209.json`; existing module-specific room files remain unchanged.

| Room | Integration focus |
|---|---|
| 01 Genome & Epigenome | Nuclear gene origin and SLC25A3/CRP identity |
| 02 Mitochondrial Peptide | ATP is not an MDP; mitochondrial time context |
| 03 Energy & Ion Homeostasis | PiC, ATP synthesis, CK buffer and biomarker boundaries |
| 04 Organelle & Vesicle | Inner-membrane function; no assumed EV/exosome cargo |
| 05 Organ–Signal | CRP, CK-MB and HOMA interpretation limits |
| 06 Cell Time & Aging | Circadian phase, fasting and collection-time metadata |

## Evidence and limits

The cross-system module reuses the source ledgers already present in the six source modules and adds the 2024 review *Circadian coordination: understanding interplay between circadian clock and mitochondria* (https://pubmed.ncbi.nlm.nih.gov/38721230/). See the JSON source IDs for provenance.

- Cardiac injury: high-sensitivity cardiac troponin is preferred when available; CK-MB is not a first-line substitute.
- CRP: nonspecific; elevated values require clinical context.
- HOMA-IR: indirect fasting surrogate, assay/population dependent, not a diabetes diagnostic criterion.
- Serum phosphate: time-sensitive extracellular concentration, not total-body stores or mitochondrial flux.
- No patient data, wet-lab measurements, analytical performance study or clinical validation were supplied or performed.

## Governance

`SIMULATION_ONLY / NO_VERSION / ADD_MORE_NEVER_ERASE / VERIFY_BEFORE_INTEGRATION`. No merge to `main`, deployment, external provider synchronization or biological operation is implied.
