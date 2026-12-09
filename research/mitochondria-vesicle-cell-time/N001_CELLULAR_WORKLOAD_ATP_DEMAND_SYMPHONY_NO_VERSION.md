# N001 — CELLULAR WORKLOAD × ATP DEMAND SYMPHONY
Date: 2026-12-09
Mode: SIMULATION_ONLY
Version: NO_VERSION
Branch: n001-bridge-live
Rule: ADD_MORE_NEVER_ERASE
Parent:
- N001_ATP_ELECTRON_SYMPHONY_NO_VERSION.md
- N001_COMPLEX_I_IV_ATP_SYNTHASE_TISSUE_RHYTHM_MAP_NO_VERSION.md
Scope: literature-grounded conceptual map; no patient data, no measured flux,
no clinical validation, and no claim of a single universal ATP-demand equation.

## 1. Purpose
Connect four tissue-specific workloads to ATP consumption and then to
cellular ATP resupply:
1) cardiac Ca2+ cycling and contraction;
2) neuronal synaptic activity;
3) renal epithelial Na+ transport;
4) lymphatic endothelial cell (LEC) migration.

Keep workload, ATP hydrolysis, ATP concentration, ATP synthesis rate, oxygen
consumption, and electron-transport flux as distinct variables. A demand signal
does not itself measure ATP flux.

## 2. Shared demand-to-supply loop
CELLULAR WORKLOAD
-> ATP-consuming molecular machines
-> ATP hydrolysis (usually ATP -> ADP + Pi; some reactions form AMP)
-> local ADP/Pi and energy-state signalling
-> substrate-level phosphorylation and/or mitochondrial OXPHOS response
-> NADH/FAD-linked electron input
-> CI or CII/ETF-QO -> CoQ -> CIII -> cytochrome c -> CIV -> O2
-> proton-motive force (CI, CIII, CIV)
-> Complex V / ATP synthase
-> ATP available to cellular work.

Important distinctions:
- Glycolysis can make ATP by substrate-level phosphorylation without ETC.
- Complex II and ETF-QO deliver electrons to CoQ; they do not pump protons.
- ATP synthase uses proton-motive force; it is not an electron carrier.
- ATP concentration can remain stable while synthesis and consumption both rise.
- Do not infer ATP production rate from ATP concentration, OCR alone, or workload.
- Creatine kinase/PCr and adenylate kinase are buffering/replenishment branches,
  not substitutes for measuring mitochondrial ATP synthesis.

## 3. Tissue workload modules

### 3.1 HEART — Ca2+ cycling / excitation-contraction coupling
Work sequence:
action potential -> L-type Ca2+ entry -> RyR2-mediated SR Ca2+ release
-> Ca2+ binds troponin C -> actomyosin cross-bridge cycling/contraction
-> Ca2+ removal and SR refilling -> relaxation and readiness for next beat.

ATP demand nodes:
- Myosin ATPase: cross-bridge detachment/reset and cycling.
- SERCA2a: ATP-dependent Ca2+ reuptake into sarcoplasmic reticulum.
- Na+/K+-ATPase: restores Na+/K+ gradients.
- NCX: extrudes Ca2+ using Na+ electrochemical gradient; not a direct ATPase,
  but its Na+ load is ultimately supported by Na+/K+-ATPase.
- Other basal and membrane transport processes remain in scope.

Supply coupling:
increased workload/Ca2+ cycling and ADP availability can stimulate mitochondrial
oxidative metabolism. Matrix Ca2+ can regulate Ca2+-sensitive dehydrogenases
(e.g. PDH regulation via phosphatase, isocitrate dehydrogenase and alpha-KGDH),
supporting NADH supply. This is context-dependent regulation, not a fixed
linear Ca2+-to-ATP meter.

Avoid:
- assigning one universal percentage of cardiac ATP to myosin or SERCA;
- assuming every increase in cytosolic Ca2+ means mitochondrial Ca2+ rises
  proportionally;
- treating NCX as an ATP-hydrolysing pump.

### 3.2 BRAIN — synaptic activity / synaptoenergetics
Work sequence:
action potential and presynaptic depolarization -> Ca2+ entry -> vesicle
exocytosis -> neurotransmitter action -> vesicle endocytosis/reacidification/
refilling -> ion-gradient restoration and synaptic readiness.

ATP demand nodes:
- Na+/K+-ATPase: restores Na+ and K+ gradients after electrical activity.
- PMCA and SERCA: clear cytosolic Ca2+ where applicable.
- V-type H+-ATPase: acidifies synaptic vesicles to support transmitter loading.
- Vesicle endocytosis/recycling, priming and protein disassembly machinery.
- Axonal transport and postsynaptic ion-gradient restoration.
- Astrocytes: K+ buffering, glutamate uptake/metabolism and metabolic support.

Supply coupling:
local glycolysis and mitochondrial OXPHOS both contribute. Neurons and
astrocytes must remain distinct cell populations; their relative contribution
varies by region, activity, substrate and experimental conditions.

Avoid:
- a single fixed ATP budget for all synapses or brain regions;
- assuming lactate transfer is always one-way or obligatory;
- equating firing frequency with measured ATP synthesis rate.

### 3.3 KIDNEY — epithelial Na+ reabsorption
Core energetic architecture:
basolateral Na+/K+-ATPase hydrolyses ATP and maintains low intracellular Na+.
This electrochemical gradient drives apical secondary-active Na+-coupled
transport and exchange.

Segment-specific examples:
- Proximal tubule: NHE3, SGLT2/SGLT1, NaPi and other Na+-coupled transport.
- Thick ascending limb: NKCC2; K+ recycling via ROMK contributes to lumen-positive
  voltage and paracellular divalent-cation transport.
- Distal convoluted tubule: NCC.
- Connecting tubule/collecting duct: ENaC, with segment/cell-specific regulation.
Na+/K+-ATPase is the primary ATP-consuming engine for much of transcellular
Na+ reabsorption; apical cotransporters generally use the gradient rather than
hydrolysing ATP directly.

Supply coupling:
renal epithelial ATP supply is segment-dependent and linked to transport work,
oxygen availability and substrate use. Proximal tubule and medullary segments
must not be represented as metabolically identical.

Avoid:
- treating the whole kidney as one cell type or one fuel profile;
- claiming all filtered Na+ reabsorption is transcellular;
- using filtered Na+ load alone as a direct measured ATP-flux value.

### 3.4 LYMPHATIC SYSTEM — LEC migration
Work sequence:
guidance/growth-factor signalling -> cell polarity -> protrusion and actin
polymerization -> adhesion formation/turnover -> actomyosin contraction and
rear retraction -> membrane/cargo trafficking -> migration.

ATP demand nodes:
- Actin-associated remodelling and myosin motor activity.
- Adhesion turnover and cytoskeletal tension.
- Membrane trafficking, polarity maintenance and ion homeostasis.
- Cell maintenance and, when occurring, proliferation are separate workloads.

Supply coupling:
LECs can preferentially use glycolysis even when oxygen is available.
Glycolysis can support rapid ATP demand during migration. FAO, ketone oxidation,
mitochondrial respiration and lipid handling also contribute to lymphatic
endothelial biology; distinguish migration from proliferation and vessel
development/maintenance.

Avoid:
- assuming migration ATP is supplied exclusively by mitochondria;
- assuming FAO is the dominant ATP source for LEC migration;
- conflating LECs with lymphocytes or other lymph-node immune/stromal cells.

## 4. Cross-tissue comparison
HEART: Ca2+ cycling + myosin work -> SERCA/myosin/ion-pump ATP demand.
BRAIN: synaptic transmission -> Na+/K+ restoration + vesicle-cycle ATP demand.
KIDNEY: Na+ reabsorption -> basolateral Na+/K+-ATPase ATP demand.
LYMPHATIC: LEC migration -> actin/myosin/adhesion ATP demand.

Shared currency: ATP hydrolysis produces ADP/Pi (or AMP in selected reactions).
Shared mitochondrial response: substrate oxidation -> reducing equivalents ->
ETC proton pumping -> ATP synthase, when oxygen and coupling permit.
Non-shared feature: the dominant ATP-consuming machinery and preferred ATP
supply route differ by cell type, anatomical segment and physiological state.

## 5. Suggested measurement schema
For every observation record:
- species, organ/region, cell type and cell state;
- workload proxy (Ca2+ transient/beat rate/force; firing or synaptic event rate;
  segmental Na+ flux; migration speed/persistence/adhesion dynamics);
- ATP-consuming process and compartment;
- ATP, ADP, AMP, Pi measurement method and units;
- ATP synthesis/consumption flux method, if measured;
- OCR/ECAR or isotope-tracing method and substrate conditions;
- O2, nutrient, temperature, workload and stimulation conditions;
- normalization (cell number, protein, tissue mass, mitochondrial content);
- timepoint, sampling interval, circadian phase if measured;
- source, evidence type, model system and limitations.

## 6. Interpretation and safety gates
- Workload proxies are not ATP-flux measurements.
- ATP/ADP ratio or energy charge is not a direct synthesis-rate measurement.
- OCR is not automatically Complex I-, III- or IV-specific; use appropriate
  substrate/inhibitor controls and report assay context.
- A single timepoint cannot establish a rhythm or circadian oscillation.
- Do not compare ATP values across different assay platforms without validation.
- No patient-specific inference, diagnosis, treatment recommendation or clinical
  validation is made by this conceptual map.
- Keep species/model evidence labelled; do not silently generalize animal data.

## 7. Lineage and status
This record extends the ATP Electron Symphony and the Complex I-IV / ATP Synthase
Tissue Rhythm Map. It does not replace either parent and does not modify the six
Atlas room files. Cross-room integration remains a separate, explicit operation.

Status: SIMULATION_ONLY | NO_VERSION | APPEND_ONLY | LITERATURE_GROUNDED
Rule: ADD_MORE_NEVER_ERASE
