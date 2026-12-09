# N001 IGF-1 System — Human Growth-Factor Research Module
Date: 2026-12-09
Record: N001-IGF1-SYSTEM-001
Mode: SIMULATION_ONLY
Version: NO_VERSION
Rule: ADD_MORE_NEVER_ERASE
Branch: `n001-igf1-system-20261209`
Status: SOURCE-ATTRIBUTED RESEARCH MODULE / SIX-ROOM INTEGRATION / NOT CLINICALLY VALIDATED

## Purpose and terminology

IGF-1 means insulin-like growth factor 1 (IGF-I), a 70-amino-acid peptide growth factor. Preserve the earlier atlas spelling `iGF1` as a user-origin alias; normalize the biological entity to `IGF1`. Keep the **IGF1 gene**, the translated **IGF-1 peptide**, serum IGF-1, local tissue IGF-1, IGF1R, IGF-2 and insulin as distinct entities.

IGF-1 is **not** a mitochondrial-derived peptide (MDP). Its gene is nuclear; do not place it under MT-RNR1/MT-RNR2 or infer that it shares Humanin/SHLP/MOTS-c origins or receptors.

## Core physiology

- The anterior pituitary secretes growth hormone (GH).
- GH binds the growth hormone receptor (GHR), activating JAK2/STAT5-dependent signaling and stimulating IGF1 expression in the liver and many peripheral tissues.
- The liver is the major source of circulating IGF-1. Muscle, bone, kidney, brain and other tissues can also produce IGF-1 locally.
- Circulating IGF-1 acts endocrinely; locally produced IGF-1 can act autocrinely or paracrinely.
- IGF-1 feeds back on the hypothalamic-pituitary GH axis and suppresses GH secretion.
- Most circulating IGF-1 is bound to IGF-binding proteins (IGFBPs). IGFBP-3 with acid-labile subunit (ALS) forms a major ternary transport complex that extends circulating half-life and modulates tissue access.

## Receptor and signaling architecture

`IGF-1 → IGF1R → IRS/SHC adaptors →`
1. `PI3K → AKT → mTOR` (cell survival, growth and metabolic regulation)
2. `GRB2/SOS → RAS → RAF → MEK → ERK/MAPK` (growth-related transcription and proliferation)

IGF1R is structurally related to the insulin receptor. Ligand/receptor cross-talk and hybrid receptors exist; do not treat IGF-1 and insulin as interchangeable. IGF2R/M6P receptor has a distinct role, including IGF-II internalization/clearance, and is not the principal IGF1 signal-transducing receptor.

## Six-room integration

| Room | Addition |
|---|---|
| 01 Genome & Epigenome | Nuclear IGF1 gene, GH/GHR/JAK2-STAT5 regulation, transcription/splicing context |
| 02 Mitochondrial Peptide Atlas | Explicit species firewall: IGF-1 is not an MDP and is not encoded by mitochondrial rRNA |
| 03 Energy & Ion Homeostasis | IGF1R–IRS/SHC–PI3K/AKT/mTOR and RAS/MAPK; metabolism is pathway context, not measured ATP flux |
| 04 Organelle & Vesicle Network | Receptor trafficking/endocytosis as a research context; no automatic IGF-1 exosome/EV cargo claim |
| 05 Organ–Signal Network | GH–liver–IGF-1 endocrine axis, local tissue production, IGFBP/ALS transport and clinical interpretation |
| 06 Cell Time & Aging | Age-appropriate reference intervals and sample metadata; one measurement cannot establish circadian rhythm or biological age |

## Clinical laboratory interpretation boundary

- Serum IGF-1 is used in an appropriate clinical context as an integrated marker of GH action, especially when acromegaly is suspected; it is not a universal wellness or population-screening score.
- Interpret against assay-specific, age-appropriate (and where applicable sex-/puberty-adjusted) reference intervals. Keep assay/method consistent for longitudinal comparison where possible.
- Random GH alone is not an adequate diagnostic substitute. Elevated/equivocal IGF-1 in a suspected case requires clinician-directed confirmatory evaluation; the cited Endocrine Society guideline describes GH suppression after documented hyperglycemia during oral glucose testing.
- IGF-1 may be lower or misleading in hepatic/renal dysfunction, hypothyroidism, malnutrition, severe infection, poorly controlled diabetes and some estrogen contexts. Clinical context and assay limitations matter.
- This module does not diagnose acromegaly, growth disorders, cancer, insulin resistance or any other condition.

## Risk and evidence guardrails

IGF1R signaling supports cell survival and proliferation and is implicated in the biology of multiple cancers. This is a mechanistic research association, not proof that a single serum IGF-1 result causes or predicts cancer in an individual. Excess GH/IGF-1 physiology can be pathological; do not equate more IGF-1 with better health, muscle growth, longevity or repair.

Excluded: IGF-1/GH dosing, self-administration, secretagogue protocols, supplement recommendations, target levels for enhancement, treatment plans, or advice to manipulate endocrine levels. No biological samples, private health records, or patient data were accessed.

## Evidence status

- GH-dependent hepatic and local IGF-1 production: supported by NCBI physiology and peer-reviewed reviews.
- IGFBP/ALS transport and receptor biology: supported by peer-reviewed reviews and NCBI reference.
- PI3K/AKT/mTOR and RAS/MAPK signaling: supported by peer-reviewed review literature.
- Clinical interpretation: guideline-context only; not a patient-specific diagnostic algorithm.
- MDP identity, exosome cargo, sample-specific activity, and causal links to the user's other modules: not established / HOLD.
- Structural validation in CI is not biological or clinical validation.

## Sources

1. LeRoith D, Holly JMP, Forbes BE (2021), *Insulin-like growth factors: Ligands, binding proteins, and receptors*. https://pmc.ncbi.nlm.nih.gov/articles/PMC8513159/
2. Werner H (2023), *The IGF1 Signaling Pathway: From Basic Concepts to Therapeutic Opportunities*. https://pmc.ncbi.nlm.nih.gov/articles/PMC10573540/
3. NCBI Bookshelf, *Normal Physiology of Growth Hormone in Normal Adults*. https://www.ncbi.nlm.nih.gov/books/NBK279056/
4. Endocrine Society (2014), *Acromegaly: An Endocrine Society Clinical Practice Guideline*. https://academic.oup.com/jcem/article/99/11/3933/2836347
5. NCBI Bookshelf, *Disorders of Growth Hormone in Childhood*. https://www.ncbi.nlm.nih.gov/books/NBK278971/

## Preservation and operational limits

`USER_PROVIDED != VERIFIED`
`UNKNOWN_SOURCE = HOLD`
`VERIFY_BEFORE_INTEGRATION`
`ADD_MORE_NEVER_ERASE`
`SIMULATION_ONLY`

This module is scoped to `EkaDo-Ekasit/ekadonis-api` and its six existing research rooms. It does not imply updates to unrelated repositories, every external connector, production systems, or every discussion space.
