# NEBULA N-001 — LYMPHATIC SYSTEM SYNTHESIS

Status: RESEARCH_SPECIFICATION / SIMULATION_ONLY
Root: 1co-TGPSC-Hold
Project: NEBULA N-001
Branch: n001-lymphatic-pathway-20261209
Version policy: NO_VERSION
Change policy: ADD_MORE_NEVER_ERASE
Evidence policy: VERIFY_BEFORE_INTEGRATION
Created: 2026-12-09 (Asia/Bangkok)

## 0. Purpose and boundary

Create an inspectable, source-linked knowledge model of the human lymphatic
system, integrating anatomy, physiology, microanatomy, immunology, lipid
transport, development, clinical correlations, and computational simulation.

This record is an educational/research specification. It is not a clinical
decision-support system, diagnosis, treatment protocol, patient-specific
recommendation, validated biomedical model, or evidence of laboratory or
clinical validation. No patient data is collected.

## 1. Executive synthesis

The lymphatic system is a predominantly one-way drainage and transport
network. It collects excess interstitial fluid and proteins, transports
immune cells and antigens through lymph nodes, absorbs dietary lipids through
intestinal lacteals, and returns lymph to the venous circulation.

Core flow:
BLOOD CAPILLARY EXCHANGE
  -> INTERSTITIAL FLUID
  -> INITIAL LYMPHATIC CAPILLARIES
  -> PRE-COLLECTORS / COLLECTING LYMPHATIC VESSELS
  -> AFFERENT LYMPHATICS
  -> LYMPH NODE SINUSES
  -> EFFERENT LYMPHATICS
  -> LYMPHATIC TRUNKS
  -> THORACIC DUCT or RIGHT LYMPHATIC DUCT
  -> VENOUS ANGLES
  -> SYSTEMIC BLOOD CIRCULATION

The route is a network with regional variation and anatomical variants, not a
single uniform pipe. Some tissues and organs have specialized drainage
patterns. Lymph nodes are distributed filters and immune-surveillance sites,
not merely passive reservoirs.

## 2. System architecture

### 2.1 Fluid-entry interface
- Initial lymphatic capillaries are blind-ended, thin-walled endothelial
  channels in the interstitium.
- Overlapping endothelial cells and anchoring structures permit fluid,
  macromolecules, and cells to enter when interstitial pressure favors entry.
- Initial lymphatics differ structurally from collecting vessels; do not
  model them as identical tubes.

### 2.2 Transport vessels
- Pre-collectors and collecting vessels conduct lymph centrally.
- Collecting vessels have intraluminal one-way valves and lymphatic smooth
  muscle; valve spacing creates functional pumping segments (lymphangions).
- Forward transport is supported by intrinsic vessel contractions and
  extrinsic forces, including skeletal-muscle movement, respiration, and
  adjacent tissue motion.
- Lymph flow is low-pressure and is not driven by a dedicated central pump
  equivalent to the heart.

### 2.3 Lymph nodes
- Afferent vessels deliver lymph to a node; efferent vessels carry lymph away.
- Major compartments include cortex/follicles (B-cell areas), paracortex
  (T-cell-rich region), medullary cords and sinuses, with macrophages,
  dendritic cells, stromal cells, and lymphocytes.
- Nodes filter particulate material and support antigen presentation,
  lymphocyte activation, and adaptive immune responses.
- A node is a dynamic immune microenvironment; filtration does not imply
  that every pathogen or malignant cell is always removed.

### 2.4 Trunks and terminal ducts
- The thoracic duct drains most of the body, including both lower limbs,
  abdomen, left thorax, left upper limb, and left side of head/neck.
- The right lymphatic duct typically drains the right upper quadrant:
  right head/neck, right thorax, and right upper limb.
- Both routes return lymph to the venous system near the internal jugular /
  subclavian venous junctions. Anatomical variation and alternative
  lymphovenous connections exist; avoid treating textbook diagrams as
  universal individual anatomy.

### 2.5 Intestinal and hepatic lymphatics
- Intestinal villus lacteals take up dietary long-chain lipids packaged into
  chylomicrons; lipid-rich lymph is called chyle.
- Intestinal lymphatic transport is a distinct metabolic route that joins
  the central lymphatic circulation.
- Hepatic lymphatics contribute substantially to lymph formation and
  transport of interstitial fluid and proteins from the liver.

### 2.6 Lymphoid organs and tissues
- Primary lymphoid organs: bone marrow and thymus (lymphocyte development
  and maturation).
- Secondary lymphoid tissues/organs: lymph nodes, spleen, tonsils, and
  mucosa-associated lymphoid tissues (immune encounter and response).
- The spleen filters blood rather than lymph; keep blood-filtering and
  lymph-filtering roles distinct in diagrams and data models.

## 3. Functional domains

A. Fluid homeostasis
   Return excess interstitial fluid and proteins to the venous circulation;
   impaired drainage can cause interstitial accumulation and lymphedema.

B. Immune surveillance
   Transport antigens, antigen-presenting cells, and lymphocytes; organize
   innate/adaptive immune interactions in lymph nodes and other lymphoid
   tissues.

C. Lipid absorption and transport
   Transport intestinal dietary lipids and fat-soluble nutrients via
   lacteals and mesenteric lymphatics.

D. Tissue-specific clearance
   Lymphatic networks support local fluid/protein balance in many tissues.
   Specialized meningeal lymphatic pathways are an active research area;
   do not equate them simplistically with all cerebrospinal-fluid clearance.

## 4. Regional drainage map — teaching-level overview

- Head and neck: superficial and deep cervical node chains; terminal
  drainage is variable and may reach either major duct depending on side
  and territory.
- Upper limb: epitrochlear and axillary pathways are important examples;
  superficial and deep routes communicate.
- Breast and thoracic wall: axillary, parasternal/internal thoracic, and
  other regional pathways; clinically important but variable.
- Abdomen: pre-aortic and lateral aortic/lumbar nodes; intestinal and
  hepatic drainage converge through abdominal trunks and cisterna chyli
  when present.
- Pelvis: iliac and sacral nodal groups.
- Lower limb: superficial inguinal and deep inguinal/popliteal pathways,
  continuing to iliac and lumbar nodes.
- Central convergence: lumbar and intestinal trunks may join at a
  cisterna chyli; its form and presence vary.

This is an orientation map, not a substitute for region-specific anatomy
references or imaging.

## 5. Mechanistic model

Represent lymph transport as a directed, valve-constrained network:
- Nodes: interstitial compartments, initial capillaries, collecting
  segments, lymph nodes, trunks, ducts, and venous entry points.
- Edges: anatomically supported drainage connections with directionality.
- State variables (simulation only): fluid volume, protein load, particle /
  antigen load, cell traffic, vessel compliance, valve competence, and
  contractile activity.
- Inputs: capillary filtration, tissue movement, respiratory pressure
  changes, intestinal lipid uptake, and immune-cell migration.
- Outputs: venous return, node retention/processing, and regional tissue
  fluid balance.

Minimum qualitative rules:
1. Lymph is formed when interstitial fluid and macromolecules enter initial
   lymphatics.
2. Collecting-vessel valves constrain net flow direction.
3. Intrinsic contractions and extrinsic compression can alter transport.
4. Afferent flow enters nodes; efferent flow exits nodes.
5. Terminal ducts return lymph to venous circulation.
6. Reduced transport capacity relative to fluid load can increase tissue
   fluid accumulation.

Do not assign numerical physiological constants unless the value, units,
population, method, and source are documented. Avoid extrapolating a
simulation to an individual patient.

## 6. Clinical and safety context

Research/education topics include primary and secondary lymphedema,
lymphangitis, lymphadenopathy, lymphatic malformations, chylothorax,
chylous ascites, lymphatic injury after surgery/radiotherapy, and lymphatic
routes of cancer spread.

Clinical interpretation requires history, examination, and appropriate
diagnostic assessment. Lymph-node enlargement is nonspecific; no single
node size, symptom, or model output establishes a diagnosis. This project
does not recommend massage, compression, exercise regimens, medication,
procedures, or cancer management for any person.

## 7. Research rooms / work packages

ROOM-LY-01 ANATOMY
  Vessel hierarchy, regional nodes, trunks, ducts, lymphoid organs,
  variants, and validated atlas references.

ROOM-LY-02 MICROANATOMY
  Lymphatic endothelial cells, button/zipper junctions, anchoring
  filaments, valves, lymphangions, stromal and sinus architecture.

ROOM-LY-03 PHYSIOLOGY
  Interstitial fluid formation, lymph formation, intrinsic/extrinsic
  pumping, pressure gradients, flow resistance, and venous return.

ROOM-LY-04 IMMUNOLOGY
  Antigen transport, dendritic cells, macrophages, B/T-cell zones,
  lymphocyte trafficking, and immune response organization.

ROOM-LY-05 INTESTINAL-LIVER
  Lacteals, chylomicrons, chyle, mesenteric drainage, hepatic lymph.

ROOM-LY-06 DEVELOPMENT-GENETICS
  Lymphatic endothelial specification, developmental signaling, valve
  formation, and primary lymphatic disorders.

ROOM-LY-07 CLINICAL-CORRELATION
  Lymphedema, inflammation, obstruction, malignancy, imaging, and
  evidence-based diagnostic boundaries.

ROOM-LY-08 COMPUTATIONAL-SIMULATION
  Directed graph, mass balance, valve failure scenarios, transport
  sensitivity, uncertainty, reproducibility, and unit tests.

ROOM-LY-09 SOURCE-AND-INTEGRITY
  Source register, claim-to-source map, conflicts, provenance, update
  history, and review status.

All rooms are logical documentation/research partitions, not separate
deployed services or connected agents.

## 8. Evidence and provenance register

S1 — NCBI Bookshelf / StatPearls, "Anatomy, Lymphatic System"
https://www.ncbi.nlm.nih.gov/books/NBK513247/
Supports system components, lymphatic capillaries, ducts, node function,
fluid balance, immune surveillance, and intestinal fat absorption.
Status: SOURCE_VERIFIED (reference identified; claim-level review required).

S2 — NCBI Bookshelf / StatPearls, "Physiology, Lymphatic System"
https://www.ncbi.nlm.nih.gov/books/NBK557833/
Supports fluid balance, lipid transport, immune function, lymphatic vessel
mechanics, and lymph-node transport.
Status: SOURCE_VERIFIED (reference identified; quantitative details need
method/population review before reuse).

S3 — NCBI Bookshelf / StatPearls, "Anatomy, Thorax, Thoracic Duct"
https://www.ncbi.nlm.nih.gov/books/NBK513227/
Supports thoracic duct course, terminal drainage, and duct function.
Status: SOURCE_VERIFIED (reference identified; anatomical variants retained).

S4 — Review, "Lymphatic Anatomy and Physiology"
https://pmc.ncbi.nlm.nih.gov/articles/PMC7394563/
Supports major drainage territories, intestinal lymphatics, and hepatic
lymphatic function.
Status: SOURCE_VERIFIED (secondary review; cross-check primary sources).

S5 — Physiological Reviews, "Development and physiological functions of the
lymphatic system: insights from human genetic studies of primary lymphedema"
https://journals.physiology.org/doi/10.1152/physrev.00006.2020
Supports development, vessel hierarchy, endothelial specialization, and
valve formation.
Status: SOURCE_VERIFIED (review; full-text access and claim-level review
may be required).

S6 — MedlinePlus, "Lymph system"
https://medlineplus.gov/ency/article/002247.htm
Patient-oriented overview of lymphatic organs, vessels, and immune role.
Status: SOURCE_VERIFIED (educational reference; not a specialist source).

Evidence rules:
- SOURCE_VERIFIED applies to the existence and identity of the cited source,
  not automatic verification of every statement in this document.
- Record claim-level source, exact section/page, publication/update date,
  study type, population, and limitations before clinical-grade reuse.
- Preserve disagreements and anatomical variants; do not force consensus.
- No fabricated DOI, PMID, quotation, measurement, dataset, or hash.

## 9. Validation plan

- Anatomy review: verify regional drainage and common variants against
  authoritative anatomy references.
- Physiology review: distinguish initial lymph formation from collecting
  vessel propulsion; check units and model assumptions.
- Immunology review: verify cellular compartments and trafficking pathways.
- Intestinal review: distinguish dietary lipid transport from general
  interstitial fluid drainage.
- Software tests (future): directionality, valve backflow constraints,
  mass-balance accounting, edge provenance, uncertainty propagation,
  and deterministic simulation fixtures.
- Independent review: require qualified subject-matter review before any
  clinical or educational high-stakes deployment.

Current validation: RESEARCH_SPECIFICATION_ONLY; no independent expert
review, clinical validation, or validated simulator is claimed.

## 10. Integration gates and governance

SOURCE -> PERMISSION -> KNOWLEDGE -> EXCHANGE -> INTEGRITY -> HOLD

- Public educational/scientific sources only for this initial record.
- No patient records, health-account data, private messages, credentials,
  API keys, or personal identifiers.
- No production application changes, deployment, external data transfer,
  medical advice, or real-world intervention.
- Additive documentation only on the authorized working branch.
- Default branch main is not to be modified or merged without explicit
  owner approval.
- Preserve this source record and all later amendments; never silently
  overwrite or delete.
- Any uncertain claim, source conflict, or unsupported quantitative
  parameter remains PENDING or HOLD.

## 11. Initial status

ANATOMY: SOURCE-BASED OVERVIEW
PHYSIOLOGY: SOURCE-BASED OVERVIEW
IMMUNOLOGY: SOURCE-BASED OVERVIEW
LIPID TRANSPORT: SOURCE-BASED OVERVIEW
DEVELOPMENT: REVIEW IDENTIFIED; CLAIM-LEVEL REVIEW PENDING
CLINICAL CORRELATIONS: EDUCATIONAL SCOPE ONLY
SIMULATOR: NOT IMPLEMENTED
CLINICAL VALIDATION: NOT ESTABLISHED
EXPERT REVIEW: PENDING
ACCOUNT-WIDE ROLLOUT: NOT AUTHORIZED / NOT PERFORMED
DISCUSSION-BOARD POSTS: NOT CREATED
