# NEBULA HEART — Living Organism Integration RUN022
Date: 2026-12-09 (Asia/Bangkok)
Branch: n001-living-heart-integration-20261209
Mode: RESEARCH_ONLY / SIMULATION_ONLY
Version: NO_VERSION
Policy: ADD_MORE_NEVER_ERASE

## Core axiom
HEART_LIFE_AXIOM = "The heart is living tissue because it is made of living cells."
A heart is an organ of a living organism, not an autonomous organism in the taxonomic sense. Its cells are living units; tissue and organ function emerge from coordinated populations and their interactions with the whole body. A viable isolated cell is not equivalent to a complete functioning heart.

## Organism-first model
ORGANISM <-> ORGAN_SYSTEM <-> ORGAN <-> TISSUE <-> CELL <-> ORGANELLE <-> MOLECULE
The arrows are bidirectional and context-dependent. Systemic inputs (neural, endocrine, vascular, immune, renal, pulmonary) affect cardiac cells; cardiac output and signals affect the organism. Do not turn this hierarchy into a one-way causal chain.

## Living heart compartments
- Myocardium: cardiomyocytes, fibroblasts, vascular cells and immune populations coordinate force generation, structural support and repair.
- Endocardium: endothelial-like lining and specialized endocardial populations participate in barrier, signaling, cushion and valve development.
- Epicardium / EPDC: epicardial cells and derivatives contribute signals and selected stromal/vascular-associated lineages.
- Conduction system: pacemaker and conduction cardiomyocytes organize rhythmic electrical activation.
- Coronary and microvascular beds: endothelial cells, mural cells/pericytes and smooth muscle support perfusion.
- Valves and fibrous skeleton: specialized endothelial/mesenchymal and matrix-rich structures support one-way flow and mechanical coupling.
- Neural/immune/stromal niches: autonomic nerves, resident/recruited immune cells, fibroblasts and extracellular matrix shape local homeostasis and response.

## External research synthesis
1. Cranley et al., Nature (2026), "Dynamics of human cardiogenesis and its disruption in trisomy 21". Human heart atlas spanning 4–20 post-conception weeks, integrating single-cell, snATAC and spatial data; 21 tissue niches; three spatial pacemaker subtypes; metabolic and transmural maturation gradients. T21 comparison found fewer compact ventricular cardiomyocytes and more apoptosis, supported by an isogenic iPSC model. Spatial associations and model validation are not universal causal rules.
   https://www.nature.com/articles/s41586-026-11125-y
2. Yao et al., Nature Communications (2026), "Spatial transcriptomics reveals coordinated ventricular patterning and maturation in the developing human heart". 30 sections from four fetal hearts across 8, 9, 10 and 15 PCW; 10 compartments and ventricular/atrial subpopulations; multicellular spots and endocardium-to-epicardium gradients. Four donors and sparse stages constrain generalization.
   https://www.nature.com/articles/s41467-026-74476-0
3. Lázár et al., Nature Genetics (2025), "Spatiotemporal gene expression and cellular dynamics of the developing human heart". Human heart map across PCW 5.5–14 with 31 coarse and 72 fine cell states; supports tissue niche and lineage diversity.
   https://www.nature.com/articles/s41588-025-02352-6
4. Wang et al., Nature Cell Biology (2026), "Spatial multi-omic atlas profiles early organogenesis of a Carnegie stage 12 human embryo". CS12 spatial multi-omics describes early cardiac regional populations and metabolic associations; treat as early-stage spatial evidence, not direct perturbation proof.
   https://www.nature.com/articles/s41556-026-02086-5
5. Mendjan, Deyett & Yelon, Nature Reviews Molecular Cell Biology (2026), "Coordination of cardiogenesis in vivo and in vitro". Review emphasizes integration of tissue organization, lineages and molecular factors across embryo and stem-cell-derived models.
   https://www.nature.com/articles/s41580-025-00878-5
6. Li et al., Circulation Research (2026), "Decoding Cardiac Development and Maturation at Single-Cell and Spatial Transcriptomic Resolution". Review of strengths/limitations of scRNA-seq and spatial transcriptomics; single-cell dissociation loses location, while spatial spots can contain multiple neighboring cells.
   https://pmc.ncbi.nlm.nih.gov/articles/PMC13425939/

## Internal cross-room routing
- Heart room: organ-level structure/function, cardiac lineage, electrophysiology and integrated physiology.
- 01 Genome & Epigenome: DNA variants, regulatory elements, chromatin and transcription-factor evidence.
- 02 Mitochondrial Peptide: mitochondrial genome, peptide claims, mitochondrial identity and peptide evidence; preserve unresolved ORFs/locus claims as HOLD.
- 03 Energy & Ion Homeostasis: glycolysis, TCA/OXPHOS, ATP/ADP/AMP, oxygen, ROS, Ca2+, Na+/K+ and proton gradients; separate measured biological quantities from conceptual simulation parameters.
- 04 Organelle & Vesicle: mitochondria-ER/MAM, ER, Golgi, endosome/lysosome, vesicle trafficking and extracellular vesicles; exosome terminology requires biogenesis evidence.
- 05 Organ–Signal: heart-brain, heart-lung, heart-kidney, endocrine, vascular, immune and autonomic interactions; record direction, cell source/target and assay.
- 06 Cell Time & Aging: developmental stage, circadian/zeitgeber phase, collection time, injury/challenge time and biological aging as distinct clocks.

## Evidence ontology and promotion gates
Evidence types: LINEAGE_TRACING; SINGLE_CELL_STATE; SPATIAL_LOCALIZATION; CHROMATIN_ACCESSIBILITY; TF_DNA_OCCUPANCY; PROTEIN_INTERACTION; PERTURBATION; RESCUE; FUNCTIONAL_PHENOTYPE; PHYSIOLOGICAL_INTEGRATION.
Grades: A = replicated direct perturbation/lineage with appropriate controls; B = functional enhancer/rescue or orthogonal functional evidence; C = occupancy/multiome-supported; D = spatial or temporal association; E = computational prediction; H = hypothesis; HOLD = unknown, conflict or insufficient source.
Never promote co-expression, pseudotime, spatial proximity, ATAC accessibility or ChIP overlap alone into a causal edge. A spatial spot is not necessarily one cell. Cell counts are not biological replicate counts.

## System synthesis rules
- Every edge records source, species, developmental stage, anatomical region, cell type, assay, direction, evidence grade and limitation.
- Preserve developmental stage and species firewalls; do not merge mouse, human embryo, fetal tissue, organoid/cardioid and hiPSC data as interchangeable.
- Distinguish lineage ancestry from cell state and pseudotime.
- Distinguish ATP concentration/flux measurements from KERR-ATP-ENERGY simulation value ATP=1.696 (SIM).
- Heart activity depends on whole-body perfusion, oxygen, neural/endocrine inputs and systemic homeostasis; do not imply the isolated organ is a complete organism.
- Clinical validity, diagnostic utility and treatment relevance are NOT_ESTABLISHED by this synthesis.

## Internal review findings
RUN021's 14-module cardiogenesis atlas remains the current research baseline. This RUN022 adds an organism-first, living-cell, multicompartment and whole-body integration layer. Existing six-room Atlas is the scoped internal crosslink target. Current connector inventory call returned 100 repositories at offset 0 and none at offset 100; this does not reconcile with historical 176-repository records. Account-wide inventory and room coverage remain PARTIAL / UNRESOLVED.

## Explicit non-actions
No raw omics data downloaded or reprocessed; no new statistical reanalysis, wet-lab experiment, clinical validation, patient-data import, private email/DM inspection, Supabase mutation, external broadcast, trade, booking, payment, production deployment, live provider sync, default-branch write or merge.
