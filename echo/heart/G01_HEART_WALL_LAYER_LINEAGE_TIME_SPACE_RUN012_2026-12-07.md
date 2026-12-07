<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.576410+07:00; TIMEZONE=Asia/Bangkok -->
# G01 — Heart wall layers × lineage × developmental time × space / RUN 012

DATE=2026-12-07
ROOT=1co-TGPSC-Hold
PROJECT=NEBULA N-001
CONCEPT=THE_LUMINOUS_BLACK_HOLE
ROOM=echo/heart/
MODULE=G01
VERSION=NO_VERSION
MODE=PUBLIC_SOURCE_RESEARCH
POLICY=ADD_MORE_NEVER_ERASE
BRANCH=n001-bridge-live
STATUS=SOURCE_REVIEWED_RESEARCH_MAP
SCOPE=DEVELOPMENTAL_HEART_WALL_NOT_A_COMPLETE_CELL_ATLAS

## 1. Research question

Starting from the present observation reference T0, map the mature heart wall
from outside to inside, then reconstruct each tissue's developmental origin,
event-specific BIO_TIME, spatial migration and evidence-supported lineage.
The outside-in anatomical route is a sampling/observation direction; it is NOT
the chronological order in which the layers arise.

## 2. Essential anatomical correction

The definitive heart wall is classically described as:
1. Epicardium — outer mesothelial covering.
2. Myocardium — contractile cardiac muscle.
3. Endocardium — inner endothelial lining.

Cardiac interstitium is a tissue compartment/microenvironment within the
myocardium, not a fourth concentric wall layer equivalent to these three.
Cardiac jelly is an embryonic extracellular-matrix compartment between the
early myocardial and endocardial tubes. It is remodeled during looping and
contributes to structures including trabeculae and endocardial cushions; it is
not a permanent fourth wall layer.

## 3. Developmental origin map

### A. Myocardium
- Origin: cardiogenic mesoderm; cardiomyocytes are contributed by first heart
  field (FHF) and second heart field (SHF) progenitor populations.
- FHF contributes strongly to the early heart tube and left ventricular
  myocardium; SHF cells are added progressively at the arterial and venous
  poles and contribute substantially to right ventricle, outflow tract and
  atrial/inflow regions. Exact regional contributions depend on species and
  lineage definition.
- Do not treat FHF/SHF as concentric layers or infer lineage chronology from
  subtype IDs.
- Key source: Kelly et al., Heart Fields and Cardiac Morphogenesis (2014),
  https://pmc.ncbi.nlm.nih.gov/articles/PMC4200205/

### B. Endocardium
- Origin: endothelial lineage specified from mesodermal progenitors during
  gastrulation/cardiac crescent formation; the primitive tube has an inner
  endocardial layer and outer myocardial layer.
- The exact lineage relationship between myocardium and endocardium has been
  debated. A mouse clonal and live-imaging study reports predominantly
  independent multipotent mesodermal populations specified around gastrulation
  onset, with coordinated ingression/migration; this challenges a simple
  universal shared cardiac progenitor model.
- Keep model/species and experimental method explicit; do not overgeneralize
  one mouse lineage result to all vertebrates or human embryos.
- Key sources:
  * Development of the endocardium (2010),
    https://pubmed.ncbi.nlm.nih.gov/20135106/
  * Myocardium and endocardium of the early mammalian heart tube arise from
    independent multipotent lineages specified at the primitive streak (2020),
    https://pmc.ncbi.nlm.nih.gov/articles/PMC7618247/

### C. Epicardium
- Origin: principally the proepicardial organ (PEO), a transient extracardiac
  progenitor structure associated with the septum transversum near the venous
  pole; commonly linked to lateral plate/splanchnic mesoderm.
- Mouse PEO becomes visible around E8.5; epicardial progenitors begin to
  translocate/cover the myocardium around E9.5 and later. These are approximate
  mouse event windows, not human dates and not a universal lineage lifetime.
- Epicardium supports myocardial growth by paracrine signaling and supplies
  epicardium-derived mesenchymal populations, including cardiac fibroblast
  and coronary vascular smooth-muscle lineages. Contribution proportions and
  cell fate scope are model- and lineage-tracing-dependent.
- Key sources:
  * Embryonic Heart Progenitors and Cardiogenesis (2013),
    https://pmc.ncbi.nlm.nih.gov/articles/PMC3784811/
  * Epicardial Contribution to the Developing and Injured Heart (2021),
    https://pmc.ncbi.nlm.nih.gov/articles/PMC8494983/
  * The Role of the Epicardium During Heart Development and Repair (2020),
    https://www.ahajournals.org/doi/10.1161/CIRCRESAHA.119.315857

### D. Cardiac jelly / embryonic extracellular matrix
- Position: between myocardial and endocardial tubes in the early tubular heart.
- Composition includes extracellular-matrix components such as hyaluronan and
  versican; distribution and mechanics change during the cardiac cycle.
- Function: structural and biomechanical support; its remodeling is associated
  with looping, trabeculation and endocardial cushion formation.
- It is an ECM compartment, not a lineage or a cell layer. Do not assign it a
  single CELL_ID or treat it as a permanent anatomical wall layer.
- Key source: Functional Morphology of the Cardiac Jelly in the Tubular Heart
  of Vertebrate Embryos (2019),
  https://pubmed.ncbi.nlm.nih.gov/30818886/

## 4. Outside-in observation map vs developmental chronology

OUTSIDE_IN_ANATOMICAL_OBSERVATION:
Epicardium -> Myocardium (including interstitial compartments) -> Endocardium

EARLY_TUBULAR_HEART_ARCHITECTURE:
Outer myocardium -> Cardiac jelly (ECM) -> Inner endocardium

LATER_EPICARDIAL_COVERING:
PEO specification/formation -> progenitor transfer to heart surface ->
epicardial epithelial covering -> epicardial EMT/derivative contribution

These are different maps. Do not read the outside-in anatomical stack as
"epicardium formed first, myocardium second, endocardium last". In early heart
tube stages, myocardium and endocardium are already present while epicardium
is added later.

## 5. Time architecture

Retain separate fields:
- TGPSC_CELL_TIME: project/archive label; preserve existing values.
- BIO_TIME: species-specific developmental stage and event window.
- PHYSIO_TIME: action potentials, calcium transients, contraction and flow
  measured in milliseconds/seconds/minutes.
- OBSERVATION_TIME: time at which a specimen or dataset was sampled.

Required provenance fields for future records:
SPECIES, STRAIN_OR_MODEL, EMBRYO_STAGE, BIO_TIME_EVENT, REGION,
CELL_TYPE, LINEAGE_METHOD, SPATIAL_METHOD, ASSAY, SOURCE_ID, EVIDENCE_LEVEL.

Never translate mouse E-days directly into human gestational days without a
stage-matched comparative source. Cross-sectional spatial expression is not
lineage tracing. Marker expression alone is not proof of ancestry.

## 6. Evidence matrix

| Target | Supported origin / role | Time or stage note | Evidence limit |
|---|---|---|---|
| Myocardium | FHF + SHF cardiogenic mesoderm | heart-field allocation through tube extension and chamber morphogenesis | region-specific lineage contributions vary |
| Endocardium | mesoderm-derived endothelial progenitors | specified during gastrulation/cardiac crescent; lines primitive tube | exact shared-vs-independent progenitor model has been debated |
| Epicardium | PEO near septum transversum / venous pole | mouse PEO around E8.5; surface colonization begins around E9.5 | approximate mouse windows; species and method matter |
| Cardiac jelly | ECM between early myocardium and endocardium | present in tubular heart; remodeled during looping | matrix compartment, not a cell lineage |
| Cardiac interstitium | ECM, fibroblasts, vessels and other resident/supporting cells within myocardium | dynamically remodeled across development and maturation | not a single fourth wall layer |

## 7. Internal project cross-links

- RUN010: G01_sLPM_BIOTIME_TGPSC_TIME_AXIS_RUN010_2026-12-07.md
- RUN011: G01_SLM_TO_CARDIAC_ELECTROGENESIS_RESEARCH_RUN011_2026-12-07.md
- Existing MELA/HESTA audit documents remain separate evidence tracks.
- MELA = mouse lineage-resolved dataset; HESTA = human spatial dataset.
  Never merge their units or infer lineage from HESTA spatial bins.

## 8. Next research actions

1. Trace PEO/epicardial lineage from splanchnic mesoderm using primary
   fate-mapping studies, recording species, stage, driver and limitations.
2. Compare independent vs shared myocardium/endocardium progenitor models
   using primary clonal lineage and live-imaging evidence.
3. Build a stage-matched table for mouse and human separately; do not convert
   E-days into human weeks by arithmetic.
4. Add spatial coordinates and cell-state data only with assay, tissue,
   embryo/sample and resolution metadata.
5. Test the outside-in metaphor against actual embryonic chronology; preserve
   discrepancies rather than forcing a tree-ring analogy.

## 9. Governance

- ADD_MORE_NEVER_ERASE.
- USER_PROVIDED!=VERIFIED.
- UNKNOWN_SOURCE=HOLD.
- SPATIAL_POSITION!=LINEAGE_PROOF.
- ANATOMICAL_ORDER!=DEVELOPMENTAL_CHRONOLOGY.
- CARDIAC_JELLY!=CELL_LAYER.
- INTERSTITIUM!=FOURTH_CONCENTRIC_WALL_LAYER.
- CELL_TIME!=BIO_TIME; BIO_TIME!=PHYSIO_TIME.
- SIMULATION!=REAL_OPERATION.
- No new wet-lab experiment, raw-data download, HESTA query or MELA S3/S4
  payload inspection is claimed by this document.

END=NO_EOF_NEWLINE
