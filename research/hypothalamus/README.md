# HYPOTHALAMUS — Neuroendocrine Homeostasis Integration

**Parent:** NEBULA N-001  
**Mode:** SIMULATION ONLY / REFERENCE ONLY / NO_VERSION  
**Status:** source-backed research architecture; not a clinical model or deployed physiology simulator.

## Mission
Represent the hypothalamus as a distributed, context-dependent network that integrates neural, endocrine, autonomic, circadian and peripheral physiological signals. Link nuclei and cell populations to pituitary pathways, peripheral glands, homeostatic effectors and feedback loops.

## Scientific framing
The hypothalamus is part of the ventral diencephalon and works with the pituitary and distributed brain/body pathways. It is not a single command center with one nucleus per function. Its nuclei contain heterogeneous cell populations, and their roles overlap and vary with species, developmental stage, sex/reproductive context, time of day, metabolic state and stress.

## Main research stations
1. ANATOMY ATLAS — preoptic area, PVN, SON, SCN, arcuate, VMH, DMH, LHA and mammillary bodies.
2. NEUROENDOCRINE AXIS LAB — HPA, HPT, HPG, GH/IGF-1, prolactin and neurohypophyseal pathways.
3. AUTONOMIC INTEGRATION — distributed sympathetic/parasympathetic modulation through brainstem and spinal networks.
4. HOMEOSTASIS LAB — temperature, energy balance, thirst/osmolality, sleep-wake and circadian timing.
5. FEEDBACK GRAPH — negative/positive feedback, pulses, circadian rhythms, delays and context-dependent modulation.
6. EVIDENCE LEDGER — human, animal, in-vitro, review and hypothesis evidence kept distinct.
7. SIMULATION STUDIO — qualitative pathways and time-course illustrations with explicit assumptions and uncertainty.

## Core endocrine axes
- HPA: hypothalamic CRH (with context-dependent AVP) → pituitary ACTH → adrenal cortisol. Cortisol feeds back at multiple levels; secretion is pulsatile, circadian and stress-responsive.
- HPT: TRH → pituitary TSH → thyroid T4/T3, with thyroid-hormone negative feedback.
- HPG: pulsatile GnRH → pituitary LH/FSH → gonadal steroids and inhibin. Feedback varies with sex and reproductive phase.
- GH/IGF-1: GHRH stimulates and somatostatin inhibits GH release; GH supports peripheral IGF-1 production and feedback.
- Prolactin: hypothalamic dopamine provides tonic inhibition; additional signals such as TRH and suckling-related input modulate release.
- Neurohypophysis: hypothalamic SON/PVN neurons synthesize vasopressin and oxytocin; axons transport them to posterior pituitary for release.

## Homeostatic networks
- Thermoregulation: preoptic/anterior hypothalamic circuits integrate thermal signals; downstream autonomic and behavioral effectors regulate heat loss and conservation.
- Circadian: retinal light information reaches SCN through the retinohypothalamic pathway. The SCN synchronizes rhythms; melatonin is produced by the pineal gland, not the hypothalamus.
- Energy balance: arcuate POMC and AgRP/NPY populations integrate leptin, insulin, ghrelin and other signals with PVH, VMH, DMH, LHA and brainstem networks.
- Water balance: osmosensory and volume-related signals modulate thirst and vasopressin pathways; kidneys are major downstream effectors.
- Sleep/arousal: SCN, preoptic sleep-promoting populations and LHA orexin networks interact with distributed brain circuits.

## Data and simulation rules
- Distinguish human evidence from animal experiments and in-vitro findings.
- Record species, developmental stage, sex/reproductive context and time scale when relevant.
- Preserve hormone pulses, circadian variation, delays and feedback direction.
- Never reduce a complex network to a simplistic one-nucleus/one-function diagram.
- Label all generated graphs and time courses SIMULATED or ILLUSTRATIVE.
- No patient diagnosis, treatment recommendation, hormone dosing, clinical prediction or claim of a complete digital twin.

See SIMULATION_SPEC.json, PATHWAY_RECORD_SCHEMA.json and EVIDENCE_LEDGER.md.

## Six-room routing
- M01 SPACE_STATION_SURVIVAL — homeostasis, stress physiology and physiological safety concepts.
- M02 STARLIGHT_ONE — circadian light input, time-of-day and sleep-wake visualization.
- M03 NEBULA_BRAIN — nuclei, cell populations, neural circuits and feedback graph.
- M04 ERA_LOST_ARCHIVE — source preservation, species context, evidence state and HOLD.
- M05 SCIENCE_LAB — hormone axes, assay interpretation concepts, physiology and model assumptions.
- M06 COSMIC_EXPLORATION — comparative vertebrate hypothalamus and systems-level discovery.

Routing is metadata in the canonical repository. It does not prove that six separate repositories or stores have been modified.

## Research sources
- NCBI Bookshelf / StatPearls — Physiology, Hypothalamus: https://www.ncbi.nlm.nih.gov/books/NBK535380/
- Endotext — Functional Anatomy of the Hypothalamus and Pituitary: https://www.ncbi.nlm.nih.gov/books/NBK279126/
- Endotext — Neuroendocrine Control of Body Energy Homeostasis: https://www.ncbi.nlm.nih.gov/sites/books/NBK570658/
- Endotext — The Neurohypophysis: Endocrinology of Vasopressin and Oxytocin: https://www.ncbi.nlm.nih.gov/sites/books/NBK279157/
- StatPearls — Hypothalamic Dysfunction (updated 2026): https://www.ncbi.nlm.nih.gov/sites/books/NBK560743/
- Development of the hypothalamus: conservation, modification and innovation: https://pmc.ncbi.nlm.nih.gov/articles/PMC5450842/

## Governance
ADD MORE, NEVER ERASE. VERIFY BEFORE INTEGRATION. USER-PROVIDED != VERIFIED. UNKNOWN SOURCE = HOLD. PDPA ZERO-STORE. SIMULATION ONLY. NO_VERSION.

## Network model and simulator

The qualitative network extension is documented in NETWORK_ARCHITECTURE.md and NETWORK_MODEL.json. The runnable teaching engine is scripts/hypothalamus_network.py, with tests in tests/test_hypothalamus_network.py.

Run locally from the repository root:
- python scripts/hypothalamus_network.py --self-test
- python scripts/hypothalamus_network.py --steps 12 --input LIGHT_INPUT=1

All node values are normalized illustrative states. They are not neural firing rates, hormone concentrations, clinical measurements or calibrated physiological parameters. The graph is a functional influence model; edges may be indirect or multisynaptic.

## Interactive network explorer

A dependency-free browser viewer is available at [interactive/index.html](interactive/index.html), with run instructions in [interactive/README.md](interactive/README.md).

From the repository root, run `python -m http.server 8000` and open `http://localhost:8000/research/hypothalamus/interactive/`. The viewer reads the canonical `NETWORK_MODEL.json`, supports node inspection, pathway filtering, search, upstream/downstream highlighting and qualitative perturbation.

A GitHub Actions workflow validates the viewer script and graph references. This source addition does not itself publish a GitHub Pages site or deploy a Vercel application.


## Pituitary–Pineal–Melatonin extension

The linked educational submodule is documented in [pituitary-pineal-melatonin/README.md](pituitary-pineal-melatonin/README.md). It distinguishes the pineal gland as the principal source of circulating melatonin from the pituitary as a melatonin-responsive neuroendocrine interface. The submodule records the four-step biosynthesis pathway, SCN–PVN–sympathetic relay, MT1/MT2 receptor caveats, metabolism concepts and six-room routing.

Its model is qualitative only. It contains no wet-lab procedure, synthesis recipe, dose, patient data, hormone concentration predictor or clinical validation claim.
