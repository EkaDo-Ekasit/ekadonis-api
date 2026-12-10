# Photo / Photon / Photosynthesis / Mitochondria — Research Supplement

**Date:** 2026-12-10  
**Repository:** EkaDo-Ekasit/ekadonis-api  
**Branch:** research/shlp-deep-dive-20261210  
**Related PR:** #137 (Draft; not merged)  
**Related boards:** Issues #138 and #140  
**Mode:** RESEARCH_INDEX_ONLY / SIMULATION_ONLY  
**Preservation:** ADD_MORE_NEVER_ERASE

## 1. Question

The project phrase “photo is used to nourish growth” is preserved without assuming a single scientific meaning. This supplement distinguishes photons, photosynthesis, photobiomodulation and image/data input.

## 2. Four different mechanisms or meanings

### A. Photon as physical input

A photon is a quantum of electromagnetic radiation. A biological system can respond to absorbed light only through a molecule/chromophore and a defined physical/chemical pathway. Record wavelength, photon flux/irradiance, fluence, tissue penetration and assay.

### B. Photosynthesis

In oxygenic photosynthesis, chlorophyll-containing photosystems in chloroplast thylakoid membranes absorb photons. Electron transport generates a proton gradient, ATP and NADPH; these products support carbon fixation. This is not a direct demonstration that animal mitochondria use sunlight as an ATP source.

References:
- OpenStax Biology 2e, light-dependent reactions: https://openstax.org/books/biology-2e/pages/8-2-the-light-dependent-reactions-of-photosynthesis
- NCBI Bookshelf, Photosynthesis: https://www.ncbi.nlm.nih.gov/books/NBK9861/

### C. Photobiomodulation

PBM studies selected red/near-infrared exposures in tissue and investigate mitochondrial/redox and downstream cellular responses. Proposed pathways include cytochrome-c-oxidase/redox and NO-related mechanisms, but measurement of a redox marker is not equivalent to ATP flux or clinical benefit.

Evidence anchors:
- 2025 umbrella review of 15 meta-analyses, 204 RCTs and over 9,000 participants; no outcome reached high certainty: https://pmc.ncbi.nlm.nih.gov/articles/PMC12326686/
- 2026 human PBM review: oxCCO is not a direct measure of respiratory flux, oxygen consumption or ATP production: https://link.springer.com/article/10.1007/s10103-026-05107-9
- 2025 translational review emphasizes non-standardized dosimetry and heterogeneity: https://link.springer.com/article/10.1186/s12967-025-07466-3

### D. Photo as an image or sensor artifact

A photo can be a digital input to the Time Cell. Store the original bytes/reference, capture time and timezone if known, source/consent, MIME type, dimensions, SHA-256 digest, optional signature and derived-analysis lineage. The image is information, not a metabolic energy source.

## 3. Connection to MDP / SHLP research

Do not infer that PBM causes SHLP release or that SHLPs mediate PBM effects unless a direct experiment tests the pathway.

Separate:
- Light exposure and optical dosimetry.
- Mitochondrial redox / respiration / membrane potential.
- MDP transcript, peptide detection and assay specificity.
- Peptide signaling and downstream pathways.
- ATP pool, ATP flux and OCR.
- Cell/tissue/organ outcome.
- Human clinical outcome.

Potential study question for future literature screening:
“Do controlled red or near-infrared light exposures alter endogenous Humanin, MOTS-c or individual SHLP abundance, secretion, or signaling in a defined human cell/tissue model, with orthogonal peptide identification and matched dosimetry controls?”

This is a research question only, not a claim of known effect. Any future study requires independent protocol, safety/ethics review, assay validation and preregistered endpoints.

## 4. MDP/SHLP evidence anchors

- Cobb et al. (2016): SHLP2 and SHLP3 selected in-vitro cytoprotective effects; SHLP6 distinct pro-apoptotic effect; SHLP5 antibody specificity not established in that study. https://pmc.ncbi.nlm.nih.gov/articles/PMC4925829/
- Lee et al. (2015): MOTS-c 16-aa, 51-nt sORF in MT-RNR1/12S rRNA; cytoplasmic translation model; experimental metabolic outcomes. https://pmc.ncbi.nlm.nih.gov/articles/PMC4350682/
- Kim et al. (2023): SHLP2 hypothalamic energy-homeostasis findings in male mice. https://www.nature.com/articles/s41467-023-40082-7
- Gruschus et al. (2023): evolutionary conservation findings for Humanin and SHLP6; conservation is not clinical efficacy. https://pmc.ncbi.nlm.nih.gov/articles/PMC10465549/

## 5. Room routing

| Room | Required addition |
|---|---|
| 01 Genome & Epigenome | No direct genomic change from PBM hypothesis; preserve mtDNA reference and ORF validation holds |
| 02 Mitochondrial Peptide Atlas | Add per-peptide PBM response question only if direct evidence is found |
| 03 Energy & Ion Homeostasis | Define optical dosimetry, ATP pool/flux, OCR, membrane potential and ROS as distinct endpoints |
| 04 Organelle & Vesicle Network | Require direct secretion/EV evidence; plasma detection alone is insufficient |
| 05 Organ–Signal Network | Require peptide-specific receptor/pathway and intervention controls |
| 06 Cell Time & Aging Atlas | Record circadian phase, collection time, age, fasting/feeding, exposure timing and longitudinal design |

## 6. Evidence state

- Photosynthesis mechanism: `SUPPORTED` for chloroplast light reactions.
- PBM clinical evidence: `SUPPORTED_BUT_LIMITED`; varies by outcome and protocol.
- PBM -> SHLP/Humanin/MOTS-c modulation: `UNKNOWN_HOLD` pending direct claim-specific evidence.
- “Photons directly power animal mitochondria” as a general claim: `NOT_ESTABLISHED`.
- Photo/image as a Time Cell data input: `DESIGN_PROPOSAL`, not a biological claim.

## 7. Research integrity rules

- Never equate light energy capture in chloroplasts with direct photon capture by animal mitochondria.
- Never treat oxCCO or a redox marker as direct ATP production.
- Never combine SHLP1–6 into one undifferentiated function.
- Keep SHLP5 assay specificity at HOLD until orthogonal validation.
- Keep cell, animal and human evidence separate.
- Preserve all negative, null and contradictory findings.
- No clinical, diagnostic, therapeutic, dosing, peptide procurement or self-administration claims.

**Status:** `APPEND_ONLY_RESEARCH_SUPPLEMENT` · `NO_CAUSAL_CLAIM` · `UNKNOWN_HOLD_WHERE_UNVERIFIED`
