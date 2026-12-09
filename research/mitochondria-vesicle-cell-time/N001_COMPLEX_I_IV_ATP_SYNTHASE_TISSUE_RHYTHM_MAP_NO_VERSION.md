# N001 — COMPLEX I–IV × ATP SYNTHASE TISSUE RHYTHM MAP
Date: 2026-12-09
Mode: SIMULATION_ONLY
Version: NO_VERSION
Branch: n001-bridge-live
Rule: ADD_MORE_NEVER_ERASE
Parent: N001_ATP_ELECTRON_SYMPHONY_NO_VERSION.md
Scope: literature-grounded research map; not patient data, not an experimental result, not a validated unified pathway

## 1. Map purpose
Map the electron-transfer rhythm across mitochondrial Complex I–IV and ATP synthase (Complex V), then annotate how fuel preference, oxygen availability, ATP demand and cell identity differ in heart, brain, kidney and lymphatic tissues. "Rhythm" means ordered biochemical coupling and context-dependent flux over time; it does not imply that every tissue runs at the same rate or that a circadian oscillation has been measured.

## 2. Shared mitochondrial core (inner mitochondrial membrane)
Electron donors:
- Matrix NADH -> Complex I (NADH:ubiquinone oxidoreductase).
- Succinate oxidation at Complex II (succinate dehydrogenase; FAD is enzyme-bound) -> CoQ.
- Fatty-acid and selected amino-acid oxidation can pass electrons through ETF / ETF:QO to CoQ.
- Cytosolic NADH reducing equivalents reach the respiratory chain through shuttles: malate-aspartate (matrix NADH / Complex I entry) or glycerol-3-phosphate (mitochondrial GPD2 / CoQ entry). NADH itself does not freely cross the inner membrane.

Ordered electron path:
NADH -> CI -> CoQ/CoQH2 -> CIII -> cytochrome c -> CIV -> O2 -> H2O
Succinate/FAD-linked and ETF-linked routes enter at CoQ and then follow CIII -> cytochrome c -> CIV.

Complex / event table:
- CI: oxidizes NADH, reduces ubiquinone; pumps protons from matrix to intermembrane space.
- CII: oxidizes succinate to fumarate, transfers electrons via enzyme-bound FAD/Fe-S to ubiquinone; does NOT pump protons.
- CIII: cytochrome bc1 / Q-cycle; transfers electrons from CoQH2 to cytochrome c and contributes to proton translocation.
- CIV: cytochrome c oxidase; transfers electrons to oxygen, forming water; contributes to proton translocation and consumes matrix protons in water formation.
- CV / ATP synthase: proton flow down the electrochemical gradient through Fo drives rotation/conformational changes in F1, catalysing ADP + Pi -> ATP. CV is the ATP-forming machine, not an electron carrier.

Proton bookkeeping:
CI, CIII and CIV are the proton-translocating complexes; CII is not. The proton-motive force contains electrical potential (DeltaPsi_m) and chemical pH-gradient (Delta pH). ATP synthase uses this force. ATP export/import and phosphate transport also consume/affect the energetic budget; therefore do not infer a universal ATP-per-electron or ATP-per-substrate number without specifying system, coupling, transport and assay conditions.

## 3. Tissue-specific rhythm cards

### T01 — HEART
Primary cell types: cardiomyocytes; separately annotate endothelial cells, fibroblasts, vascular smooth muscle and resident immune cells.
Fuel / electron supply:
- Healthy adult myocardium is metabolically flexible; fatty acids often provide a major share, with glucose, lactate, ketone bodies and amino-acid contributions varying with workload, feeding, hormones and disease.
- Beta-oxidation supplies NADH, ETF-linked electrons and acetyl-CoA; pyruvate/lactate oxidation and TCA supply NADH/FAD-linked electrons.
- CI entry is important for NADH oxidation; CII and ETF-linked inputs converge at CoQ.
Electron / ATP rhythm:
Fuel oxidation -> NADH / ETF-linked reducing equivalents -> CI or CoQ entry -> CIII -> cytochrome c -> CIV -> O2 reduction -> proton-motive force -> CV ATP synthesis.
ATP distribution and buffering:
- ATP supports myosin ATPase, SERCA calcium reuptake, Na+/K+-ATPase and other ion/transport work.
- Creatine kinase / phosphocreatine shuttle buffers local ATP demand between mitochondria and myofibrils; adenylate kinase is an additional adenylate buffer.
Coupling signals / timing:
- Beat-to-beat Ca2+ cycling and workload change ATP demand rapidly; mitochondrial Ca2+ can modulate dehydrogenase activity, but direction and magnitude depend on physiological context.
- Record heart rate/workload, oxygen delivery, substrate availability, Ca2+ handling, PCr/ATP and mitochondrial respiration separately.
Cautions:
- Do not assign a single fixed fuel fraction to all hearts.
- Tissue homogenate averages cardiomyocytes with non-myocytes.
- Heart failure, ischemia and hypertrophy can remodel substrate preference and respiratory function; disease state is a separate stratum.

### T02 — BRAIN
Primary cell types: neurons, astrocytes, oligodendrocytes, microglia, endothelial/pericyte cells; do not collapse them into one "brain cell".
Fuel / electron supply:
- Neurons have high ATP demand for Na+/K+ gradients, action potentials, synaptic vesicle cycling and neurotransmitter handling; mitochondrial OXPHOS is important.
- Astrocytes use substantial glycolysis and can exchange lactate and other metabolites with neurons; astrocytes also have active mitochondria and OXPHOS. Do not describe them as exclusively glycolytic.
- Neuron and astrocyte metabolic cooperation varies by region, activity and state.
Electron / ATP rhythm:
Glucose/lactate/other substrate oxidation -> TCA NADH/FAD-linked inputs -> CI/CII/other CoQ entry -> CIII -> cytochrome c -> CIV -> O2 -> proton-motive force -> CV.
ATP distribution and buffering:
- ATP powers ion-gradient restoration, synaptic transmission, vesicle recycling and cellular maintenance.
- PCr/CK and adenylate buffering may support rapid local demand; annotate cell type and subcellular compartment.
Coupling signals / timing:
- Synaptic activity and firing patterns can change local ATP demand; astrocytic glycolysis and lactate exchange are context-dependent, not a universal one-way pipeline.
- Record brain region, cell type, stimulation/task state, oxygen/glucose availability and sampling interval.
Cautions:
- Bulk brain measurements conceal cell-type differences.
- Culture findings and in-vivo flux should not be treated as equivalent.
- Avoid hard-coding a universal neuron:astrocyte ATP contribution.

### T03 — KIDNEY
Primary cell types / segments: proximal tubule S1/S2/S3, thick ascending limb (TAL), distal convoluted tubule (DCT), collecting duct, podocyte, glomerular endothelial and mesangial cells.
Fuel / electron supply:
- Proximal tubule S1/S2: high transport work, abundant mitochondria, strong fatty-acid oxidation and OXPHOS dependence; glutamine and other substrates can contribute.
- Proximal S3 has lower oxygen availability and can rely relatively more on glycolysis than S1/S2.
- TAL and DCT have high ion-transport work and segment-specific mitochondrial metabolism; substrate and glycolytic contributions differ.
- Inner medullary regions have lower oxygen tension and greater reliance on glycolysis than well-oxygenated cortical segments.
Electron / ATP rhythm:
For OXPHOS-reliant segments: FAO / pyruvate / glutamine -> acetyl-CoA/TCA -> NADH to CI; succinate/FAD-linked and ETF inputs to CoQ -> CIII -> cytochrome c -> CIV -> O2 -> proton-motive force -> CV.
For relatively glycolytic/hypoxic segments: glycolysis supplies substrate-level ATP; mitochondrial ETC contribution is constrained by oxygen and cell state.
ATP distribution and buffering:
- ATP supports Na+/K+-ATPase and coupled solute transport; transport workload and oxygen use are linked.
- Record segment and membrane domain; do not assume all nephron segments have the same ATP budget.
Cautions:
- Kidney cortex-to-medulla oxygen gradient is central.
- Many segmental maps rely on animal models or isolated tubules; label species and model.
- Ischemia can disproportionately affect highly oxidative proximal tubules.
- Never treat "kidney" as one homogeneous metabolic compartment.

### T04 — LYMPHATIC SYSTEM
Primary cell types: lymphatic endothelial cells (LECs) in initial lymphatics, collecting vessels and lymphatic valves; separately annotate lymph-node stromal cells, macrophages, dendritic cells, lymphocytes and other immune cells.
Fuel / electron supply:
- LECs often prefer glycolysis even when oxygen is available, especially in lymphangiogenic contexts.
- Fatty-acid beta-oxidation supports lymphatic vessel growth and can supply acetyl-CoA, NADH and ETF-linked electrons; ketone oxidation and mitochondrial respiration also contribute in context.
- Do not infer that all LECs, vessel regions or disease states share one metabolic profile.
Electron / ATP rhythm:
Glycolysis can make ATP directly without requiring CI–IV. In parallel, FAO / TCA can feed NADH to CI and ETF-linked electrons to CoQ; succinate can feed CII; shared downstream route is CoQ -> CIII -> cytochrome c -> CIV -> O2 -> proton-motive force -> CV.
ATP distribution and buffering:
- ATP supports endothelial barrier integrity, junctional remodeling, migration, valve function and vessel maintenance; annotate which process/cell type is measured.
- Immune cells have activation- and subset-dependent glycolytic/OXPHOS programs; do not substitute immune-cell metabolism for LEC metabolism.
Cautions:
- Lymph is a transported fluid, not an ATP delivery conduit.
- Lymphatic endothelial metabolism and immune-cell metabolism are different branches.
- Evidence for lymphangiogenesis does not automatically prove the same pathway dominates mature vessel maintenance.

## 4. Cross-tissue synchronization model
Shared biochemical backbone:
FUEL -> NADH / FAD-linked / ETF electrons -> CI or CoQ entry -> CIII -> cytochrome c -> CIV -> O2/H2O
CI + CIII + CIV -> proton-motive force
proton-motive force + ADP + Pi -> CV -> ATP
ATP -> tissue-specific work -> ADP/AMP/Pi -> CK / AK / nucleotide recycling and fuel oxidation.

Tissue-specific demand gates:
- Heart: contraction + Ca2+ cycling + ion gradients.
- Brain: electrical signaling + synaptic work + glial support.
- Kidney: transepithelial solute transport + Na+/K+-ATPase, segment-specific oxygen supply.
- Lymphatic: barrier/junctions + migration/valves + vessel growth; glycolytic and mitochondrial branches coexist.

No common "metronome" is assumed. The shared sequence is conserved, while substrate choice, electron entry, ATP demand and flux vary by cell type, region, physiological state and time.

## 5. Measurement / time-series contract
Each observation must include:
- species; organ; anatomical region; cell type; nephron segment or lymphatic vessel class where relevant
- mitochondrial compartment; complex/transport protein; substrate and inhibitor condition
- assay: high-resolution respirometry or extracellular flux (OCR/ECAR), ATP synthesis rate, ATP/ADP/AMP concentration, DeltaPsi_m, ROS, isotope tracing, PCr/ATP (31P-MRS) or other method
- units; normalization (cell count, protein, mitochondrial mass, tissue mass); calibration and quality controls
- flux vs concentration; basal, ATP-linked, maximal, reserve and non-mitochondrial respiration where assay supports them
- oxygen, glucose, fatty acid, lactate, ketone and glutamine conditions
- timestamp/timezone; circadian phase; feeding; exercise/workload; stress/ischemia; temperature; age and disease state
- source ID; evidence grade; species/model; validation status; limitations

Do not use OCR alone as ATP production rate. Do not use ATP concentration alone as ATP flux. Do not infer Complex-specific activity from total OCR without appropriate inhibitors/substrates and controls. No time-series means no claim of rhythm or circadian oscillation.

## 6. Evidence gates
ESTABLISHED_CORE_MECHANISM: general electron-transfer/proton-coupling mechanism supported by established biochemistry.
TISSUE_REVIEW_SUPPORTED: tissue profile supported by cited review; not a universal quantitative law.
MODEL_DEPENDENT: evidence derived from animal, isolated tissue, culture or disease model; keep model label.
PENDING_PRIMARY_SOURCE: needs primary-study review and precise citation.
NOT_MEASURED: no local assay data supplied.
NOT_RUN: no local computational or experimental validation executed.
U_HOLD: unresolved provenance, identity or meaning.
No diagnostic, treatment, efficacy or patient-specific conclusion is established.

## 7. Source anchors
1. Zhao et al., 2019, Mitochondrial electron transport chain, ROS generation and uncoupling (Review): https://pmc.ncbi.nlm.nih.gov/articles/PMC6559295/
2. Vercellino & Sazanov, 2022, The assembly, regulation and function of the mitochondrial respiratory chain: https://www.nature.com/articles/s41580-021-00415-0
3. Mitochondria in health, disease, and aging, Physiological Reviews: https://journals.physiology.org/doi/10.1152/physrev.00058.2021
4. Cardiac mitochondrial fusion, fission and mitophagy review: https://pmc.ncbi.nlm.nih.gov/articles/PMC9125524/
5. Neuron–astrocyte metabolic unit review, Nature Metabolism (2025): https://www.nature.com/articles/s42255-025-01404-9
6. Kidney mitochondrial energetics review: https://pmc.ncbi.nlm.nih.gov/articles/PMC5965678/
7. Bioenergetics: evolutionary basis of progressive kidney disease, Physiological Reviews: https://journals.physiology.org/doi/10.1152/physrev.00029.2022
8. Mitochondrial bioenergetics: coupling of transport to tubular mitochondrial metabolism: https://pmc.ncbi.nlm.nih.gov/articles/PMC11145760/
9. Molecular and metabolic orchestration of the lymphatic vasculature: https://www.nature.com/articles/s41467-023-44133-x
10. Role of lymphatic endothelial cell metabolism in lymphangiogenesis and disease (2024): https://pmc.ncbi.nlm.nih.gov/articles/PMC11119333/

## 8. Preservation and operational status
USER_PROVIDED != VERIFIED
UNKNOWN_SOURCE = HOLD
VERIFY_BEFORE_INTEGRATION
ADD_MORE_NEVER_ERASE
SIMULATION_ONLY
VERSION = NO_VERSION
This is a literature-grounded map, not a validated unified biological network. No local assay dataset was supplied; no flux, rhythm, clinical outcome or treatment effect is claimed. Existing atlas and ATP Symphony files remain unchanged.
