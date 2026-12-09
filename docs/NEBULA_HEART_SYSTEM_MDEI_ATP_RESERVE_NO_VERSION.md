# NEBULA N-001 — HEART SYSTEM
PROJECT=NEBULA_N-001
MODULE=HEART_SYSTEM
CAPSULE=HEART_MDEI_ATP_RESERVE_001
SOURCE_LINEAGE=USER_REQUEST + GROK_INTEGRATED_CAPSULE + HEART_RESEARCH_REVIEW
MODE=SIMULATION_ONLY
VERSION=NO_VERSION
STATUS=RESEARCH_ARCHITECTURE_PENDING_VALIDATION
INTEGRATION=NOT_AUTHORIZED
LIVE_SYNC=NOT_ENABLED
CLINICAL_VALIDATION=NOT_ESTABLISHED

## 1. PURPOSE
Model the living heart as an integrated, continuously operating organ:
electrical activation, excitation-contraction coupling, calcium cycling,
mechanical work, coronary oxygen/substrate delivery, mitochondrial ATP
regeneration, energetic buffering, cellular maintenance and recovery.
The model is conceptual/research-only; it is not a diagnostic or treatment
system and does not represent a clinically validated digital twin.

## 2. SYSTEM MAP
H1 ELECTRICAL: pacemaking, conduction, action potentials, synchrony.
H2 CALCIUM/CONTRACTION: L-type Ca channels, RyR2, myofilaments, SERCA,
  Na/Ca exchange; contraction and relaxation are both energy-consuming.
H3 SR-MITO INTERFACE: cardiac sarcoplasmic reticulum (specialized ER)
  communicates with mitochondria at contact microdomains.
H4 BIOENERGETICS: substrate oxidation, TCA cycle, electron transport,
  oxidative phosphorylation, glycolysis, creatine kinase/phosphocreatine.
H5 CORONARY SUPPLY: perfusion, oxygen and metabolic substrate delivery.
H6 QUALITY/RECOVERY: mitochondrial dynamics, mitophagy, redox balance,
  proteostasis, stress response and return toward baseline.
H7 ORGAN OUTPUT: rate, rhythm, pressure generation, filling/ejection and
  systemic perfusion. Output variables require validated measurement sources.

## 3. MDEI CORE
D=ER/SR-Mitochondria contact distance
A=contact area / contact abundance (define metric and imaging method)
C=mitochondrial Ca2+ flux (define direction, compartment and time window)
P=mitochondrial ATP production rate (define assay and normalization)
MDEI=(S_D*S_A*S_C*S_P)^(1/4)

All S terms are normalized, dimensionless, pre-defined measures.
Before calculation specify units, reference range, directionality, sampling
window, cell type, uncertainty and missing-data policy. Do not assume that
more contact, greater Ca2+ flux, or higher ATP is always better. MDEI is a
candidate composite index, not an established clinical biomarker.

## 4. ATP RESERVE VALIDATION
Keep distinct:
ATP_POOL != ATP_PRODUCTION_FLUX != ATP_BUFFER != ATP_RESERVE_CAPACITY.
Candidate ARC=J_ATP_MAX-J_ATP_BASAL.
Operationalize J_ATP_MAX and J_ATP_BASAL with a specified assay, workload,
oxygen/substrate conditions, normalization and recovery criterion.
Include phosphocreatine/creatine-kinase buffering as a rapid energetic
transfer system; do not equate PCr with total ATP reserve.

VALIDATION_SEQUENCE=REST -> CONTROLLED_WORKLOAD -> RECOVERY
Track demand, supply, oxygen availability, ATP flux, PCr/ATP where available,
Ca2+ handling, redox/ROS and recovery kinetics. A reserve estimate is invalid
if workload, assay conditions or recovery endpoint are not defined.

## 5. COUPLING PATHWAYS
Electrical activation -> cytosolic Ca2+ transient -> myofilament activation
-> ATP use; SERCA and ion pumps also consume ATP during relaxation/reset.
Workload-related ADP and Ca2+ signaling can stimulate mitochondrial
oxidative metabolism. SR-mito Ca2+ microdomains help couple contraction
demand to metabolism, while Ca2+ overload can impair mitochondria and
promote injury. Direction and magnitude are context-dependent.
Coronary perfusion constrains oxygen/substrate supply; supply-demand mismatch
can reduce oxidative ATP regeneration and disturb ionic/Ca2+ homeostasis.

## 6. QUALITY CONTROL / STRESS
Include fission/fusion, PINK1-Parkin and receptor-mediated mitophagy
(FUNDC1/BNIP3/NIX) as candidate modules only after cell- and context-specific
source verification. Do not encode mitophagy or fission as automatically
beneficial. Separate acute adaptation from chronic stress and ischemia/
reperfusion. Record cell type, species, model, perturbation and outcome.

## 7. EVIDENCE STATUS
SUPPORTED GENERAL PHYSIOLOGY:
- Cardiac contraction, relaxation and ion-gradient restoration consume ATP.
- Mitochondrial oxidative phosphorylation supplies most ATP in the adult
  heart under normoxic conditions; phosphocreatine/creatine kinase buffers
  rapid energy transfer.
- Cardiac SR-mitochondria contacts participate in Ca2+ and bioenergetic
  coupling; excessive Ca2+ loading can be harmful.

HOLD / NEED PRIMARY-SOURCE VERIFICATION:
- Any universal optimal MAM/SR-Mito distance or contact-area target.
- Any universal monotonic relationship between MDEI and cardiac performance.
- Quantitative MDEI weights, thresholds, ATP reserve cutoffs or coefficients.
- Disease-specific directional claims for heart failure, cardiomyopathy,
  ischemia/reperfusion, arrhythmia or metabolic disease.
- FUNDC1 phosphosite details and generalized mitophagy benefit claims.

## 8. REQUIRED STRATIFICATION
Cell: adult ventricular CM, atrial CM, pacemaker/conduction cells,
endothelial cells, fibroblasts, vascular smooth muscle and immune cells.
Context: species, age, sex where relevant, baseline vs acute workload,
chronic stress, hypoxia, ischemia/reperfusion and recovery interval.
Do not merge findings across cell types or experimental models without
explicit evidence and a justified translation step.

## 9. DATA CONTRACT
Every observation requires: source DOI/PMID/URL, source type, date,
species/cell model, method, units, timepoint, sample size if available,
uncertainty, direct-vs-inferred label and reviewer status.
USER_PROVIDED=NOT_VERIFIED
UNKNOWN_SOURCE=HOLD
NO_INVENTED_MEASUREMENTS
NO_UNVERIFIED_BIOLOGICAL_LINKS
VERIFY_BEFORE_INTEGRATION
ADD_MORE_NEVER_ERASE
NO_AUTOMATIC_MERGE
NO_DEPLOYMENT_CLAIMS

## 10. INITIAL REFERENCES
Wu & Zou (2019), Mitochondria-associated ER membranes in the heart:
https://pmc.ncbi.nlm.nih.gov/articles/PMC6345610/
Therapeutic Manipulation of Myocardial Metabolism (JACC review, 2021):
https://www.jacc.org/doi/10.1016/j.jacc.2021.02.057
Mitochondrial calcium signaling and redox homeostasis in cardiac health
and disease (2023):
https://pmc.ncbi.nlm.nih.gov/articles/PMC11285591/
Mitochondrial Calcium Regulation of Cardiac Metabolism (2024):
https://pmc.ncbi.nlm.nih.gov/articles/PMC11460536/
Cardiac SR-Mitochondria Contacts—Impact on Cardiac Physiology and
Mitochondrial Fitness (2025):
https://www.mdpi.com/2073-4409/14/22/1762
Sarcoplasmic reticulum-mitochondria microdomains (2025):
https://pubmed.ncbi.nlm.nih.gov/40643460/

RESEARCH_STATUS=PENDING_CALIBRATION_AND_PRIMARY_SOURCE_AUDIT
NEXT_GATE=DEFINE_MEASUREMENT_PROTOCOLS_AND_VALIDATE_EACH_MODULE
