# N001-G6PD-QUANTITATIVE
## Glucose-6-Phosphate Dehydrogenase — Quantitative Activity & Deficiency Classification

**Parent:** NEBULA N-001 / Hematology / RBC Enzymology  
**Mode:** SIMULATION ONLY / REFERENCE ONLY / NO_VERSION  
**Status:** educational laboratory-science reference; not a patient report, diagnostic engine, treatment guide or validated clinical decision-support system.

## 1. Purpose

Create a source-traceable framework for quantitative erythrocyte G6PD activity, interpretation as normal/intermediate/deficient, assay-specific reference intervals, biological confounders and the distinction between an individual's enzyme phenotype and WHO classification of genetic variants.

## 2. Biological role

G6PD catalyses the first committed oxidative step of the pentose phosphate pathway (PPP; hexose monophosphate shunt), generating NADPH. In erythrocytes, NADPH supports glutathione reductase in maintaining reduced glutathione (GSH), which protects haemoglobin and the red-cell membrane against oxidant injury. Mature red cells lack mitochondria and rely heavily on the PPP for NADPH.

Low G6PD reserve can make erythrocytes vulnerable to oxidative haemolysis. Common stressors include infection, fava beans and selected oxidant medicines/chemicals. Risk is trigger- and drug-specific; do not infer that every medicine in a broad drug class is unsafe.

## 3. Quantitative activity: what is measured

Quantitative assays report enzyme activity, commonly normalized to haemoglobin (U/g Hb or IU/g Hb). A common analytical principle is spectrophotometric monitoring of NADPH generation at 340 nm in a red-cell lysate. Exact assay design, specimen handling, calibration, units and reference intervals are platform- and laboratory-specific.

**Never hard-code a universal U/g Hb normal/low cutoff.** The same numeric activity may classify differently across age groups, methods, instruments and populations. Interpret the result using the performing laboratory's validated reference interval and, where relevant, its adjusted male median (AMM) percentage.

## 4. Percentage-of-normal interpretation framework

For assays that use WHO-style percentage thresholds, 100% activity is generally anchored to a locally established adjusted male median (AMM) from an appropriate normal male reference population. The 2018 WHO testing framework commonly uses:

| Individual phenotype | Activity as % of AMM | General category |
|---|---:|---|
| Male | <30% | Deficient |
| Male | ≥30% | Normal for this threshold framework |
| Female | <30% | Deficient |
| Female | 30% to <80% | Intermediate |
| Female | ≥80% | Normal for this threshold framework |

These are percentage-based operational thresholds, not universal U/g Hb reference limits. Exact boundary handling and clinical use must follow the applicable guideline, assay validation and local laboratory protocol. Some devices/laboratories use their own absolute activity cutoffs; those values are not transferable.

A qualitative rapid test may only distinguish below/above a threshold and can miss intermediate activity. Quantitative measurement is needed when a more precise phenotype is clinically important.

## 5. Sex, X-linked inheritance and mosaicism

G6PD is X-linked. Hemizygous males with a deficient allele often have low activity; heterozygous females can have a broad distribution of red-cell activity because of random or skewed X-chromosome inactivation (lyonization). Their circulating red cells are a mosaic of cells with differing G6PD activity. Therefore, female heterozygotes may fall into deficient, intermediate or apparently normal quantitative ranges. Genotype alone does not reliably replace enzyme phenotype in every individual.

## 6. Important false-normal / interpretation caveats

- **Acute haemolysis:** older, more enzyme-deficient erythrocytes may be preferentially destroyed; reticulocytes/young cells have higher G6PD activity, so activity may appear normal during or shortly after an episode. Reassessment at steady state may be needed under clinician/laboratory direction.
- **Reticulocytosis:** can raise measured activity and mask deficiency.
- **Recent red-cell transfusion:** donor erythrocytes can mask the patient's intrinsic activity.
- **Marked leukocytosis or platelet contamination:** non-red-cell enzyme contribution can spuriously increase activity in some methods.
- **Neonates/young infants:** activity and reference distributions differ by age; use age- and method-appropriate intervals.
- **Specimen quality, storage and assay method:** follow the performing laboratory's collection and stability requirements.
- A normal result under confounded conditions does not automatically exclude deficiency.

## 7. WHO 2022 genetic-variant classification — do not confuse with patient cutoffs

WHO's 2022 consultation proposed classes for **G6PD genetic variants**, based on median residual activity in hemizygous/homozygous individuals and clinical manifestations:
- Class A: <20%, associated with chronic non-spherocytic haemolytic anaemia.
- Class B: <45%, associated with acute triggered haemolysis.
- Class C: >60%, no haemolysis associated.
- Class U: uncertain clinical significance.

This is a classification of variants, not a bedside classification system for an individual patient's quantitative assay. Do not map an individual's percentage result directly to variant class A/B/C/U.

## 8. Clinical relevance and safety boundary

The module explains why G6PD status matters for oxidative haemolysis risk, neonatal jaundice and selected pharmacogenetic decisions. It does not provide drug clearance, medication substitutions, dosing, or patient-specific advice. Drug risk should be checked against current CPIC/regulatory guidance and the patient's clinician/pharmacist. Infection itself can trigger haemolysis and confound attribution to a medicine.

Urgent clinical assessment is warranted for symptoms suggestive of acute haemolysis (e.g. jaundice, dark urine, pallor, marked weakness, shortness of breath), especially after a potential trigger. This module is not an emergency triage tool.

## 9. Six-room routing

- M01 SPACE_STATION_SURVIVAL — red-cell resilience, oxygen delivery and oxidative stress (educational only).
- M02 STARLIGHT_ONE — evidence timeline, variant and assay history; no clinical inference.
- M03 NEBULA_BRAIN — neonatal jaundice and systemic response context; no diagnostic logic.
- M04 ERA_LOST_ARCHIVE — source register, provenance, assay/version and uncertainty.
- M05 SCIENCE_LAB — PPP, G6PD/NADPH/GSH, quantitative assay principles, units and QC concepts.
- M06 COSMIC_EXPLORATION — X-linked inheritance, lyonization, population and variant comparisons.

Routing is repository metadata. It does not assert that other GitHub repositories, Slack channels or connected applications have been modified.

## 10. Governance

ADD MORE, NEVER ERASE. VERIFY BEFORE INTEGRATION. USER-PROVIDED != VERIFIED. UNKNOWN SOURCE = HOLD. PDPA ZERO-STORE. SIMULATION ONLY. NO_VERSION.

No patient records, personal health information, genetic results or identifiable laboratory data are stored in this module.
