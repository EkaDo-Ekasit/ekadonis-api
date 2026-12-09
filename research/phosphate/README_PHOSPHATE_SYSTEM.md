# N001 Phosphate Homeostasis System

Date: 2026-12-09  
Mode: SIMULATION_ONLY  
Version: NO_VERSION  
Rule: ADD_MORE_NEVER_ERASE  
Status: SOURCE-ATTRIBUTED RESEARCH MODULE; SIX-ROOM CROSS-LINKS; NOT CLINICALLY VALIDATED

## Scope

Human inorganic phosphate (Pi) homeostasis, endocrine regulation, renal handling, intracellular and mitochondrial transport, laboratory interpretation and CKD-MBD context. This is not a module about industrial phosphate chemistry, battery materials or fertilizer processes.

## Core system

Dietary phosphate enters through the gastrointestinal tract. Intestinal absorption occurs through paracellular pathways and sodium-coupled transport including NaPi-IIb (SLC34A2). The kidney filters circulating phosphate and reabsorbs much of the filtered load in the proximal tubule through NaPi-IIa (SLC34A1) and NaPi-IIc (SLC34A3). Bone hydroxyapatite is the major mineral reservoir; phosphate also exchanges with intracellular pools.

### Endocrine feedback

- **PTH:** promotes renal phosphate excretion by reducing proximal tubular phosphate reabsorption; it also supports renal active vitamin D synthesis.
- **FGF23:** produced predominantly by osteocytes; signals through FGFR/α-Klotho receptor complexes, promotes phosphaturia and suppresses active vitamin D production.
- **Klotho:** acts as an FGF23 co-receptor in canonical signaling; do not treat it as a free-standing phosphate transporter.
- **Calcitriol (1,25-dihydroxyvitamin D):** increases intestinal mineral/phosphate absorption. FGF23 and PTH regulate renal vitamin D metabolism in coordinated, context-dependent feedback.
- The axis is not a simple one-way switch; kidney function, calcium, PTH, FGF23, vitamin D status, age, diet and bone turnover all matter.

### Cell and mitochondrial connection

PiT1 (SLC20A1) and PiT2 (SLC20A2) participate in cellular phosphate transport. The nuclear-encoded SLC25A3 mitochondrial phosphate carrier (PiC) imports inorganic phosphate across the inner mitochondrial membrane into the matrix, supplying substrate for oxidative phosphorylation. Phosphate is not an MDP, and serum phosphate is not a direct readout of mitochondrial ATP production or matrix phosphate flux.

## Laboratory interpretation

- Serum inorganic phosphorus/phosphate is commonly measured by colorimetric chemistry; follow the performing laboratory's actual assay and specimen requirements.
- Mayo's adult interval is 2.5–4.5 mg/dL; pediatric ranges are age- and sex-dependent. This is an example from one catalog, not a universal interval.
- Serum phosphate has substantial diurnal variation. Record collection time and compare serial results with time-of-day context.
- A serum result is not total-body phosphate stores or intracellular phosphate concentration.
- Interpret with age, eGFR/renal function, calcium, PTH, alkaline phosphatase, vitamin D, diet, medications and urinary phosphate handling when clinically indicated.
- Record specimen type, method, units, reference interval and pre-analytical flags; use local validated handling instructions.

## CKD-MBD boundary

KDIGO recommends serial assessment of phosphate, calcium, PTH and alkaline phosphatase in CKD, with decisions based on trends and progressively or persistently elevated phosphate rather than one isolated result. This module does not prescribe phosphate binders, supplements, diet or patient-specific treatment.

## Six-room integration

| Room | Integration |
|---|---|
| 01 Genome & Epigenome | SLC34A1/A2/A3 and SLC25A3 are nuclear-encoded transporter genes |
| 02 Mitochondrial Peptide Atlas | Identity firewall: inorganic phosphate is not an MDP; SLC25A3 is nuclear-encoded |
| 03 Energy & Ion Homeostasis | Intracellular Pi, PiT1/PiT2, ADP phosphorylation and ATP synthesis |
| 04 Organelle & Vesicle Network | SLC25A3 inner mitochondrial membrane transport; no assumed EV/exosome cargo |
| 05 Organ–Signal Network | Intestine–kidney–bone and PTH–FGF23–Klotho–calcitriol feedback |
| 06 Cell Time & Aging | Diurnal variation, sample collection time and serial CKD-MBD interpretation |

## Sources

1. Marks & Unwin (2022), *Physiological regulation of phosphate homeostasis*: https://pubmed.ncbi.nlm.nih.gov/35953117/
2. *Phosphate sensing in health and disease* (2024): https://pubmed.ncbi.nlm.nih.gov/38572729/
3. KDIGO 2017 CKD-MBD Guideline: https://kdigo.org/guidelines/ckd-mbd/
4. Mayo Clinic Laboratories, PHOS serum phosphorus: https://www.mayocliniclabs.com/test-catalog/Overview/8408
5. Marando & Tamburello (2024), *Phosphorous metabolism and manipulation in CKD*: https://doi.org/10.1111/nep.14407
6. *Phosphate homeostasis and endocrine regulators* (2026): https://pubmed.ncbi.nlm.nih.gov/42322396/
7. NCBI Gene 5250, SLC25A3: https://www.ncbi.nlm.nih.gov/gene/5250
8. Seifert et al. (2015), mitochondrial phosphate carrier review: https://pmc.ncbi.nlm.nih.gov/articles/PMC8011645/
9. Concise Guide to Pharmacology 2025/26, transporters: https://doi.org/10.1111/bph.70235
10. Existing atlas sources: FGF23–Klotho and renal proximal-tubule studies; NCBI Calcium and Phosphate Homeostasis (https://www.ncbi.nlm.nih.gov/books/NBK279023/)

## Preservation and limitations

- USER_PROVIDED != VERIFIED
- UNKNOWN_SOURCE = HOLD
- VERIFY_BEFORE_INTEGRATION
- ADD_MORE_NEVER_ERASE
- SIMULATION_ONLY / NO_VERSION
- No patient-specific diagnosis, supplement dose, medication change or treatment recommendation.
- No clinical, analytical or wet-lab validation is claimed.
- Model-specific transporter and endocrine findings retain their evidence/species context.
