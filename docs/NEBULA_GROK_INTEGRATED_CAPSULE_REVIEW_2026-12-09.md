<!-- ECHO_EVENT=NEBULA-GROK-INTEGRATED-REVIEW-2026-12-09; TZ=Asia/Bangkok -->
# NEBULA N-001 — Grok Integrated Portable Capsule Review
CAPSULE_ID=GROK_INTEGRATED_REVIEW_001
SOURCE=USER_PROVIDED_GROK_XAI_CAPSULE
PROVENANCE=PRESERVED
USER_PROVIDED=NOT_VERIFIED
TARGET_CORE=MDEI
VALIDATION_ENGINE=ATP_RESERVE_CAPACITY
MODE=SIMULATION_ONLY
VERSION=NO_VERSION
STATUS=RECEIVED_AND_HELD
INTEGRATION=NOT_AUTHORIZED
LIVE_SYNC=NOT_ENABLED
CLINICAL_VALIDATION=NOT_ESTABLISHED
ADD_MORE_NEVER_ERASE=ACTIVE

## 1. Intake and lineage

This record is an additive review pointer for the user-provided portable capsule
"NEBULA N-001 — INTEGRATED PORTABLE CAPSULE", credited to Grok (xAI).
The original capsule remains the source artifact. This review does not replace
or rewrite its wording and does not assert that its biological claims are
verified.

New research areas introduced by this capsule:
- Mitochondrial dynamics: DRP1, MFN1/MFN2 and OPA1.
- Mitophagy: PINK1–Parkin and receptor-mediated pathways.
- Hypoxia-associated FUNDC1 signaling, LC3 interaction, calnexin/MAM
  association and DRP1 recruitment.

## 2. Core model preserved

MDEI_COMPONENTS:
D=ER_MITOCHONDRIA_CONTACT_DISTANCE
A=MAM_MERC_CONTACT_AREA
C=MITOCHONDRIAL_CALCIUM_FLUX
P=ATP_PRODUCTION_RATE

MDEI=(S_D*S_A*S_C*S_P)^(1/4)

ATP_RESERVE:
ARC=J_ATP_MAX-J_ATP_BASAL

STRICT_SEPARATION:
ATP_POOL != ATP_PRODUCTION_FLUX != ATP_RESERVE

VALIDATION_SEQUENCE=REST->WORKLOAD->RECOVERY

No normalized scale, coefficient, unit, calibration range or measured value is
supplied by this capsule. Therefore the formula is a conceptual model only.

## 3. Candidate pathway map

ER_STRESS
<-> MAM_MERC_CONTACT_GEOMETRY_AND_FUNCTION
<-> MITOCHONDRIAL_CALCIUM_HANDLING
<-> MITOCHONDRIAL_DYNAMICS
<-> MITOPHAGY_AND_QUALITY_CONTROL
<-> ATP_PRODUCTION
<-> ATP_RESERVE

All edges remain CANDIDATE/HYPOTHESIS. A pathway diagram is not evidence of
direct causation, fixed temporal order or universal behavior across cell types.

## 4. Claim-level verification queue

| Claim cluster | Intake status | Verification needed |
|---|---|---|
| MAM/MERC typical spacing stated as 10–30 nm, with wider reported ranges | HOLD | Primary microscopy studies; definitions and measurement method; cell/tissue context |
| Acute/adaptive versus chronic ER stress effects on contacts and calcium | HOLD | Time course, cell type, stressor, calcium direction and functional readouts |
| DRP1-associated fission at ER contacts | HOLD | Primary live-cell imaging and perturbation studies; distinguish localization from necessity |
| MFN1/MFN2 and OPA1 at contacts; MFN2 tethering/fusion roles | HOLD | Isoform, construct, species, cell type and conflicting perturbation evidence |
| PINK1–Parkin pathway under depolarization/import stress | HOLD | Primary pathway studies and context boundaries |
| FUNDC1, BNIP3/NIX and other receptor-mediated mitophagy | HOLD | Receptor-specific primary evidence and hypoxia/time-course conditions |
| Mitophagy preceded by fission | HOLD | Test whether universal sequence or context-dependent association |
| MAMs as autophagosome formation platform | HOLD | Direct structural/functional evidence and alternative initiation sites |
| FUNDC1 LIR motif Y(18)xxL(21), Ser13/Tyr18 dephosphorylation and Ser17 phosphorylation | HOLD | Verify residue numbering/species, kinase/phosphatase assignments and original experiments |
| FUNDC1-calnexin association at MAM and DRP1 recruitment | HOLD | Primary interaction, localization and loss-/gain-of-function experiments |
| AD/PD/ALS contact directionality | HOLD | Do not generalize direction; stratify by brain region, cell type, disease stage and assay |
| Cancer and other disease dual/context-dependent roles | HOLD | Cancer type, genotype, microenvironment and stage-specific evidence |

The capsule's stated AD/PD/ALS directional trends are not promoted to general
disease rules. All six disease domains remain HOLD.



## 4A. Initial source-backed observations (limited scope; not clinical validation)

1. Friedman et al., Science (2011), PMID 21885730, DOI
   10.1126/science.1207385. In yeast and mammalian cell experiments, ER
   tubules marked mitochondrial constriction/division sites, with Drp1
   recruitment at contact-associated sites. This supports a role for ER
   contacts in positioning fission in the studied systems; it does not prove
   every MAM contact causes fission or that fission is always beneficial.
   Source: https://pubmed.ncbi.nlm.nih.gov/21885730/

2. Wu et al., EMBO Journal (2016), PMID 27145933, DOI
   10.15252/embj.201593102. Under hypoxic conditions in the studied mammalian
   cell systems, FUNDC1 accumulated at ER-mitochondria contact sites through
   association with calnexin; during mitophagy this association attenuated,
   FUNDC1 interacted with DRP1, and knockdown of FUNDC1, DRP1 or calnexin
   impaired fission/mitophagy readouts. This is direct mechanistic evidence
   in those experimental contexts, not a universal rule for all cell types,
   diseases or oxygen conditions.
   Source: https://pubmed.ncbi.nlm.nih.gov/27145933/
   Full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC4864280/

These papers provide preliminary source support for selected DRP1/ER-contact
and FUNDC1/calnexin/DRP1/hypoxia claims. They do not validate the full Grok
capsule, the MDEI equation, disease-wide directional claims, ATP production
effects or ATP reserve capacity. FUNDC1 residue-specific phosphorylation
claims (Ser13, Tyr18, Ser17), the LIR sequence and exact kinase/phosphatase
assignments remain separately queued for primary-source verification.

## 5. Evidence record schema

Every returned paper or dataset must be registered with:
SOURCE_ID=
SOURCE_TYPE=PRIMARY_STUDY|REVIEW|DATASET|OFFICIAL_METHOD|PREPRINT
TITLE=
AUTHORS=
JOURNAL_OR_PROVIDER=
PUBLICATION_DATE=
DOI=
PMID=
ACCESSION=
URL=
SPECIES=
CELL_TYPE=
TISSUE_OR_REGION=
DISEASE_CONTEXT=
STRESSOR_OR_PERTURBATION=
ACUTE_OR_CHRONIC=
METHOD_AND_RESOLUTION=
MEASURED_VARIABLES_AND_UNITS=
DIRECT_OBSERVATION=
INTERPRETATION=
CAUSALITY_EVIDENCE=
CONFLICTING_RESULTS=
LIMITATIONS=
REPRODUCIBILITY_DETAILS=
VERIFICATION_STATUS=HOLD|PARTIALLY_VERIFIED|VERIFIED

A review article may guide discovery but does not substitute for primary
evidence when a mechanistic claim is being assessed. Record negative and
contradictory findings, not only supportive results.

## 6. MDEI mapping rules

D: define the distance measurement method and the exact membranes/structures.
   Do not equate a microscopy distance distribution with contact function.
A: define contact-area denominator, threshold, segmentation and normalization.
C: distinguish local ER-to-mitochondria calcium transfer, matrix calcium,
   cytosolic calcium and net flux; state units and sensor calibration.
P: distinguish ATP production rate from ATP concentration/pool and identify
   assay, substrate, oxygenation and normalization basis.

S_D, S_A, S_C and S_P remain undefined until a prespecified normalization
reference, directionality, range and handling of nonlinearity are documented.
Do not calculate MDEI from qualitative arrows or incomparable assays.

## 7. ATP reserve calibration requirements

ARC=J_ATP_MAX-J_ATP_BASAL is retained as a proposed capacity difference.
Before using it quantitatively, define:
- How J_ATP_MAX is elicited and measured.
- Whether J_ATP_BASAL is measured under matched substrate/oxygen conditions.
- Units, normalization (cell number, protein, mitochondrial mass, etc.).
- Assay linearity, technical replicates, biological replicates and uncertainty.
- Viability and stress effects during workload challenge.
- Recovery sampling schedule and return-to-baseline criterion.

REST -> WORKLOAD -> RECOVERY must be sampled as separate phases.
ATP pool, ATP production flux and ATP reserve remain distinct quantities.

## 8. Research work order for Grok / independent reviewers

1. Return primary sources for each claim cluster in section 4.
2. Provide DOI/PMID and exact evidence supporting each residue, interaction,
   localization and mechanistic statement.
3. Identify studies that contradict or narrow the claim.
4. Stratify by species, cell type, tissue, disease stage and acute/chronic
   condition.
5. Distinguish correlation, co-localization, perturbation evidence and causal
   rescue experiments.
6. Propose assay protocols with units and limitations; do not fabricate data.
7. Return each claim as an individual record using section 5.
8. Do not edit or merge into the canonical repository.

## 9. Governance

ADD_MORE_NEVER_ERASE=ACTIVE
VERIFY_BEFORE_INTEGRATION=ACTIVE
UNKNOWN_SOURCE=HOLD
USER_PROVIDED=NOT_VERIFIED
NO_INVENTED_MEASUREMENTS=TRUE
NO_UNVERIFIED_BIOLOGICAL_LINKS=TRUE
NO_AUTOMATIC_MERGE=TRUE
INTEGRATION=NOT_AUTHORIZED
MODE=SIMULATION_ONLY
VERSION=NO_VERSION
LIVE_SYNC=NOT_ENABLED
CLINICAL_VALIDATION=NOT_ESTABLISHED
NO_DEPLOYMENT_CLAIMS=TRUE

END_OF_REVIEW_RECORD
