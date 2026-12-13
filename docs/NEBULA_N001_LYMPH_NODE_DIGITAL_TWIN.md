# NEBULA N-001 — LYMPH NODE DIGITAL TWIN

Status: RESEARCH_SPECIFICATION / SIMULATION_ONLY
Parent: docs/NEBULA_N001_LYMPHATIC_SYSTEM_SYNTHESIS.md
Root: 1co-TGPSC-Hold
Project: NEBULA N-001
Branch: n001-lymphatic-pathway-20261209
Version policy: NO_VERSION
Change policy: ADD_MORE_NEVER_ERASE
Evidence policy: VERIFY_BEFORE_INTEGRATION
Created: 2026-12-09 (Asia/Bangkok)

## 0. Purpose and boundary

Specify a multiscale, inspectable digital-twin research model of a human
lymph node (LN), including tissue compartments, lymph and blood entry/exit,
stromal architecture, immune-cell movement, antigen handling, and
time-dependent immune-response states.

This is a conceptual computational research specification, not a
patient-specific replica, clinical decision-support system, diagnostic
model, treatment recommendation, validated biomedical simulator, or
evidence of clinical/laboratory validation. No patient data is used.
Human lymph nodes vary by anatomical site, age, immune state, and disease;
the model must not present one idealized node as universal.

## 1. Executive model

A lymph node is a secondary lymphoid organ positioned along lymphatic
vessels. It receives tissue-derived lymph, soluble antigens, particles,
antigen-presenting cells, and some lymphocytes through afferent lymphatics.
Naive lymphocytes also enter from blood through high endothelial venules
(HEVs). The node organizes encounters between antigens, antigen-presenting
cells, B cells, T cells, and stromal networks. Lymph and cells leave through
efferent lymphatics; activated cells may also exit and recirculate.

Keep two coupled but distinct transport systems:
A. LYMPH / ANTIGEN TRANSPORT
   Tissue -> afferent lymphatic -> subcapsular sinus -> cortical /
   trabecular sinus pathways -> medullary sinus -> efferent lymphatic.
B. BLOOD / LYMPHOCYTE ENTRY
   Blood vessel -> HEV (especially paracortex) -> LN parenchyma.
These routes interact but are not interchangeable. Do not depict all
lymphocytes as entering through afferent lymph.

## 2. Gross anatomy and spatial compartments

### 2.1 Capsule, trabeculae, and hilum
- Dense connective-tissue capsule encloses the node.
- Trabeculae extend inward and provide structural support and pathways for
  vessels and connective tissue.
- The hilum is the concave region where arteries enter and veins and
  efferent lymphatic vessels typically leave.
- Afferent lymphatic vessels generally approach the convex surface.
- Node shape, number of afferent vessels, and internal geometry vary.

### 2.2 Subcapsular sinus (SCS)
- Receives lymph from afferent lymphatic vessels.
- Lined by specialized lymphatic endothelial cells (LECs).
- Contains macrophage populations positioned to sample and capture
  lymph-borne material.
- Routes fluid and material toward downstream sinus networks and
  underlying parenchymal compartments.
- Model capture as selective and probabilistic, not complete sterilization.

### 2.3 Cortical and trabecular sinuses
- Sinus channels connect the subcapsular region with deeper pathways.
- Their geometry, branching, and cellular lining influence transport and
  access of antigens/cells to LN compartments.
- Avoid assuming a single simple open channel or identical architecture
  across all nodes.

### 2.4 Cortex: B-cell follicles
- Outer cortex contains primary and secondary lymphoid follicles.
- Primary follicles are predominantly naive/resting B-cell areas.
- Secondary follicles contain germinal centers after an appropriate
  immune response; germinal centers include functionally distinct dark
  and light zones.
- Follicular dendritic cells (FDCs) retain and display native antigen /
  immune-complex material to B cells; FDCs are stromal cells and are not
  conventional hematopoietic dendritic cells.
- Germinal-center B-cell selection, proliferation, somatic
  hypermutation, affinity maturation, and differentiation are dynamic
  processes and require separate submodels if simulated.

### 2.5 Paracortex: T-cell zone
- Paracortex is enriched in T cells and conventional dendritic cells.
- Antigen-bearing dendritic cells arriving from peripheral tissues can
  interact with T cells in this region.
- Fibroblastic reticular cells (FRCs) form a supportive stromal network
  and conduit system; they help organize cell migration and provide
  chemokine and survival cues.
- HEVs are specialized blood vessels that support lymphocyte entry from
  blood into the node.

### 2.6 Medulla
- Medullary cords contain lymphocytes, plasma cells, macrophages, and
  other immune/stromal populations.
- Medullary sinuses conduct lymph toward efferent lymphatic vessels.
- Plasma cells in medullary cords can contribute antibody to lymph and
  local tissue compartments.
- Do not conflate medullary cords (cell-rich tissue) with medullary
  sinuses (lymph-conducting spaces).

### 2.7 Blood and lymphatic vasculature
- Blood vessels branch through the node; HEVs are specialized postcapillary
  venules, especially prominent in T-cell regions.
- Afferent lymphatics deliver peripheral lymph; efferent lymphatics
  provide exit from the node.
- Lymphatic endothelial subtypes vary by location and function.
- Vascular geometry and perfusion are not inferred from a static
  histology diagram.

## 3. Cell and stromal populations

Represent each population as a distinct cell class with its own location,
migration rules, state transitions, and evidence provenance.

- B cells: follicular localization; antigen recognition; activation;
  germinal-center participation; plasma-cell or memory-B-cell outcomes.
- T cells: paracortical localization; antigen-specific activation;
  helper, cytotoxic, regulatory, and memory subsets (do not collapse all
  T cells into one behavior).
- Conventional dendritic cells: antigen capture/presentation and T-cell
  priming; distinguish migratory and resident subsets where evidence
  supports it.
- Macrophages: sinus-associated capture and clearance, plus other
  compartment-specific macrophage populations.
- FDCs: stromal antigen-retention/display network in B-cell follicles;
  distinct from conventional dendritic cells.
- FRCs: reticular stromal network, conduits, chemokine support, and
  tissue organization.
- Lymphatic endothelial cells: sinus boundaries and lymph transport
  interfaces; subtype identity depends on compartment.
- HEV endothelial cells: specialized blood-to-node lymphocyte entry.
- Plasma cells: antibody-secreting differentiated B-lineage cells.
- Additional populations (neutrophils, innate lymphoid cells, mast cells,
  pericytes, fibroblast subsets) are optional extensions with explicit
  source support; never add them as generic filler.

## 4. Trafficking and immune organization

### 4.1 Entry
- Tissue-derived material and migratory antigen-presenting cells enter
  through afferent lymphatics.
- Naive lymphocytes commonly enter from blood through HEVs.
- Some lymphocytes and other cells may arrive via afferent lymph; quantify
  only when source, species, method, and context are specified.

### 4.2 Intranodal migration
- Cells move along chemokine gradients and stromal networks.
- T-cell and dendritic-cell interactions are organized in paracortical
  regions.
- B cells survey antigen in follicles and may enter germinal-center
  responses after appropriate activation.
- Cell motility is stochastic and context-dependent; do not represent
  every cell as following a deterministic fixed path.

### 4.3 Activation and differentiation
- Antigen presentation, co-stimulation, cytokines, and cell-cell contact
  jointly influence activation.
- B-cell germinal-center responses and T-cell activation are different
  processes; model them separately.
- Immune outcomes depend on antigen properties, dose, timing, host state,
  and other contextual factors. The model must not infer a clinical
  diagnosis or predict an individual's outcome.

### 4.4 Egress and recirculation
- Lymphocytes can leave through efferent lymphatics and return to blood.
- Sphingosine-1-phosphate (S1P) signaling is a key regulator of lymphocyte
  egress; represent it only in an explicitly parameterized submodel.
- Distinguish egress from cell death, retention, differentiation, and
  migration into other compartments.

## 5. Digital-twin architecture

### Layer LN-0: Anatomy graph
Nodes: capsule, SCS, cortical/trabecular sinuses, B-cell follicles,
germinal-center dark/light zones, paracortex, HEVs, medullary cords,
medullary sinuses, hilum, afferent/efferent vessels.
Edges: anatomically supported adjacency, flow, and migration links.
Every edge must have direction, compartment, evidence reference, and
uncertainty annotation.

### Layer LN-1: Fluid and antigen transport
State variables: lymph volume/flow (units and scale required), soluble
antigen load, particle load, and compartmental retention/clearance.
Rules: afferent input, sinus transit, selective capture, tissue exchange,
and efferent output.
Mass balance must be explicit; no invented rates or node-specific
constants.

### Layer LN-2: Cell populations
State variables: cell counts/densities by type and compartment, migration,
entry, proliferation, differentiation, death, and exit.
Use counts or densities only with a declared unit, tissue volume, species,
and measurement method.
Do not infer human cell counts from mouse experiments without an explicit
translation rationale.

### Layer LN-3: Immune interactions
Represent antigen presentation, receptor-specific recognition,
co-stimulation, cytokine signaling, and cell-contact events as
separate mechanisms. Avoid a single opaque "immune strength" variable.

### Layer LN-4: Time and events
Record event time, source time, observation time, model time, species,
tissue site, experimental context, parameter provenance, and model version
policy (NO_VERSION project identity; individual artifacts retain commit
and source lineage).
Support event replay and deterministic fixtures; never imply continuous
live monitoring.

### Layer LN-5: Visualization and observability
Potential views: anatomical cutaway, compartment occupancy, lymph-flow
paths, cell migration tracks, antigen retention, HEV entry, germinal-center
state, and uncertainty overlays.
Visuals must distinguish measured observations, literature-derived
parameters, assumptions, and synthetic simulation output.

## 6. Minimal simulation scenarios

SC-01 STEADY-STATE TRAFFIC
  Simulate lymph entry/exit and baseline lymphocyte exchange without
  antigen-specific activation. Verify flow direction and mass balance.

SC-02 ANTIGEN ARRIVAL
  Add a clearly synthetic antigen input through an afferent vessel. Track
  its movement through sinus compartments and selective capture.

SC-03 DENDRITIC-CELL MIGRATION
  Represent a migratory antigen-presenting cell arriving from peripheral
  tissue and entering a paracortical interaction zone.

SC-04 HEV LYMPHOCYTE ENTRY
  Represent blood-borne naive lymphocyte entry through HEV into the
  paracortex, separately from afferent lymph delivery.

SC-05 B-CELL FOLLICLE / GERMINAL-CENTER RESPONSE
  Use a qualitative state machine first; quantitative proliferation,
  mutation, selection, and affinity maturation remain disabled until
  parameter provenance and validation are adequate.

SC-06 EGRESS
  Represent activated/naive lymphocyte exit through efferent lymphatic
  pathways with explicit, evidence-based assumptions.

All scenarios are synthetic educational demonstrations, not biological
predictions or clinical forecasts.

## 7. Data model and provenance requirements

Every entity and parameter must include:
- stable_id and entity_type;
- anatomical compartment and parent/adjacency relationships;
- cell type or material type, where applicable;
- species, tissue site, age/condition context if known;
- source URL, author, publication date, source type, exact supporting
  section/figure/page, and access date;
- measured / literature-derived / inferred / assumed / synthetic label;
- units, measurement method, sample size, and uncertainty if quantitative;
- reviewer state and unresolved conflicts.

No patient-level data, personal identifiers, private clinical records,
or health-account data may be imported into this public research record.

## 8. Validation and quality gates

GATE-A ANATOMICAL TOPOLOGY
  Confirm compartments and adjacency against histology/anatomy references.
  Do not overfit a generic diagram to every anatomical site.

GATE-B FLOW CONSISTENCY
  Check afferent-to-sinus-to-efferent direction and distinguish lymph
  transport from blood-borne cell entry.

GATE-C CELL IDENTITY
  Check FDC versus conventional DC; FRC versus lymphatic endothelium;
  medullary cords versus sinuses; HEV versus lymphatic vessel.

GATE-D SPECIES / CONTEXT
  Preserve mouse/human distinction, tissue site, experimental model,
  stimulation state, and method.

GATE-E QUANTITATIVE VALIDITY
  Reject parameters without units, provenance, context, and uncertainty.
  Do not fit numerical rates from diagrams or review prose alone.

GATE-F SOFTWARE INTEGRITY
  Unit tests for graph connectivity, flow direction, mass balance,
  compartment membership, event replay, parameter bounds, and
  deterministic synthetic fixtures.

GATE-G INDEPENDENT REVIEW
  Qualified immunology/anatomy review required before any claim of
  validated educational or clinical deployment.

Current validation: specification only. No simulator implementation,
expert sign-off, clinical validation, or real-time data connection claimed.

## 9. Research workrooms

ROOM-LN-01 GROSS-ANATOMY
  Capsule, hilum, vessels, compartments, site-specific variation.

ROOM-LN-02 HISTOLOGY-STROMA
  Sinus lining, reticular network, FRC/FDC/LEC/HEV distinction.

ROOM-LN-03 LYMPH-ANTIGEN-FLOW
  Afferent input, sinus transit, antigen capture, efferent output.

ROOM-LN-04 IMMUNE-CELL-TRAFFICKING
  HEV entry, intranodal migration, egress and recirculation.

ROOM-LN-05 B-CELL-GERMINAL-CENTER
  Follicles, dark/light zones, selection, plasma and memory outcomes.

ROOM-LN-06 T-CELL-DENDRITIC
  Antigen presentation, T-cell zones, activation and differentiation.

ROOM-LN-07 COMPUTATIONAL-TWIN
  Graph, state variables, simulation engine, visual layers and tests.

ROOM-LN-08 EVIDENCE-AND-VALIDATION
  Claim-source map, quantitative provenance, conflicts, peer review.

Rooms are logical research/documentation partitions, not separate deployed
services, agents, or continuously operating systems.

## 10. Source register

S1 — "The lymph node at a glance – how spatial organization optimizes the
immune response" (review; PMC).
https://pmc.ncbi.nlm.nih.gov/articles/PMC7063836/
Supports LN compartments, afferent/efferent flow, B-cell follicles,
paracortex, FRC networks, HEVs, and lymphocyte entry.
Status: SOURCE_VERIFIED as an identified review; claim-level details
must be checked against the relevant figures/sections.

S2 — "Leukocyte Trafficking in Lymphatic Vessels" (review; PMC).
https://pmc.ncbi.nlm.nih.gov/articles/PMC9524389/
Supports lymphatic sinus routes and leukocyte trafficking concepts.
Status: SOURCE_VERIFIED as an identified review; species/context must be
retained for quantitative claims.

S3 — "New tools for immunologists: models of lymph node function from cells
to tissues" (Frontiers in Immunology, 2023).
https://www.frontiersin.org/journals/immunology/articles/10.3389/fimmu.2023.1183286/full
Supports multiscale modeling, spatial compartments, stromal networks,
and the need for models linking cells to tissue.
Status: SOURCE_VERIFIED as an identified review; model parameters remain
unverified until traced to primary experiments.

S4 — NCBI Bookshelf, "Anatomy, Lymph Nodes" (StatPearls).
https://www.ncbi.nlm.nih.gov/books/NBK557717/
Supports capsule, cortex, paracortex, medulla, sinuses, HEVs, and
lymphatic vessel anatomy.
Status: SOURCE_VERIFIED as an identified educational reference.

S5 — "The Impact of Mast Cells on the Anatomy, Cellular Communication, and
Molecular Immune Network of Lymph Nodes" (Clinical Reviews in Allergy &
Immunology, 2025).
https://pmc.ncbi.nlm.nih.gov/articles/PMC11965237/
Recent review of LN architecture and cell communication. Treat specialized
or emerging claims cautiously and trace to primary sources before modeling.
Status: SOURCE_VERIFIED as an identified review; primary-source audit pending.

Evidence rule:
SOURCE_VERIFIED means the reference itself was identified, not that every
claim or numerical parameter in this specification has been independently
validated. No fabricated DOI, PMID, quotation, cell count, flow rate,
constant, or hash is permitted.

## 11. Implementation backlog

P0 — Build a static, source-linked anatomy graph with compartment labels.
P0 — Encode separate lymph-flow and blood-to-node cell-entry pathways.
P0 — Add entity/source schemas and evidence-state vocabulary.
P1 — Add deterministic synthetic fixtures and topology/mass-balance tests.
P1 — Create an explorable cutaway visualization only after design brief
      and target platform are defined in the Product Design workflow.
P2 — Add cell-migration and antigen-capture agent models with explicit
      uncertainty and parameter lineage.
P2 — Add germinal-center submodel only after primary-source parameter
      review and domain-expert assessment.

## 12. Governance and status

SOURCE -> PERMISSION -> KNOWLEDGE -> EXCHANGE -> INTEGRITY -> HOLD

- Additive documentation only on the authorized working branch.
- Default branch main remains untouched.
- No clinical recommendations, patient data, credentials, or private
  account data.
- No external messages, email, financial transactions, purchases,
  deployments, or third-party writes.
- No claim of GitHub Discussions publication unless an actual discussion
  is created and read back.
- If a claim or parameter is unresolved, mark PENDING or HOLD.
- Preserve this specification and all future amendments; do not erase
  earlier sources or lineage.

Initial status:
ANATOMY: SOURCE-BASED OVERVIEW
HISTOLOGY: SOURCE-BASED OVERVIEW
IMMUNE TRAFFICKING: SOURCE-BASED OVERVIEW
QUANTITATIVE PARAMETERS: NOT ESTABLISHED
SIMULATOR: NOT IMPLEMENTED
VISUAL PROTOTYPE: NOT CREATED
EXPERT REVIEW: PENDING
CLINICAL VALIDATION: NOT ESTABLISHED
DISCUSSION-BOARD PUBLICATION: NOT PERFORMED
ACCOUNT-WIDE ROLLOUT: NOT PERFORMED
