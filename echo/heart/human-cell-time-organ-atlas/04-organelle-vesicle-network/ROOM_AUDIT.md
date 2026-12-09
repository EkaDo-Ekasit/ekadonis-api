# Room Audit — Organelle & Vesicle Network

**Branch:** n001-room-evidence-20261208  
**Mode:** SIMULATION_ONLY / NO_VERSION / append-only

## External → internal review

- **VERIFIED SOURCE:** Recent reviews describe mitochondria-associated ER membranes (MAMs) as membrane contact sites involved in calcium transfer, lipid metabolism, ER stress, mitochondrial dynamics and mitophagy. Source ID: `SRC-MAM-2025`.
- **INTERNAL VERIFIED:** Existing room crosslinks contain ER, mitochondria and MAM structural links.
- **IMPORTANT DISTINCTION:** ER–mitochondria contact sites and lipid transfer at contact sites are not equivalent to vesicular transport of intact mitochondria. Do not model these as the same transport mechanism.
- **HOLD:** A vesicle containing a mitochondrion, mitochondrial cargo, or peptide cargo is a proposed model unless a specific mechanism and evidence source are provided.

## Missing layer added

Crosslinks now require a mechanism type: CONTACT_SITE, LIPID_TRANSFER, VESICLE_TRAFFIC, MITOPHAGY, EXTRACELLULAR_VESICLE, or HYPOTHESIS. Require source and evidence status for each edge. Do not imply cargo transfer or organelle encapsulation from proximity alone.

## Status

VERIFIED = review-level MAM biology and existing room files. SYNTHETIC = none. CI_NOT_RUN = no workflow evidence. HOLD = vesicle cargo and intact-organelle transport claims without mechanism-specific evidence.
