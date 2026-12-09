# N001 — PERTURBATION–RESPONSE MATRIX
Date: 2026-12-09
Mode: SIMULATION_ONLY
Version: NO_VERSION
Branch: n001-bridge-live
Rule: ADD_MORE_NEVER_ERASE
Parents:
- N001_ATP_ELECTRON_SYMPHONY_NO_VERSION.md
- N001_CELLULAR_WORKLOAD_ATP_DEMAND_SYMPHONY_NO_VERSION.md
- N001_ATP_DEMAND_SUPPLY_COUPLING_MATRIX_NO_VERSION.md
Scope: experimental-design framework only. No wet-lab experiment was run,
no local data were supplied, no doses are prescribed, and no clinical use
or therapeutic recommendation is intended.

## 1. Objective
Test whether a defined cellular workload perturbation changes ATP turnover
and how the cell meets that demand through OXPHOS, glycolysis or substrate
switching. Separate acute response, adaptation and recovery.

Core sequence:
BASELINE -> PERTURBATION -> RESPONSE TIME COURSE -> WASHOUT/STOP -> RECOVERY

For each condition, record:
- workload proxy;
- ATP consumption/turnover readout;
- ATP, ADP, AMP pools and/or dynamic ATP:ADP sensor;
- mitochondrial OCR and non-mitochondrial OCR;
- ECAR plus corrected PER/glycoPER where possible;
- substrate uptake/oxidation or isotope-tracing evidence;
- viability, cell count and mitochondrial content;
- recovery kinetics and return-to-baseline criteria.

## 2. Experimental logic and design
Use one primary perturbation axis at a time before factorial combinations.
Use biological replicates, technical replicates, randomization and blinded
analysis where practical. Establish cell-specific assay conditions, dynamic
range and non-toxic perturbation windows in pilot work. Do not transfer
concentrations, pacing rates, stimulation parameters or inhibitor exposure
times between cell types without validation.

Three temporal phases:
A. Baseline: stable workload and media/oxygen conditions; obtain repeated
   baseline measures and assess sensor drift.
B. Perturbation: apply a defined workload or pathway perturbation; measure
   early, intermediate and sustained responses at pre-specified timepoints.
C. Recovery: remove/stop the stimulus where appropriate; measure ATP/ADP,
   workload, OCR/PER and viability until recovery or persistent change is clear.

Separate:
- workload perturbation (changes cellular work);
- supply-pathway perturbation (changes substrate or ATP-generation route);
- damage/toxicity (loss of viability or membrane integrity);
- adaptation (persistent altered phenotype after repeated/prolonged stimulus).

## 3. Tissue-specific perturbation-response matrix

### 3.1 HEART — cardiomyocyte Ca2+ cycling and contraction
Primary workload perturbation:
- controlled electrical pacing across a validated range;
- quantify beat rate, Ca2+ transient amplitude/decay, shortening/force and
  relaxation, not pacing rate alone.

Supply perturbations / mechanistic probes:
- substrate availability comparison (e.g. glucose, fatty acid, lactate or ketone
  conditions) under matched workload and oxygen;
- carefully validated probes of Ca2+ handling or mitochondrial respiration
  may be used as mechanistic controls, with viability and contractility monitored.
- distinguish acute mitochondrial Ca2+ signalling from chronic Ca2+ overload.

Response panel:
- cytosolic and mitochondrial Ca2+ dynamics where feasible;
- myosin/SERCA-related workload indicators;
- ATP turnover or calibrated ATP/ADP sensor;
- PCr/ATP (e.g. 31P methods where suitable);
- OCR, ATP-linked OCR, maximal respiratory capacity and corrected glycolytic
  proton efflux;
- lactate release and substrate oxidation.

Expected testable pattern:
- increased pacing/workload may increase ATP turnover and respiratory demand;
- mitochondrial Ca2+ may help match oxidative metabolism to workload;
- if demand exceeds oxygen/substrate/coupling capacity, ATP/PCr recovery may
  lag, contractile function may deteriorate, or stress signals may rise.
Do not assume OCR or ATP concentration must rise monotonically with pacing.

Controls / confounders:
- unstimulated and sham-electrode controls;
- matched temperature, oxygenation, substrate and cell maturity;
- monitor arrhythmia-like irregularity, cell injury, ROS and viability;
- distinguish short-term physiological pacing from prolonged tachypacing injury.

### 3.2 BRAIN — neuronal synaptic activity and astrocyte support
Primary workload perturbation:
- defined electrical, field or optogenetic stimulation with recorded firing/
  synaptic output; use stimulation-off recovery periods.
- quantify presynaptic release or vesicle cycling where possible.

Cell-resolved design:
- neuron-only, astrocyte-only and co-culture/slice conditions as distinct arms;
- measure neuronal and astrocytic ATP dynamics separately where possible.

Supply perturbations / mechanistic probes:
- controlled glucose availability and alternative-substrate conditions;
- validated perturbation of glycolysis or mitochondrial ATP production as
  mechanistic controls, paired with neuronal output and viability;
- avoid interpreting a broad inhibitor effect as proof of one cell-specific route.

Response panel:
- electrophysiology/firing and synaptic transmission;
- vesicle exocytosis/endocytosis or recycling readouts;
- ATP/ADP sensor dynamics in neuronal and astrocytic compartments;
- OCR, corrected glycoPER, lactate/glucose flux;
- extracellular K+ clearance and glutamate uptake for astrocytes.

Expected testable pattern:
- activity increases ion-gradient restoration and vesicle-cycle energy demand;
- neurons may increase direct glucose use during stimulation;
- astrocytes have their own K+/glutamate-clearance workload and may change
  glycolysis and respiration;
- direction and magnitude of lactate exchange are context-dependent.
A stable ATP pool does not exclude high ATP turnover.

Controls / confounders:
- unstimulated, sham-stimulation and activity-blocked controls where appropriate;
- verify firing and synaptic response rather than assuming stimulation worked;
- separate neuronal and astrocytic signals and account for cell composition;
- control temperature, oxygen, glucose and developmental/maturation state.

### 3.3 KIDNEY — nephron-segment Na+ transport
Primary workload perturbation:
- use segment-identified epithelial preparations and quantify Na+ transport;
- compare basal transport with a defined transporter-specific perturbation.

Segment-specific probes:
- proximal tubule: NHE3 and Na+-coupled cotransport (e.g. SGLT/NaPi);
- thick ascending limb: NKCC2;
- distal convoluted tubule: NCC;
- connecting tubule/collecting duct: ENaC.
Use appropriate validated inhibitors or genetic tools for the model; do not
treat these transporters as interchangeable.

Response panel:
- transepithelial or segmental Na+ flux;
- Na+/K+-ATPase activity and membrane localization where relevant;
- ATP turnover / ATP:ADP dynamics;
- OCR and corrected glycoPER under controlled oxygen;
- oxygen consumption per unit Na+ transported;
- substrate utilization and lactate release.

Expected testable pattern:
- reducing apical Na+ entry can lower the downstream Na+ load on basolateral
  Na+/K+-ATPase and alter oxygen consumption;
- magnitude and direction at whole-kidney level cannot be inferred directly
  from one segment;
- local oxygen limitation can uncouple transport demand from available OXPHOS.
Report Na+ transport efficiency only with clearly defined units and assay scope.

Controls / confounders:
- segment identity and species;
- oxygen gradients, flow/shear and epithelial polarity;
- matched sodium, potassium, chloride, pH and hormonal conditions;
- verify inhibitor target engagement and epithelial viability;
- distinguish transcellular from paracellular transport.

### 3.4 LYMPHATIC — LEC migration and metabolic support
Primary workload perturbation:
- induce a defined migration response using validated growth-factor or
  guidance conditions; use live-cell imaging.
- quantify speed, persistence, directionality, protrusion, polarity and adhesion
  turnover rather than scratch closure alone.

Supply perturbations / mechanistic probes:
- compare controlled glucose availability and glycolysis perturbation;
- assess FAO/CPT1A or mitochondrial contribution as separate mechanistic arms;
- where FGFR signalling is perturbed, measure glycolysis, FAO and cell state
  independently because compensatory metabolic flexibility can occur.

Response panel:
- migration metrics and actin/adhesion dynamics;
- ATP/ADP sensor or ATP turnover paired to live migration;
- OCR, corrected glycoPER and lactate release;
- glucose uptake and, where possible, isotope tracing of glucose, fatty acid
  and glutamine carbon;
- proliferation, apoptosis/viability and cell count as separate outcomes.

Expected testable pattern:
- LEC migration is strongly supported by glycolytic ATP production;
- FAO may support selected biosynthetic/proliferative functions or compensate
  under altered signalling/metabolic conditions;
- OCR need not rise in proportion to migration speed.
Do not conflate migration with proliferation or vessel sprouting.

Controls / confounders:
- migration assay controls (vehicle, no-gradient/no-growth-factor);
- distinguish proliferation from migration (e.g. time-lapse tracking and
  independent proliferation readout);
- verify LEC identity, viability, density and matrix stiffness;
- control oxygen, glucose and growth-factor exposure.

## 4. Cross-tissue response signatures to test
Signature A — demand matched:
workload rises; ATP turnover rises; OCR and/or glycoPER rise; ATP/ADP pool
remains relatively stable; recovery is prompt.

Signature B — supply-limited:
workload rises; ATP turnover rises; ATP/ADP or PCr state deteriorates; workload
performance falls or recovery is delayed; OCR may plateau or fail to increase.

Signature C — glycolytic compensation:
workload rises; glycoPER/lactate rises; OCR changes little or is insufficient;
ATP pool may be maintained transiently. Confirm with corrected PER and
orthogonal glucose/lactate flux.

Signature D — mitochondrial capacity limitation:
ADP-stimulated respiration or maximal electron-transfer capacity is low under
defined permeabilized-cell assay conditions, while workload-associated demand
is high. This is capacity evidence, not proof of in-vivo failure.

Signature E — adaptation:
repeated/prolonged perturbation changes baseline substrate use, transporter
expression, mitochondrial content or recovery kinetics. Do not call this an
acute demand response.

## 5. Data table schema
One row per biological replicate × condition × timepoint:
sample_id, species, model, tissue, region, cell_type, segment, maturation,
condition_id, perturbation_class, perturbation_identity, perturbation_level,
exposure_duration, recovery_time, workload_proxy, workload_unit,
ATP_turnover_method, ATP_turnover_value, ATP_pool, ADP_pool, AMP_pool,
ATP_ADP_ratio, OCR_total, OCR_nonmitochondrial, OCR_mitochondrial,
OCR_ATP_linked, ECAR, PER, glycoPER, lactate_flux, glucose_uptake,
substrate_tracer, substrate_oxidation, oxygen_level, temperature, pH,
cell_viability, cell_count, protein_or_DNA, mitochondrial_content,
normalization_method, assay_platform, technical_replicate, biological_replicate,
source, evidence_class, limitations.

Use null/UNKNOWN rather than fabricated values. Preserve units and raw data.

## 6. Analysis plan
- plot each time series with baseline, perturbation and recovery phases;
- calculate within-sample change from baseline and area-under-response curve;
- compare workload-normalized ATP turnover only when numerator and denominator
  are measured in compatible units;
- calculate OCR/Na+ transport efficiency only for segment-matched data;
- model cell type, segment, oxygen and substrate as explicit factors;
- report effect size, uncertainty interval, biological n and technical n;
- do not pool incompatible assay platforms or species without a justified model;
- predefine missing-data, outlier and normalization rules before analysis.

## 7. Assay validity and stop gates
- Validate perturbation target engagement and assay dynamic range.
- Titrate inhibitors and uncouplers in pilot experiments; no universal dose.
- Monitor viability, membrane integrity, pH, temperature and oxygen.
- Correct OCR for non-mitochondrial oxygen consumption.
- ECAR is not glycolysis-specific; prefer corrected PER/glycoPER and orthogonal
  lactate/glucose measurements.
- ATP concentration is a pool, not ATP turnover.
- Permeabilized-cell ADP-stimulated respiration is a capacity test, not intact
  physiological demand.
- Stop interpretation if workload response is absent, viability fails, or
  cell identity/segment is uncertain.
- A single timepoint does not demonstrate a rhythm or circadian pattern.

## 8. Literature anchors
Cardiac pacing and Ca2+:
- https://pmc.ncbi.nlm.nih.gov/articles/PMC3153943/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5350475/
- https://journals.physiology.org/doi/full/10.1152/ajpheart.00536.2024
Neuronal stimulation and metabolism:
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5559896/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC3948126/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5816174/
Renal Na+ transport and oxygen:
- https://pmc.ncbi.nlm.nih.gov/articles/PMC5210208/
- https://pubmed.ncbi.nlm.nih.gov/27707706/
LEC migration and metabolic flexibility:
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6693514/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC8498002/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC10725466/
Extracellular flux methods:
- https://pmc.ncbi.nlm.nih.gov/articles/PMC11374971/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC10561364/
- https://www.agilent.com/cs/library/usermanuals/public/103592-400_Seahorse_XF_ATP_Rate_kit_User_Guide.pdf

## 9. Lineage and status
Extends the ATP Demand–Supply Coupling Matrix and earlier workload/ETC maps.
Does not replace parent records or modify the six Atlas room files.
No experiment was executed and no empirical response values are claimed.

Status: SIMULATION_ONLY | NO_VERSION | APPEND_ONLY | EXPERIMENTAL_DESIGN
Rule: ADD_MORE_NEVER_ERASE
