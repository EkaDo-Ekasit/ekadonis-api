# N001 — ATP DEMAND–SUPPLY COUPLING MATRIX
Date: 2026-12-09
Mode: SIMULATION_ONLY
Version: NO_VERSION
Branch: n001-bridge-live
Rule: ADD_MORE_NEVER_ERASE
Parents:
- N001_ATP_ELECTRON_SYMPHONY_NO_VERSION.md
- N001_COMPLEX_I_IV_ATP_SYNTHASE_TISSUE_RHYTHM_MAP_NO_VERSION.md
- N001_CELLULAR_WORKLOAD_ATP_DEMAND_SYMPHONY_NO_VERSION.md
Scope: qualitative, literature-grounded comparison framework; no local assay
dataset, no measured rates, no patient data, no clinical validation.

## 1. Purpose and interpretation
Compare workload proxy, ATP consumption, ADP-linked respiratory response,
OCR/ECAR and substrate dependency by cell type and tissue. This matrix is a
research design and evidence map, not a set of measured values.

Keep distinct:
- workload proxy: what the cell is doing;
- ATP consumption: rate of ATP hydrolysis by cellular processes;
- ATP concentration/pool: amount at a timepoint;
- ADP response: respiratory response to ADP under defined assay conditions;
- OCR: oxygen consumption rate;
- ECAR/PER: extracellular acidification/proton efflux;
- ATP production flux: rate of ATP synthesis via OXPHOS and glycolysis.

A stable ATP pool can coexist with high ATP turnover. Workload, ATP concentration,
OCR or ECAR alone cannot establish ATP consumption or ATP synthesis rate.

## 2. Qualitative coupling matrix

Legend:
- HIGH / MODERATE / VARIABLE refer to qualitative biological relevance, not
  calibrated magnitudes or direct comparisons between tissues.
- ADP response describes expected respiratory-control behaviour when ADP is
  available to mitochondria; it is not a claim that adding ADP to intact cells
  is a valid or physiological perturbation.
- OCR/ECAR direction is a hypothesis to test under controlled workload changes,
  not a guaranteed signature.

| Cell / tissue | Workload proxy | Main ATP-consuming processes | ATP consumption evidence / readout | ADP response | OCR expectation | ECAR / glycolytic expectation | Substrate dependency |
|---|---|---|---|---|---|---|---|
| Cardiomyocyte | Ca2+ transient amplitude/decay, beat rate, force, pressure-work, relaxation | Myosin ATPase, SERCA2a, Na+/K+-ATPase | ATP turnover/ATPase flux; PCr-to-ATP transfer by 31P-MRS; ATP/ADP sensor is pool/state not flux | Demand-side ADP can stimulate OXPHOS; PCr/CK buffers local ATP/ADP | Often rises with workload if O2 delivery and coupling adequate | Glycolysis may rise with workload; not a one-to-one proxy for total ATP | FAO important in healthy adult heart; glucose, lactate, ketones and amino acids vary with state |
| Neuron | Action-potential/firing rate, synaptic event rate, vesicle release/recycling | Na+/K+-ATPase, PMCA/SERCA, vesicle V-ATPase, endocytosis/recycling, axonal transport | ATP consumption requires flux method or calibrated sensor/time series; firing rate is proxy only | Activity-derived ADP load can increase oxidative and glycolytic ATP regeneration; local compartmentation matters | May increase with sustained synaptic activity; depends on region, cell state and substrate | Glycolytic flux can rise locally; ECAR is not a direct neuronal glycolysis measurement in mixed cultures | Glucose is major; lactate/ketone use and astrocyte-derived substrate support are context-dependent |
| Astrocyte | K+ clearance, glutamate uptake, Ca2+ signalling, process activity | Na+/K+-ATPase, glutamate uptake-associated ion pumping, Ca2+ handling, biosynthesis | ATP/ADP sensors plus uptake/ion-flux workload; separate from neuron | ADP-linked OXPHOS response coexists with substantial glycolytic capacity | Variable; mitochondria contribute to ATP and metabolic support | Often substantial glycolytic contribution; quantify glycoPER or lactate flux rather than raw ECAR | Glucose, glycogen-derived glucose, lactate/other substrates; availability and region matter |
| Proximal tubule (S1/S2/S3) | Segment-specific Na+ reabsorption, transport rate, filtered load under defined conditions | Basolateral Na+/K+-ATPase supports apical Na+-coupled transport (e.g. NHE3, SGLT, NaPi) | Ouabain-sensitive ATPase/transport component; ATP turnover or oxygen cost per transport unit | Transport-derived ADP can stimulate mitochondrial respiration; substrate and O2 conditions modify response | Generally substantial OXPHOS/OCR in oxygenated cortex; segment-specific | Glycolytic contribution may vary; hypoxia or injury changes profile | FAO and other oxidative substrates important; glucose/glutamine use varies by segment and state |
| Thick ascending limb (TAL) | NKCC2-dependent NaCl reabsorption, transport work, medullary O2 context | Na+/K+-ATPase; supporting ion-gradient and transport machinery | Segment-resolved Na+ flux and ATP/oxygen cost; do not substitute whole-kidney values | ADP response depends on mitochondrial capacity and local oxygen availability | OXPHOS important; medullary oxygen limitation can constrain OCR | Glycolysis may contribute more under lower O2; quantify directly | Oxidative substrates plus glycolytic adaptation; exact mix varies by species and segment |
| Distal convoluted tubule / collecting duct | NCC or ENaC-mediated Na+ transport; hormone/state-controlled transport | Na+/K+-ATPase and supporting transport | Segment-specific transport/ATPase assays; avoid extrapolating proximal tubule values | ADP response expected if mitochondrial ATP supply is engaged; quantify by segment | Variable by segment, cell type and hormonal state | Variable; do not infer from whole-kidney ECAR | Substrate profile is segment- and state-dependent; evidence less uniform than broad kidney summaries |
| Lymphatic endothelial cell (LEC) | Migration speed, persistence, polarity, protrusion rate, adhesion turnover; distinguish proliferation | Actin remodelling, myosin motors, focal-adhesion turnover, membrane trafficking, ion homeostasis | ATP turnover during migration; ATP sensor paired with live-cell motility and cell-number normalization | Mitochondrial ADP-stimulated capacity can be measured in permeabilized cells, but migration-associated ATP supply may be predominantly glycolytic | May be modest or not track migration linearly; mitochondrial roles remain in lymphatic biology | Glycolytic proton efflux/lactate can be prominent during migration; raw ECAR needs correction | Glucose/glycolysis prominent for migration; FAO more relevant to selected lymphangiogenic/proliferative and biomass processes; ketone oxidation and OXPHOS also contribute in context |

## 3. ADP response: assay-specific meaning
Do not conflate two different experiments:

A. Intact-cell workload coupling:
- stimulate the physiological workload (pacing/Ca2+ cycling, synaptic activity,
  Na+ transport, or LEC migration);
- measure ATP turnover and OCR/ECAR over time;
- ADP is generated intracellularly by ATP-consuming reactions and is not simply
  dosed extracellularly to intact cells.

B. Permeabilized-cell or isolated-mitochondria respiratory capacity:
- provide defined substrates and controlled ADP concentration;
- measure ADP-stimulated OXPHOS respiration (commonly State 3 under the
  relevant protocol), then quantify leak and maximal electron-transfer capacity
  using protocol-specific additions;
- report substrate-inhibitor sequence, oxygen concentration, temperature,
  normalization and respiratory-control metrics.
These are capacity tests under artificial assay conditions, not direct measures
of physiological ATP demand in intact tissue.

## 4. OCR / ECAR interpretation rules
- OCR includes mitochondrial and non-mitochondrial oxygen consumption. Isolate
  mitochondrial OCR with suitable ETC inhibitor controls.
- OCR is not ATP synthesis rate unless coupling, proton leak, non-mitochondrial
  OCR and substrate/P-O assumptions are addressed.
- ECAR measures extracellular acidification, not glycolysis uniquely. Respiratory
  CO2 and other acid-producing/releasing processes contribute.
- Prefer proton efflux rate (PER) or glycolytic PER (glycoPER) with buffer
  capacity and mitochondrial acidification correction where applicable.
- Pair extracellular flux with lactate release, glucose uptake, isotope tracing,
  ATP-rate calculations or other orthogonal assays.
- Oligomycin-sensitive OCR can estimate ATP-linked respiration only within
  the limitations of the assay and after appropriate correction.

## 5. Recommended experimental panel by module
HEART:
- workload: paced rate + Ca2+ transient + force/shortening;
- supply: OCR, glycolytic PER, lactate, substrate titration;
- energy: ATP/ADP/AMP, PCr/ATP by 31P-MRS where suitable;
- controls: myosin/SERCA/ion-pump workload perturbations; oxygen delivery.

BRAIN:
- neuron and astrocyte cultures or cell-resolved preparations separately;
- workload: electrophysiology or synaptic stimulation, vesicle cycling, K+
  clearance/glutamate uptake;
- supply: OCR + glycoPER + lactate/glucose flux;
- energy: compartment-targeted ATP/ADP sensors with calibrated dynamic range;
- controls: viability, firing/synaptic output, cell composition and maturation.

KIDNEY:
- isolate/identify nephron segment and epithelial cell type;
- workload: segmental Na+ transport (NHE3/SGLT, NKCC2, NCC, ENaC as appropriate);
- supply: OCR + glycoPER under controlled oxygen and substrate conditions;
- energy: ATP turnover/ATPase activity paired with Na+ flux;
- controls: transport inhibitors, oxygen gradients, species and segment labels.

LYMPHATIC:
- distinguish migration, proliferation and vessel maintenance;
- workload: live-cell migration speed/persistence, polarity, protrusions and
  adhesion turnover;
- supply: OCR + glycoPER/lactate flux under defined glucose and oxygen;
- energy: ATP sensor/turnover readout during migration;
- controls: cell viability, cell number, migration independent of proliferation,
  LEC identity and growth-factor conditions.

## 6. Normalization and metadata
Every result must include:
- species, model, tissue/region, cell type, cell state and passage/maturation;
- workload stimulus and exact timing;
- assay platform, protocol, medium, buffer capacity, temperature, pH and O2;
- substrates and concentrations; inhibitors and sequence;
- OCR/ECAR/PER units and correction method;
- ATP/ADP/AMP assay method and whether pool or flux;
- normalization to viable cell count, protein, DNA or mitochondrial content;
- biological and technical replicate counts;
- time course, baseline, recovery and circadian phase if actually measured;
- source, DOI/URL, evidence type, limitations and uncertainty.

## 7. Evidence and uncertainty
- Heart: strong mechanistic evidence for ATP-consuming myosin/SERCA/Na-K pump
  and ADP-linked oxidative matching; quantitative fractions vary by condition.
- Brain: strong evidence that synaptic activity requires ATP for ion gradients
  and vesicle cycling; cell type, region and compartment matter.
- Kidney: strong evidence that Na+ reabsorption is powered by basolateral
  Na+/K+-ATPase; segment-specific metabolism and oxygen context matter.
- LEC: evidence supports high glycolytic contribution to migration; do not
  generalize proliferation/FAO findings to migration ATP supply.
- No cross-tissue numerical ATP demand ranking is assigned because workloads,
  cell sizes, normalization, species and assay methods are not harmonized.

## 8. Source anchors
Heart:
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4552539/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11290709/
- https://www.jacc.org/doi/full/10.1016/j.jacc.2021.02.057
Brain:
- https://www.nature.com/articles/s41583-021-00535-8
- https://journals.physiology.org/doi/full/10.1152/physrev.00062.2017
- https://pmc.ncbi.nlm.nih.gov/articles/PMC12612006/
Kidney:
- https://www.nature.com/articles/s41467-021-21301-5
- https://pmc.ncbi.nlm.nih.gov/articles/PMC4386267/
- https://journals.physiology.org/doi/full/10.1152/physrev.00029.2022
Lymphatic:
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11119333/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC10725466/
Assay interpretation:
- https://pmc.ncbi.nlm.nih.gov/articles/PMC10561364/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5409486/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC8479256/

## 9. Lineage and operational status
This file extends the three parent records listed above. It does not replace
them and does not modify the six Atlas room files. No experimental data were
provided or generated in this task. No numerical flux, rhythm, diagnosis,
treatment effect or clinical validation is claimed.

Status: SIMULATION_ONLY | NO_VERSION | APPEND_ONLY | LITERATURE_GROUNDED
Rule: ADD_MORE_NEVER_ERASE
