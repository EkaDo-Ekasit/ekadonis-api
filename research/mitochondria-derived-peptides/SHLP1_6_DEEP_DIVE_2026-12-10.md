# SHLP1–6 Deep-Dive Research Supplement
Date: 2026-12-10
Parent module: `research/mitochondria-derived-peptides/MDP_CROSS_ROOM_RESEARCH_MODULE_2026-12-10.md`
Parent review board: Issue #136
Existing sequence/NUMT audit: Issues #5 and #6
Mode: SIMULATION_ONLY
Rule: ADD_MORE_NEVER_ERASE
Status: PRIMARY_STUDY_SYNTHESIS_ADDED; SEQUENCE_AND_NUMT_VALIDATION_STILL_HOLD

## 1. Nomenclature
The user term "HSLP" is interpreted in this project as SHLP = Small Humanin-Like Peptides. Keep the original literature spelling and acronym SHLP1–SHLP6 in records, search terms and identifiers. Do not silently rename to HSLP.

## 2. Genomic origin reported in the literature
The 2016 discovery paper identified six candidate short ORFs in the mitochondrial 16S rRNA region (MT-RNR2), after an in-silico search for 20–40-aa peptides. The reported candidate coordinates and lengths are:

| Candidate | MT-RNR2 coordinate range as reported in primary paper | Length | Strand annotation in later review | Primary evidence caution |
|---|---:|---:|---|---|
| SHLP1 | 2490–2561 | 24 aa | L | Candidate ORF; peptide-specific endogenous detection requires orthogonal confirmation |
| SHLP2 | 2092–2170 | 26 aa | L | Most developed metabolic/protective experimental evidence among SHLPs |
| SHLP3 | 1707–1821 | 38 aa | L | In-vitro protection reported; do not generalize beyond tested models |
| SHLP4 | 2446–2524 | 26 aa | L | Distinct cell-viability effects; not interchangeable with SHLP2/3 |
| SHLP5 | 2785–2858 | 24 aa | L | Foundational study could not obtain a specific antibody; endogenous expression remains a key assay-validation hold |
| SHLP6 | 2992–3051 | 20 aa | H | Distinct functional findings; conservation signal differs from SHLP1/2/3/5 |

Coordinate conventions, strand orientation, transcript boundaries and start/stop interpretation must be independently reproduced against the pinned accession/version NC_012920.1. The table above is a literature-reported coordinate index, not a completed sequence alignment or NUMT exclusion.

## 3. Primary discovery and functional evidence
Cobb et al. (2016), Aging, DOI 10.18632/aging.100943, is the primary discovery/function anchor:
- Six 20–38-aa candidate sequences were identified in silico in MT-RNR2.
- SHLPs differed in their effects on cell viability in vitro.
- The authors focused on SHLP2 and SHLP3 because they showed protective effects similar to Humanin in their experimental systems.
- SHLP2 and SHLP3 reduced apoptosis and reactive oxygen species and improved mitochondrial metabolism in vitro.
- SHLP2 and SHLP3 enhanced 3T3-L1 pre-adipocyte differentiation.
- Intracerebral SHLP2 infusion in a systemic hyperinsulinemic-euglycemic clamp paradigm increased glucose uptake and suppressed hepatic glucose production in the tested animal model.
- Circulating SHLP2 was reported to decrease with age in the studied cohort/model; this is an association, not proof that SHLP2 controls human aging.

Tissue immunoblot findings reported in mouse tissues were peptide-specific:
- SHLP1: heart, kidney, spleen.
- SHLP2: liver, kidney, skeletal muscle.
- SHLP3: brain, spleen.
- SHLP4: liver, prostate.
- SHLP6: liver, kidney.
- SHLP5: a specific antibody could not be obtained despite repeated attempts.
These data are mouse-tissue immunoblot observations and must not be relabeled as confirmed human tissue expression or definitive peptide identity without independent validation.

## 4. Evolutionary evidence changes the confidence landscape
A comparative evolutionary analysis (2023; PMID 37644144; PMCID PMC10465549) found:
- Humanin and SHLP6 show strong synonymous codon bias / sequence conservation consistent with selection on amino-acid sequence.
- SHLP1, SHLP2, SHLP3 and SHLP5 show no significant synonymous codon bias and are poorly conserved in the examined comparisons.
- MOTS-c and SHLP4 lack significant bias in that analysis, though conserved N-terminal regions were noted.
- A candidate sequence preceding SHLP2 was proposed as SHLP2b; it is an expanded candidate, not automatically part of the canonical SHLP1–6 set.

Interpretation: evolutionary conservation is a separate evidence axis from experimental bioactivity. A positive cell assay does not prove evolutionary constraint, and weak conservation does not by itself disprove a context-specific biological effect. The evolutionary result should lower confidence in broad physiological claims for poorly conserved candidates and motivate independent replication.

## 5. Sequence integrity and conflicting records
Secondary reviews and tables can contain sequence transcription differences (including apparent substitutions, missing residues or formatting artifacts) relative to the original discovery paper. Therefore:
1. Store the primary-paper sequence as a cited source record, not as an unquestioned canonical reference.
2. Maintain a sequence-diff table with source, version, peptide length, residue-level differences and adjudication state.
3. Do not synthesize a consensus sequence by choosing the majority of review tables.
4. Reconcile peptide sequences against the original figure/table and the exact mtDNA accession, strand, genetic code and transcript model.
5. Preserve alternative reported forms as aliases/variants until primary evidence resolves them.

## 6. Evidence matrix — do not overgeneralize
| Peptide | Most defensible present statement | Evidence class | Open limitation |
|---|---|---|---|
| SHLP1 | Candidate sORF; mouse-tissue immunoblot signal reported; cell effects differ from SHLP2/3 | Primary experimental, preclinical | Antibody specificity and orthogonal MS confirmation; limited functional replication |
| SHLP2 | In-vitro anti-apoptotic/ROS/metabolic effects and animal metabolic effects reported | Primary experimental, preclinical | Human causal/therapeutic efficacy not established; assay specificity and replication |
| SHLP3 | In-vitro anti-apoptotic/ROS/metabolic effects reported | Primary experimental, preclinical | Human causal/therapeutic efficacy not established; independent replication |
| SHLP4 | Candidate and mouse-tissue immunoblot signal reported; distinct cell viability results | Primary experimental, preclinical | Mechanism and physiological relevance uncertain |
| SHLP5 | Candidate ORF reported; foundational specific antibody validation failed | Candidate / assay HOLD | Endogenous peptide detection needs validated orthogonal method |
| SHLP6 | Candidate and mouse-tissue immunoblot signal reported; evolutionary conservation signal notable | Primary experimental + comparative evolutionary evidence | Functional role and human physiology need independent confirmation |

Project-local grade is claim-specific:
- B: direct primary experimental finding in a defined model, with model/replication limits.
- C: review synthesis or indirect evidence.
- D: hypothesis only.
- U/HOLD: not independently validated.
No grade in this table is a formal clinical GRADE rating.

## 7. Assay-validation gates
For every SHLP assay, capture:
- antibody clone, immunogen, epitope, cross-reactivity panel and knockout/competition controls;
- orthogonal targeted LC–MS/MS or equivalent sequence-specific confirmation where feasible;
- fragment ions, transitions, retention time, isotope-labelled standards, LOD/LOQ and matrix recovery;
- sample type, species, tissue, cell type, extraction protocol, storage and freeze-thaw;
- peptide sequence/variant used for standards and assay;
- independent laboratory replication and blinded controls.
Immunoblot signal alone is not sufficient to establish an endogenous peptide's exact sequence or mitochondrial origin. SHLP5 remains HOLD until specific, orthogonal validation is demonstrated.

## 8. Genomic origin / NUMT gates
Existing Issues #5 and #6 contain the sequence/NUMT audit plan and resource provenance. Reuse those records; do not create a competing audit.
- Reference: NC_012920.1; pin accession.version and file checksum.
- Compare all candidate sequences/ORFs against the mitochondrial reference and exact nuclear assembly.
- Include MTRNR2L1–13 and RHNumtS.2 resources, recording assembly/version and completeness.
- Distinguish mitochondrial transcripts from nuclear paralog transcripts.
- Report ambiguous, multi-mapping and unmapped intervals; no silent dropping.
- Do not mark mitochondrial origin VERIFIED until the exact sequence and NUMT screen are reproducibly complete.
Current state remains NOT_RUN / HOLD for independent candidate alignment and NUMT exclusion.

## 9. Cross-room integration
01 Genome & Epigenome: MT-RNR2 coordinates, strand, sequence provenance, sORF annotation, nuclear MTRNR2L paralogs, NUMTs.
02 Mitochondrial Peptide Atlas: six candidate records, peptide-specific sequence variants, assay and evidence matrix.
03 Energy & Ion: SHLP2/3 in-vitro mitochondrial metabolism, ROS; SHLP2 experimental glucose/insulin sensitivity findings; no ATP-flux inference.
04 Organelle & Vesicle: intracellular localization, release/secretion and EV cargo are separate evidence questions. Plasma detection does not establish exosome cargo.
05 Organ–Signal: mouse tissue immunoblot map with explicit species; animal clamp findings for SHLP2; do not infer human organ function.
06 Cell Time & Aging: SHLP2 circulating age association, species/cohort details, sample time, age, fasting and assay metadata; association is not causation.

## 10. Safety / governance
Research indexing only. No diagnostic, treatment, supplement, peptide procurement, injection, dosing or gene-therapy guidance. No personal Health data imported. No wet-lab execution claimed. Preserve all unknowns and contradictory evidence. Do not merge to main until review gates pass.

## 11. External source anchors
1. Cobb et al. (2016), "Naturally occurring mitochondrial-derived peptides are age-dependent regulators of apoptosis, insulin sensitivity, and inflammatory markers", Aging. DOI: 10.18632/aging.100943. https://pmc.ncbi.nlm.nih.gov/articles/PMC4925829/
2. "Evidence of natural selection in the mitochondrial-derived peptides humanin and SHLP6" (2023), PMID 37644144, PMCID PMC10465549. https://pmc.ncbi.nlm.nih.gov/articles/PMC10465549/
3. "Mitochondrial-derived peptides: Antidiabetic functions and evolutionary perspectives" (2024 review), PMID 38160808, PMCID PMC10838678. https://pmc.ncbi.nlm.nih.gov/articles/PMC10838678/
4. "Mitochondrial-derived peptides in energy metabolism" (2020 review), PMID 32776825, PMCID PMC7750512. https://pmc.ncbi.nlm.nih.gov/articles/PMC7750512/
5. "Mitochondria-derived peptides in aging and healthspan" (2022 review), DOI 10.1172/JCI158449. https://pmc.ncbi.nlm.nih.gov/articles/PMC9057581/

## 12. Integration state
This supplement extends the parent MDP module and Issues #5, #6 and #136. It does not replace parent files, complete sequence alignment, establish NUMT exclusion, or update every repository. Review branch only; no merge to main.
