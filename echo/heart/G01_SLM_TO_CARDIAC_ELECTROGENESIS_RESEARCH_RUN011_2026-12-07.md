<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.577468+07:00; TIMEZONE=Asia/Bangkok -->
# G01 — From sLPM to the first cardiac electrical waves / RUN 011

DATE=2026-12-07
ROOT=1co-TGPSC-Hold
PROJECT=NEBULA N-001
MODULE=G01 sLPM -> CARDIAC ELECTROGENESIS
MODE=PUBLIC_SOURCE_RESEARCH
VERSION=NO_VERSION
POLICY=ADD_MORE_NEVER_ERASE
BRANCH=n001-bridge-live
STATUS=SOURCE_REVIEWED_CONCEPTUAL_TRACE

## 1. Research question

Trace how mesodermal / splanchnic mesoderm populations produce electrically competent
cardiomyocytes, early contractile waves, pacemaker activity and a specialized cardiac
conduction system. Keep developmental time, electrophysiological time and external
sensory transduction as distinct axes.

## 2. Core distinction

A cell does not translate every environmental stimulus through one universal "cell clock".
Sensory modalities use specialized receptor cells, channels and signaling cascades:
- Light: photoreceptor opsins / GPCR signaling.
- Sound: cochlear hair-cell mechanotransduction.
- Temperature and noxious stimuli: thermosensitive / nociceptive channels and sensory neurons.
- Touch / pressure / vibration: mechanosensitive channels and sensory afferents.

These transduce physical energy into electrochemical signals; the neural circuits then
encode and integrate them. Heart muscle is not the general-purpose decoder for vision,
hearing, pain or color.

## 3. Heart as the selected starting organ

The heart is a useful model because it contains:
- spontaneous electrical impulse generation,
- cell-to-cell electrical propagation,
- excitation-contraction coupling,
- mechanical loading and flow-sensitive signaling,
- developmental patterning of specialized pacemaker and conduction tissues.

The mature sinoatrial node initiates impulses; atrial myocardium conducts them to the
atrioventricular node, where conduction is delayed, then the His-Purkinje network
distributes activation to ventricular myocardium.

During embryogenesis, however, do not project the mature conduction anatomy backward
onto the earliest heart tube. Early cardiomyocytes can show slow, peristaltic electrical
and contractile waves before a morphologically distinct mature conduction system exists.

## 4. Developmental trace to investigate

A. Mesoderm / LPM / splanchnic mesoderm patterning
   - Track lineage identity and regional context.
   - Keep MELA mouse lineage evidence separate from HESTA human spatial data.

B. Cardiac progenitor allocation
   - Distinguish FHF, aSHF, pSHF and JCF.
   - Do not infer lineage order from subtype IDs.

C. Electrical competence and first contractile activity
   - Determine when differentiating cardiomyocytes acquire membrane excitability,
     ion-channel expression, cell-cell coupling and contractility.
   - Distinguish first local twitch, propagating wave and coordinated organ-level beat.

D. Early pacemaker activity
   - Investigate early dominant pacemaker activity near the venous/inflow pole and
     HCN4-associated pacemaker phenotype.
   - Do not assume the mature SAN is already anatomically formed at first heartbeat.

E. Conduction-system specification
   - Follow SAN, AV canal/AV node, AV bundle, bundle branches and Purkinje lineage
     as separate developmental compartments.
   - Track transcriptional regulators and spatial patterning alongside physiology.

F. Mechanical feedback
   - Track contraction, blood flow, wall strain and shear stress as signals that can
     influence gene expression and tissue patterning.
   - Separate cause, feedback and correlation in each study.

## 5. Time architecture

Keep at least three non-interchangeable time variables:

- TGPSC_CELL_TIME: project/archive temporal label (preserve original values).
- BIO_TIME: species-specific embryonic stage and event window.
- PHYSIO_TIME: milliseconds/seconds/minutes for action potentials, calcium transients,
  contraction cycles, conduction delay and adaptation.

Suggested additional fields:
BIO_TIME_EVENT, PHYSIO_EVENT, SPECIES, EMBRYO_ID, REGION, CELL_TYPE,
SIGNAL_MODALITY, MEASUREMENT_METHOD, SOURCE_ID, EVIDENCE_LEVEL.

Do not assign a single BIO_TIME interval to the entire sLPM lineage.
Do not use heartbeat period as a substitute for embryonic developmental age.
Do not use TGPSC CELL_TIME as a biological age.

## 6. Evidence reviewed

1. Cardiac Pacemaker Development from a Tertiary Heart Field (2016):
   https://www.ncbi.nlm.nih.gov/books/NBK500302/
   Describes autonomously generated pacemaker impulses and developmental origin
   of pacemaker cells in a tertiary heart field.

2. Development of the Cardiac Conduction System (2020):
   https://pmc.ncbi.nlm.nih.gov/articles/PMC7706568/
   Reviews developmental origins and regulatory networks of the conduction system.

3. Optical Electrophysiology in the Developing Heart (2018):
   https://pmc.ncbi.nlm.nih.gov/articles/PMC6023508/
   Describes voltage-dependent membrane ion permeability, action potentials and
   propagation in developing and mature heart tissue.

4. Embryology of the Conduction System for the Electrophysiologist (2010):
   https://pmc.ncbi.nlm.nih.gov/articles/PMC2922875/
   Emphasizes tracing mature electrophysiological anatomy back to the primordial tube.

5. Pulling on my heartstrings: mechanotransduction in cardiac development and function
   (2016):
   https://pmc.ncbi.nlm.nih.gov/articles/PMC4823169/
   Reviews mechanical forces and flow-related signaling in cardiac development.

6. Signaling by Sensory Receptors (2012):
   https://cshperspectives.cshlp.org/content/4/1/a005991.full
   Explains specialized receptor proteins, ion channels and GPCR signaling in sensory
   modalities.

7. Mechanisms of sensory transduction in the skin (2007):
   https://www.nature.com/articles/nature05662
   Describes distinct cell and molecular mechanisms for touch, temperature and pain.

## 7. Research safeguards

- "Cell time" is a project abstraction, not an established single biological clock.
- Heartbeat generation is autonomous at the pacemaker-cell level, but the heart is
  modulated by neural, hormonal, mechanical and metabolic inputs.
- Sensory perception of light, color, sound and pain depends on specialized sensory
  pathways and central processing; do not attribute it to the heart.
- Distinguish observed experimental data from review-level synthesis and hypotheses.
- No new biological experiment, raw-data retrieval or cell-level expression query
  is claimed by this note.

## 8. Next research actions

1. Map sLPM-to-cardiac-progenitor lineage with MELA S2/S3/S4 actual source tables.
2. Locate primary embryology studies measuring first electrical activity and first
   contractile waves, with species and exact staging.
3. Build a time-resolved gene/channel panel for early cardiomyocyte excitability
   (for example HCN4 and relevant sodium, calcium, potassium and gap-junction genes),
   validating each marker in primary sources.
4. Trace early pacemaker field to mature SAN and separately trace AV / ventricular
   conduction compartments.
5. Add mechanotransduction and hemodynamic feedback only where experiments support it.
6. Keep sensory modality modules (photo-, audio-, thermo-, nociceptive-, mechano-)
   as parallel branches that later communicate with cardiovascular regulation.

END=NO_EOF_NEWLINE
