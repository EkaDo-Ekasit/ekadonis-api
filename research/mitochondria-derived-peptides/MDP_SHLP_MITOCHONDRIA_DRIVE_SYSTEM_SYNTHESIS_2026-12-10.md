# MDP / SHLP MITOCHONDRIA DRIVE — SYSTEM SYNTHESIS
Date: 2026-12-10
Repository: EkaDo-Ekasit/ekadonis-api
Integration branch: research/shlp-deep-dive-20261210
Parent PR: #137 (DRAFT; NOT MERGED)
Parent module: research/mitochondria-derived-peptides/MDP_CROSS_ROOM_RESEARCH_MODULE_2026-12-10.md
SHLP supplement: research/mitochondria-derived-peptides/SHLP1_6_DEEP_DIVE_2026-12-10.md
Review board: Issue #136
Existing genomic audits: Issues #5 and #6
Mode: RESEARCH_INDEX_ONLY / SIMULATION_ONLY
Rule: ADD_MORE_NEVER_ERASE
Status: APPEND_ONLY_SYSTEM_SYNTHESIS; EXPERIMENTAL_AND_GENOMIC_GATES_OPEN

## 1. Executive synthesis
The mitochondrion should be modeled as both a bioenergetic organelle and a signaling organelle. Mitochondrial-derived peptides (MDPs) are candidate signaling microproteins encoded by short ORFs in mtDNA. The conventional MDP set used here is Humanin, MOTS-c and SHLP1–6. The phrase "mitochondria drive" in this system means a research model of mitochondrial state → molecular signaling → cellular adaptation → tissue/system response; it does not mean that one peptide directly powers ATP synthesis or that a peptide intervention is clinically established.

Core separation:
1. Mitochondrial bioenergetics: substrate oxidation, electron transport, proton motive force, ATP synthesis, ROS and mitochondrial quality control.
2. MDP biogenesis: mtDNA locus, transcript, candidate sORF, translation compartment, peptide identity and endogenous detection.
3. MDP signaling: intracellular/extracellular action, receptor or binding partner, downstream pathway and cell response.
4. Physiological outcomes: tissue-specific metabolic, inflammatory, survival or aging-associated observations.
5. Clinical translation: human intervention, safety, pharmacology and efficacy — NOT ESTABLISHED for SHLP therapeutics by the sources reviewed here.

Do not collapse these layers into one causal chain.

## 2. Evidence-backed molecular map
### 2.1 Canonical MDP registry
- Humanin: reported in MT-RNR2 / 16S rRNA region. Preserve 21-aa and 24-aa forms/construct contexts as distinct reported forms; do not silently select one.
- MOTS-c: 16-aa peptide from a 51-nt sORF in MT-RNR1 / 12S rRNA. The discovery paper reports cytoplasmic translation using the standard genetic code, not translation by mitochondrial ribosomes.
- SHLP1–SHLP6: six candidate sORFs reported in MT-RNR2. Evidence and assay confidence differ peptide by peptide.
- SHLP2b: expanded candidate only; keep separate from canonical SHLP1–6.
- Other mtDNA microproteins (including Gau) belong in an expanded-candidate register, not silently added to the canonical set.

### 2.2 Functional evidence by peptide
| Candidate | Evidence that can be stated | Model boundary / open gate |
|---|---|---|
| Humanin | Cytoprotective/neuroprotective effects reported in experimental systems; human observational work exists | Receptor/translation contexts and clinical efficacy require claim-specific review |
| MOTS-c | Metabolic homeostasis, folate/purine pathway and AMPK effects reported; mouse metabolic outcomes in discovery study | Human observational data are not intervention efficacy; confirm translation and assay context |
| SHLP1 | Candidate; mouse tissue immunoblot signal reported in foundational work | Orthogonal peptide identity and independent functional replication |
| SHLP2 | In-vitro reductions in apoptosis/ROS and increased OCR/ATP in the tested cell model; animal clamp/metabolic findings | Preclinical only; no inference to human treatment or generalized healthspan |
| SHLP3 | In-vitro protective/metabolic findings in selected models; mouse inflammatory marker responses were not uniformly beneficial | Model-specific; do not label the whole profile anti-inflammatory |
| SHLP4 | Distinct cell proliferation/viability effects and mouse tissue signal reported | Mechanism and physiological relevance uncertain |
| SHLP5 | Candidate sequence/ORF reported | Foundational study lacked a specific antibody; assay HOLD |
| SHLP6 | Distinct pro-apoptotic effect in the foundational cell assays; evolutionary conservation signal | Do not describe all SHLPs as protective; tissue and physiological roles need validation |

Important primary-study nuance: Cobb et al. (2016) reported that SHLP2/3 reduced apoptosis and ROS and increased OCR and cellular ATP in a tested prostate cancer cell line; SHLP6 increased apoptosis in the tested cell systems. SHLP3 treatment in mice increased IL-6 and MCP-1 in that study, whereas SHLP2 did not alter those markers. These details prevent a simplistic "all SHLPs are beneficial/anti-inflammatory" claim.

## 3. Mitochondrial drive — systems model
Use this as a directed evidence graph with typed edges, not as a claim of proven universal causation.

A. Mitochondrial state layer
- mtDNA sequence / heteroplasmy / transcription state
- respiratory-chain state and substrate availability
- redox state / ROS
- membrane potential and ion handling
- mitochondrial stress, dynamics, mitophagy and biogenesis

B. Peptide origin layer
- mtDNA locus and accession.version
- transcript evidence
- candidate sORF and coordinate convention
- strand / genetic code / translation compartment
- peptide sequence and variant
- endogenous detection and assay specificity
- NUMT and nuclear-paralog exclusion

C. Signal layer
- peptide intracellular localization
- secretion / extracellular detection
- receptor or binding partner (known, proposed, unknown)
- downstream pathway (e.g., AMPK for MOTS-c in defined models; SHLP pathways remain peptide/model-specific)
- feedback to nuclear gene expression and metabolic adaptation

D. Cell and organ layer
- ATP pool, ATP flux and OCR remain distinct metrics
- apoptosis / viability / ROS
- glucose uptake / hepatic glucose production / insulin sensitivity
- inflammation markers
- tissue-specific observations with species and cell type
- circadian, fasting, exercise and age metadata

E. Translation layer
- human observational evidence
- prospective longitudinal validation
- controlled intervention and safety
- clinical efficacy and regulatory status

No edge may be marked CAUSAL unless supported by appropriate intervention and controls. Use edge labels: OBSERVED, EXPERIMENTAL_IN_VITRO, EXPERIMENTAL_ANIMAL, HUMAN_OBSERVATIONAL, MECHANISTIC_HYPOTHESIS, CLINICAL_INTERVENTION, UNKNOWN.

## 4. Six-room implementation contract
01 Genome & Epigenome
- Maintain mtDNA reference and exact accession.version; coordinates and 1-based/0-based convention.
- Preserve sequence variants and conflicting literature coordinates.
- Keep NUMT/MTRNR2L screening as a hard gate.
- No sample-origin claim until official reference and nuclear comparison are reproducibly complete.

02 Mitochondrial Peptide Atlas
- One record per peptide and variant.
- Store amino-acid sequence, length, locus, strand, transcript, translation model, assay, species, tissue, evidence class and confidence.
- Do not collapse Humanin forms or merge SHLP2b into SHLP2.
- SHLP5 remains assay HOLD.

03 Energy & Ion Homeostasis
- Connect only evidence-supported peptide/model links to AMPK, folate/purine metabolism, glucose flux, ROS and mitochondrial function.
- Record OCR, ATP concentration, ATP production/flux, membrane potential and respiratory capacity separately.
- Never infer ATP generation from a circulating peptide concentration.

04 Organelle & Vesicle Network
- Separate intracellular localization, extracellular secretion, plasma detection, EV association and exosome cargo.
- Plasma detection alone is not proof of EV/exosome packaging.
- Require MISEV-aligned EV isolation, particle characterization, marker panels and topology/protease-protection evidence before cargo assignment.

05 Organ–Signal Network
- Every organ edge must include species, tissue/cell type, assay and source.
- Preserve mouse findings as mouse-only.
- Treat endocrine/paracrine/autocrine roles as hypotheses unless demonstrated.

06 Cell Time & Aging
- Store age, collection time/timezone, circadian phase, fasting/feeding, exercise, disease state, medication context (if relevant and authorized), sample handling and assay platform.
- Separate cross-sectional association from longitudinal change and intervention.
- Age-associated SHLP2 levels do not establish that SHLP2 controls aging.

## 5. Evidence and confidence governance
Every claim record must include:
- claim_id
- exact claim
- source DOI/PMID/PMCID and source URL
- source type (primary / review / dataset / preprint)
- model (human / animal / cell line / computational)
- species, tissue, cell type, sample size and intervention where available
- assay and limitations
- result direction and contradictory findings
- evidence edge type
- confidence (project-local, not formal GRADE)
- replication status
- review status and reviewer receipt

Project-local confidence labels:
- A: independently replicated, directly measured, claim-specific evidence with robust orthogonal validation.
- B: direct primary evidence in a defined model, with limitations.
- C: indirect evidence or review synthesis.
- D: hypothesis or computational proposal.
- HOLD: unresolved source, sequence, assay, NUMT, or model ambiguity.

Do not use A/B/C/D as clinical GRADE. Do not auto-upgrade from a review summary.

## 6. Required next research work — ordered
1. Reconcile Cobb et al. (2016) primary SHLP sequences and coordinates against the original article figures/tables; retain alternative sequence records.
2. Pin official NC_012920.1 source bytes and independently compute checksum; compare to the repository mirror.
3. Reproduce candidate ORF extraction with explicit coordinate convention and strand orientation.
4. Complete exact GRCh38.p14, RHNumtS.2 and MTRNR2L1–13 comparison; report ambiguous, unmapped and multi-mapping intervals.
5. Validate peptide assays with orthogonal targeted LC-MS/MS or equivalent sequence-specific methods, isotope-labelled standards, LOD/LOQ, recovery, cross-reactivity and blinded controls.
6. Investigate the apparent SHLP5 detection gap; do not infer absence from failed antibody development.
7. Independently replicate SHLP2/3 functional findings and SHLP6's distinct pro-apoptotic signal across non-identical models.
8. Audit human MDP studies by separating circulating association, tissue expression, exercise response and intervention evidence.
9. Audit EV/exosome claims against MISEV criteria.
10. Add all findings as append-only records and update the six room receipts only through reviewed commits.

## 7. External evidence anchors
1. Cobb LJ et al. (2016). Naturally occurring mitochondrial-derived peptides are age-dependent regulators of apoptosis, insulin sensitivity, and inflammatory markers. Aging 8(4):796–809. DOI: 10.18632/aging.100943; PMID 27070352; PMCID PMC4925829. https://pmc.ncbi.nlm.nih.gov/articles/PMC4925829/
2. Lee C et al. (2015). The mitochondrial-derived peptide MOTS-c promotes metabolic homeostasis and reduces obesity and insulin resistance. Cell Metabolism 21(3):443–454. DOI: 10.1016/j.cmet.2015.02.009; PMID 25738459; PMCID PMC4350682. https://pmc.ncbi.nlm.nih.gov/articles/PMC4350682/
3. Gruschus JM et al. (2023). Evidence of natural selection in the mitochondrial-derived peptides humanin and SHLP6. Scientific Reports 13:14110. PMID 37644144; PMCID PMC10465549. https://pmc.ncbi.nlm.nih.gov/articles/PMC10465549/
4. Kal S et al. (2024). Mitochondrial-derived peptides: Antidiabetic functions and evolutionary perspectives. Peptides 172:171147. PMID 38160808; PMCID PMC10838678. https://pmc.ncbi.nlm.nih.gov/articles/PMC10838678/
5. Miller B et al. (2022). Mitochondria-derived peptides in aging and healthspan. J Clin Invest 132(9):e158449. DOI: 10.1172/JCI158449; PMCID PMC9057581. https://pmc.ncbi.nlm.nih.gov/articles/PMC9057581/
6. Mitochondrial-derived peptides in energy metabolism (2020 review). PMID 32776825; PMCID PMC7750512. https://pmc.ncbi.nlm.nih.gov/articles/PMC7750512/

## 8. Research-only safety boundary
This repository is a research index, not a clinical protocol. No peptide dosing, sourcing, synthesis instructions, injection guidance, supplement claims, diagnostic claims or treatment recommendations are included. No patient or personal Health data may be committed. No wet-lab execution, human efficacy or therapeutic readiness is claimed.

## 9. Relationship to existing records
- Extends PR #137 and its SHLP1–6 supplement; does not replace it.
- Extends parent MDP cross-room module and Issue #136.
- Reuses Issues #5 and #6 for sequence/ORF/NUMT audit; does not create a parallel genomic audit.
- Six-room receipts in PR #137 remain the room-level routing records.
- PR #137 remains DRAFT and must not be merged until its existing gates and this synthesis review pass.

## 10. Current status
- External literature synthesis: ADDED.
- Internal repo/issue/PR cross-check: COMPLETED for the referenced records.
- Six-room architecture: SPECIFIED and mapped to existing receipts.
- Official sequence verification: PENDING.
- NUMT exclusion: NOT PASSED.
- SHLP5 assay validation: HOLD.
- Human clinical efficacy: NOT ESTABLISHED.
- Wet-lab work: NOT PERFORMED.
- PR merge / main deployment: NOT AUTHORIZED by this record.
