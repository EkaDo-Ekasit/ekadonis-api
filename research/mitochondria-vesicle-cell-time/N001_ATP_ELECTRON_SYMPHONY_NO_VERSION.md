# N001 — ATP ELECTRON SYMPHONY
Date: 2026-12-09
Mode: SIMULATION_ONLY
Version: NO_VERSION
Branch: n001-bridge-live
Rule: ADD_MORE_NEVER_ERASE
Scope: research architecture; not a validated unified biological pathway

## Purpose
Extend the existing six-room Human–Mitochondria–Organ–Cell-Time Atlas backwards from ATP to its substrates, redox donors, electron-transfer routes, proton-motive force and ATP-forming reactions; then follow ATP use, ADP/AMP formation and nucleotide recycling. Preserve original records and lineage. This file is an append-only derivative; it does not replace room files.

## Core principle
ATP is not the first node. Trace:
nutrient / stored fuel -> catabolism -> reducing equivalents (NADH, FADH2 and other electron donors)
-> electron-transfer systems (where applicable) -> ion electrochemical gradient (where applicable)
-> ATP-forming reaction -> ATP distribution/use -> ADP + Pi / AMP -> buffering, salvage and resynthesis.

Not every ATP-forming route uses the mitochondrial electron transport chain. Substrate-level phosphorylation and phosphagen/adenylate buffering must remain separate branches.

## A. ATP-forming routes and energy buffers

### A1. Glycolysis — cytosol
Glucose -> glycolytic intermediates -> pyruvate.
ATP is formed directly by substrate-level phosphorylation at phosphoglycerate kinase and pyruvate kinase steps. Net ATP yield depends on the entry route and shuttle/cell context. Under anaerobic or oxygen-limited conditions, lactate dehydrogenase regenerates NAD+ so glycolysis can continue; lactate formation itself does not produce an additional ATP.

### A2. Pyruvate oxidation and TCA cycle — mitochondrial matrix
Pyruvate dehydrogenase produces acetyl-CoA and NADH. TCA oxidation produces NADH and FADH2; succinyl-CoA synthetase produces GTP or ATP by substrate-level phosphorylation (isoform/tissue dependent). Most TCA-derived energy reaches oxidative phosphorylation through reducing equivalents, not direct ATP formation.

### A3. Oxidative phosphorylation — inner mitochondrial membrane
NADH donates electrons to Complex I. Succinate-derived electrons enter through Complex II. Other entry routes include electron-transfer flavoprotein (ETF) / ETF:ubiquinone oxidoreductase from fatty-acid and selected amino-acid oxidation. Electrons reduce ubiquinone (CoQ), pass through Complex III, cytochrome c and Complex IV, and ultimately reduce molecular oxygen to water.
Complexes I, III and IV contribute to proton translocation; Complex II does not pump protons. The resulting proton-motive force (membrane potential + pH gradient) drives F0F1 ATP synthase to phosphorylate ADP using inorganic phosphate. Electron transfer does not convert electrons directly into ATP.

### A4. Fatty-acid oxidation
Fatty-acid activation and carnitine-dependent transport (for relevant long-chain fatty acids) precede mitochondrial beta-oxidation. Beta-oxidation generates acetyl-CoA, NADH and FAD-linked reducing equivalents; electrons enter the respiratory chain through NADH/Complex I and ETF/CoQ-linked routes. It supports ATP generation indirectly through TCA and oxidative phosphorylation; it is not one single direct ATP-forming reaction.

### A5. Amino-acid and ketone-body oxidation
Amino-acid carbon skeletons enter glycolysis, pyruvate oxidation or TCA at multiple points; deamination/transamination and nitrogen disposal must be tracked separately. Ketone bodies are converted to acetyl-CoA in extrahepatic tissues (liver lacks the key SCOT/OXCT1 step for ketone-body utilization). Their carbon then enters TCA and oxidative phosphorylation. These routes are substrate supply, not universally direct ATP synthesis.

### A6. Phosphocreatine / creatine kinase buffer
PCr + ADP + H+ <-> creatine + ATP.
This rapidly buffers ATP near sites of demand, especially in muscle, heart and brain. It transfers phosphoryl potential; it is not a net primary energy source and must be linked to PCr regeneration.

### A7. Adenylate kinase (AK)
2 ADP <-> ATP + AMP.
This interconverts adenylates and can support ATP buffering during high demand. It does not create free energy from nothing; net direction depends on concentrations, compartment and isoenzyme.

### A8. Nucleoside diphosphate kinase (NDPK)
NTP + NDP <-> NDP + NTP (phosphoryl transfer; substrate identity depends on the reaction).
Track as nucleotide-phosphate exchange, not as a primary energy-generation pathway.

### A9. Other context-specific substrate-level phosphorylation
Include other kinase-mediated phosphate transfers only when the organism, tissue, enzyme and reaction are explicitly specified. Do not import microbial pathways (for example, acetate kinase) into the human map without a species firewall.

## B. Electron movement and redox bookkeeping
1. Identify the fuel and the enzyme reaction that removes electrons.
2. Record the electron carrier produced (NADH, FAD-linked ETFH2, reduced CoQ, etc.) and its compartment.
3. Record the carrier's entry point: Complex I, Complex II, ETF:QO/CoQ, or another explicitly documented route.
4. Follow CoQ -> Complex III -> cytochrome c -> Complex IV -> O2 -> H2O for the canonical mitochondrial chain.
5. Track proton translocation separately from electron movement. Do not label Complex II as a proton pump.
6. Record membrane potential, pH gradient and proton-motive force as distinct but coupled measures.
7. Track ATP synthase, ADP/Pi supply, adenine nucleotide translocase (ANT/SLC25A4 family) and mitochondrial phosphate carrier (SLC25A3) as separate steps.
8. Include oxygen availability, coupling/uncoupling, proton leak, ROS handling and respiratory control as contextual modifiers; do not infer ATP flux from oxygen presence alone.

## C. Shuttle and compartment links
- Malate-aspartate shuttle: transfers cytosolic reducing equivalents into mitochondrial NADH pool; record tissue/isoenzyme context.
- Glycerol-3-phosphate shuttle: transfers cytosolic reducing equivalents to the CoQ pool through mitochondrial glycerol-3-phosphate dehydrogenase.
- NADH does not freely cross the inner mitochondrial membrane; distinguish transfer of reducing equivalents from transport of NADH itself.
- Keep cytosolic glycolysis, mitochondrial matrix reactions, inner-membrane electron transfer and intermembrane-space proton accumulation as distinct compartments.

## D. ATP use, ADP/AMP and recovery
ATP hydrolysis powers cellular work including actomyosin contraction, ion pumps, biosynthesis, transport and signaling. Record reaction-specific products (ADP or AMP), Pi/PPi, compartment and ATP-consuming enzyme.
AMP may rise as adenylate balance changes. AMP is an energy-state signal and can regulate AMPK; AMPK coordinates energy conservation and metabolic adaptation. Do not equate AMPK activation with direct ATP synthesis.
Include adenylate salvage and de novo purine synthesis as nucleotide-pool maintenance routes, not as immediate ATP production. Track total adenylate pool (ATP + ADP + AMP), adenylate energy charge only when all required measurements and compartment are available.
Important ambiguity preserved from source atlas: "AMPs" may mean AMP (adenosine monophosphate) or antimicrobial peptides. Keep separate identifiers:
- AMP_ADENOSINE_MONOPHOSPHATE
- AMP_ANTIMICROBIAL_PEPTIDES
Do not merge them.

## E. Cross-room Symphony map
- Room 01 Genome & Epigenome: encode enzyme/gene identity, isoforms, variants and tissue expression; sequence annotation is not proof of enzyme activity.
- Room 02 Mitochondrial Peptide Atlas: Humanin, SHLPs and MOTS-c remain a distinct peptide-signaling research branch; do not infer that MDPs directly create ATP or control ETC flux without peptide-, tissue- and assay-specific evidence.
- Room 03 Energy & Ion Homeostasis: canonical home for fuel flux, NAD+/NADH, FAD-linked carriers, ATP/ADP/AMP, Pi, CoQ, ETC, H+ gradient, Ca2+, Na+/K+-ATPase and AMPK.
- Room 04 Organelle & Vesicle Network: ER-mitochondria contacts/MAM, calcium/lipid exchange, lysosome and vesicle traffic; links are context-specific and not proof of ATP transfer through vesicles.
- Room 05 Organ–Signal Network: heart, skeletal muscle, brain, kidney, liver, gut, immune and lymphatic tissues; annotate tissue-specific substrate use, ATP demand and cell type.
- Room 06 Cell Time & Aging: timestamp, timezone, circadian phase, feeding, exercise, stress, temperature, age/developmental state and sampling delay.

## F. Tissue-specific interpretation
Heart: continuous oxidative ATP demand; integrate fatty-acid, glucose, lactate and ketone substrate flexibility, PCr/CK buffering, Ca2+ cycling, contraction and ion pumping.
Brain: high ATP demand for ion gradients and synaptic activity; distinguish neurons, astrocytes and other cell types; include glycolysis/lactate exchange as context-dependent.
Skeletal muscle: separate resting, contraction and recovery; PCr depletion/recovery and fiber type matter.
Kidney: segment-specific transport workload and mitochondrial/glycolytic phenotype; Na+/K+-ATPase demand varies by nephron segment.
Liver: substrate processing, glycogen, fatty-acid oxidation and ketogenesis; distinguish ketone production from ketone utilization.
Gut: epithelial transport, barrier maintenance, microbiome-derived metabolites and cell type; do not assume one fuel preference for all gut cells.
Lymphatic/immune: distinguish lymphatic endothelial cells, lymph nodes and immune-cell subsets; annotate migration, activation and tissue context. Do not assume lymph is an ATP transport fluid.

## G. Data contract for every edge / time-series observation
Required fields:
- record_id; source_room; target_room
- from_node; to_node; relation_type (SUBSTRATE_FLOW, ELECTRON_TRANSFER, PROTON_TRANSLOCATION, PHOSPHORYLATION, ATP_HYDROLYSIS, BUFFERING, SIGNALING, TRANSPORT)
- species; tissue; cell_type; subcellular_compartment
- enzyme_or_complex; substrate; product; electron_donor; electron_acceptor
- measured_variable; value; unit; method; flux_or_concentration
- timestamp; timezone; circadian_phase; feeding_state; exercise_or_stress_context
- evidence_grade; source_id; validation_status; limitations
Never compare concentration with flux as if they were the same. Never infer pathway flux from a single static concentration.

## H. Evidence and validation gates
SUPPORTED_MECHANISM: canonical mechanism supported by established biochemistry.
SOURCE_SUPPORTED: specific external source supports the stated claim.
PENDING_REVIEW: indexed but not yet checked against primary sources.
HYPOTHESIS: proposed relationship, not established.
NOT_MEASURED: no relevant assay data.
NOT_RUN: computational or experimental validation not executed.
U_HOLD: unresolved identity, source or provenance.
No clinical efficacy, diagnostic or treatment claim is created by this atlas.

## I. Required validation work
1. Review primary biochemical sources for each enzyme/reaction and add source IDs.
2. Validate tissue-specific isoenzymes and compartments.
3. Add stoichiometry only with explicit conditions and source; do not hard-code a universal ATP yield per glucose.
4. Distinguish electron flux, oxygen-consumption rate, proton motive force, ATP synthesis rate and ATP concentration.
5. Verify assay methods, calibration, normalization and sampling time.
6. Keep human and non-human pathways separated.
7. Keep all unmeasured or unverified edges pending.

## Preservation / operational status
USER_PROVIDED != VERIFIED
UNKNOWN_SOURCE = HOLD
ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION
SIMULATION_ONLY
VERSION = NO_VERSION
Existing six-room source files are preserved. This derivative does not overwrite them.
GitHub write status applies only to this file and companion cross-link file when committed. No external systems, Slack channels, Gmail/Outlook, Supabase or Vercel projects are modified by this record.
