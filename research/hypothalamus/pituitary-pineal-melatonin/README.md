# PITUITARY–PINEAL–MELATONIN — Circadian Neuroendocrine Interface

**Parent:** NEBULA N-001 / HYPOTHALAMUS  
**Mode:** SIMULATION ONLY / REFERENCE ONLY / NO_VERSION  
**Status:** source-backed educational architecture; not clinical decision support, not a wet-lab protocol, and not a manufacturing specification.

## Scope and terminology

This module models the interface between hypothalamic circadian timing, the pineal gland, melatonin biosynthesis and melatonin-responsive neuroendocrine tissues. The pituitary is included as a target/modulated endocrine interface, not as the principal source of circulating melatonin.

- **Pineal gland:** principal source of circulating melatonin in mammals; pinealocytes synthesize and secrete it.
- **Hypothalamic SCN:** endogenous circadian pacemaker, synchronized primarily by retinal light information.
- **PVN → spinal sympathetic pathway → superior cervical ganglion:** relays circadian/light-dark information to the pineal gland.
- **Pituitary:** expresses melatonin receptors in relevant regions/cell populations; melatonin may modulate circadian and reproductive endocrine timing. This is not equivalent to the pituitary synthesizing the body's circulating melatonin.
- **Extra-pineal melatonin:** synthesis is reported in several tissues, but these sources contribute little to circulating melatonin in mammals compared with the pineal gland.

## Core biological pathway

L-tryptophan → 5-hydroxytryptophan (5-HTP) → serotonin (5-HT) → N-acetylserotonin (NAS) → melatonin.

Enzymatic steps:
1. Tryptophan hydroxylase (TPH): tryptophan → 5-HTP.
2. Aromatic L-amino-acid decarboxylase (AADC/DDC): 5-HTP → serotonin.
3. Arylalkylamine N-acetyltransferase (AANAT; also called AA-NAT/SNAT in literature): serotonin → NAS.
4. Acetylserotonin O-methyltransferase (ASMT; historically HIOMT): NAS → melatonin.

AANAT is a strongly night-regulated control point in the pineal pathway. Sympathetic norepinephrine acts at pinealocyte adrenergic receptors and increases AANAT-related synthesis during biological night. Light input to the retina reaches the SCN and alters downstream hypothalamic/sympathetic signalling, suppressing nocturnal pineal melatonin output.

## Circadian relay

Retinal melanopsin-containing intrinsically photosensitive retinal ganglion cells → retinohypothalamic tract → SCN → PVN → upper thoracic spinal sympathetic preganglionic neurons → superior cervical ganglion → pinealocyte norepinephrine signalling → melatonin synthesis/secretion.

The SCN remains an endogenous oscillator in constant darkness; the light-dark cycle entrains it to the environmental day. Do not model light as the sole source of circadian rhythm.

## Pituitary interface

Melatonin receptors MT1 and MT2 have been reported in the pituitary and pars tuberalis, with distributions and functions that vary by species and tissue. Melatonin can participate in timing neuroendocrine rhythms, including seasonal/reproductive signalling in some species. Human reproductive findings and causal interpretations require qualification. Do not encode a universal direction of change for LH, FSH, prolactin, ACTH, TSH or GH from melatonin alone.

The pituitary is an interface/target in this module. The module must preserve the distinction between:
- hypothalamic releasing/inhibiting factors controlling anterior pituitary cells;
- hypothalamic magnocellular neurons whose peptides are released from posterior pituitary;
- pineal melatonin synthesis and systemic secretion;
- melatonin receptor-mediated modulation of neuroendocrine tissues.

## Metabolism and measurement concepts

Melatonin is released as synthesized rather than stored in large secretory vesicles in pinealocytes. In humans it is metabolized mainly in the liver, with CYP1A2-mediated 6-hydroxylation followed by conjugation; urinary 6-sulfatoxymelatonin (aMT6s) is a commonly used metabolite marker of melatonin secretion. These are physiology concepts only; no assay procedure, patient interpretation, or clinical cut-off is specified here.

## Six-room routing

- M01 SPACE_STATION_SURVIVAL — sleep-wake homeostasis and safety boundary.
- M02 STARLIGHT_ONE — retinal light input, SCN phase, darkness and circadian timing.
- M03 NEBULA_BRAIN — SCN/PVN/sympathetic pathway and pituitary receptor interface.
- M04 ERA_LOST_ARCHIVE — source lineage, species/context and evidence states.
- M05 SCIENCE_LAB — biosynthesis enzymes, metabolites, pituitary/endocrine interfaces.
- M06 COSMIC_EXPLORATION — comparative vertebrate and extra-pineal synthesis evidence.

Routing is metadata only; it does not assert that separate repositories, Slack rooms or external stores were changed.

## Evidence and simulation

See:
- EVIDENCE_LEDGER.md
- PATHWAY_SPEC.json
- SAFETY_AND_LIMITATIONS.md

The pathway graph is qualitative. It contains no calibrated concentrations, enzyme rates, clinical reference intervals, hormone doses, patient data or predictive claims. Human, animal, in-vitro and review evidence remain distinct.

## Governance

ADD MORE, NEVER ERASE. VERIFY BEFORE INTEGRATION. USER-PROVIDED != VERIFIED. UNKNOWN SOURCE = HOLD. PDPA ZERO-STORE. SIMULATION ONLY. NO_VERSION.
