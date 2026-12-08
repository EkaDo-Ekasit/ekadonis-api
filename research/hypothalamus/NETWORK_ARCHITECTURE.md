# HYPOTHALAMUS NETWORK — Architecture

## Purpose
A qualitative, directed, provenance-aware network joining peripheral inputs, hypothalamic nuclei and cell populations, pituitary outputs, peripheral endocrine effectors, autonomic pathways and behavioral/homeostatic outputs.

## Scientific basis
The hypothalamus is a distributed integrator of endocrine, autonomic and behavioral responses. Its neurons have diverse functions and interact through direct, indirect and multisynaptic pathways. The 2025 HYPOMAP study combined single-nucleus sequencing of 433,369 human hypothalamic cells with spatial transcriptomics. It reported broad human–mouse cell-type conservation with notable exceptions. Species and evidence labels therefore remain explicit; rodent circuit findings are not automatically human-equivalent.

## Node classes
- Inputs: light timing, osmolality, effective circulating volume, thermal afferents, leptin, insulin, ghrelin and stress-related signals.
- Hypothalamic nuclei/cell populations: SCN, POA, PVN, SON, ARC POMC, ARC AgRP/NPY, VMH, DMH and LHA orexin.
- Neuroendocrine/pituitary: CRH, TRH, GnRH, ACTH, TSH, LH/FSH, GH, AVP and oxytocin.
- Peripheral effectors: adrenal cortisol, thyroid T3/T4, gonadal steroids and pineal melatonin.
- Outputs: thirst, energy behavior, sleep/arousal, thermoregulation and autonomic modulation.

## Edge semantics
Each edge has direction, sign, mechanism, evidence class and provenance. Positive/negative signs represent qualitative influence, not necessarily direct synaptic excitation/inhibition. Some edges are multi-synaptic, indirect or distributed. HPG feedback varies by sex and reproductive phase; no universal feedback sign is implied.

## Baseline model
NETWORK_MODEL.json defines a typed graph and a qualitative update equation. Node states are normalized to [-1,+1] for visualization only. Coefficients are illustrative, not physiological constants. No units of firing rate, hormone concentration, receptor occupancy, clinical reference interval or minutes/hours are implied.

The Python engine propagates qualitative states in discrete steps, accepts normalized perturbations, bounds output, and rejects unknown nodes or out-of-range inputs. This is a teaching demonstrator, not a validated biological model.

## Extension roadmap
1. Species-specific subgraphs and cell populations using human and animal atlases.
2. Explicit pulse generators for GnRH, GH and other pulsatile outputs only when source-backed parameters exist.
3. Circadian oscillators with explicit phase, period and entrainment assumptions.
4. Delays and multi-compartment pituitary/peripheral feedback.
5. Model comparison and sensitivity analysis with parameter provenance.
6. Human validation before any claim of human predictive validity.

## Six-room routing
M01 homeostasis/safety; M02 circadian timing; M03 neural network; M04 source lineage/evidence; M05 endocrine physiology; M06 comparative neurobiology.

## Non-goals
No diagnosis, treatment, dosing, patient-specific forecasting, hormone-level estimation, brain-scan interpretation or complete digital twin.

## Additional integrated branches
- GH/IGF-1: hypothalamic GHRH and somatostatin provide opposing pituitary somatotroph inputs; GH supports peripheral IGF-1 production, with feedback.
- Prolactin: tuberoinfundibular dopamine is represented as tonic inhibitory input to pituitary lactotrophs.
- Osmoregulation: OVLT/SFO osmosensory regions connect osmotic input to thirst and magnocellular AVP pathways; vasopressin connects to renal water reabsorption.
These are high-level functional relations; cell populations, species, context and indirect pathways remain important.
