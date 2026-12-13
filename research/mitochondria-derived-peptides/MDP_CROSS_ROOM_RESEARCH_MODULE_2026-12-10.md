# Mitochondria-Derived Peptides (MDPs) — Cross-Room Research Module
Date: 2026-12-10
Repository: EkaDo-Ekasit/ekadonis-api
Branch: research/mitochondria-derived-peptides-20261210
Mode: RESEARCH_INDEX_ONLY / SIMULATION_ONLY
Rule: ADD_MORE_NEVER_ERASE
Status: INITIAL_SYNTHESIS; PRIMARY_SOURCE_ANCHORS_ADDED; NUMT_AND_SEQUENCE_AUDIT_PENDING; NO_CLINICAL_OR_THERAPEUTIC_CLAIM

## 1. Purpose
Build a traceable research layer for mitochondrial-derived peptides (MDPs) across the existing N001 six-room Human–Mitochondria–Organ–Cell-Time Atlas. This module indexes molecular-origin hypotheses, translation evidence, peptide-specific functions, assay provenance, tissue context, inter-organelle links, organ-level signals and time-dependent observations. It does not assert that all indexed edges form one validated causal pathway.

## 2. Terminology and molecular-origin model
MDPs are proposed bioactive microproteins encoded by short open reading frames (sORFs) embedded in mitochondrial DNA (mtDNA), including sORFs overlapping mitochondrial rRNA loci. The conventional core set in much of the literature is Humanin (HN), MOTS-c and SHLP1–6. Treat this as a historically established candidate set, not a closed or exhaustive catalogue: later reviews describe additional putative mtDNA microproteins and broader sORF discovery.

Important distinction:
- "Encoded by mtDNA" describes sequence origin; it does not by itself specify where translation occurs.
- MOTS-c's 51-nt/16-aa sORF lies in MT-RNR1 (12S rRNA), but the 2015 discovery paper argues that the peptide is translated in the cytoplasm using the standard genetic code after transcript export, not by mitochondrial ribosomes.
- Humanin maps to MT-RNR2 (16S rRNA); reported 21-aa and 24-aa forms/constructs and translation-context differences must be preserved rather than silently collapsed. Translation compartment is not universally settled.
- SHLP1–6 are reported sORFs in the MT-RNR2 region. Their endogenous detection, assay specificity and biological evidence differ by peptide; SHLP5 detection was especially difficult in the foundational study.
- A peptide sequence or candidate ORF must not be promoted to "endogenously translated in human tissue" without peptide-specific evidence, appropriate controls and source/model metadata.

## 3. Core candidate inventory
| Candidate | Reported mtDNA locus | Foundational evidence anchor | Interpretation boundary |
|---|---|---|---|
| Humanin (HN) | MT-RNR2 / 16S rRNA | 2001 functional screen; subsequent mitochondrial 16S mapping | Neuroprotective/cytoprotective findings are largely cellular and preclinical; 21/24-aa forms and translation context need explicit annotation |
| MOTS-c | MT-RNR1 / 12S rRNA | 2015 discovery; 16-aa peptide | Original mechanisms include folate/purine pathway and AMPK in experimental systems; distinguish cytosolic translation from mtDNA origin |
| SHLP1 | MT-RNR2 / 16S rRNA | 2016 candidate discovery | Peptide-specific tissue and functional evidence; not interchangeable with SHLP2/3 |
| SHLP2 | MT-RNR2 / 16S rRNA | 2016 candidate discovery | Protective and metabolic findings in experimental models; do not infer clinical efficacy |
| SHLP3 | MT-RNR2 / 16S rRNA | 2016 candidate discovery | Cellular protective findings; model and assay context required |
| SHLP4 | MT-RNR2 / 16S rRNA | 2016 candidate discovery | Evidence differs from SHLP2/3; avoid family-wide generalization |
| SHLP5 | MT-RNR2 / 16S rRNA | 2016 candidate discovery | Foundational authors reported difficulty obtaining a specific antibody; endogenous detection remains a validation concern |
| SHLP6 | MT-RNR2 / 16S rRNA | 2016 candidate discovery | Some comparative conservation evidence; biological effects are peptide- and model-specific |

Expanded candidate rule: keep later-described candidates (e.g., Gau / other mtDNA sORF microproteins) in a separate EXPANDED_CANDIDATE registry with discovery source, sequence, locus, strand, translation evidence and validation state. Do not quietly add them to the conventional eight-member set.

## 4. Genomic and translation validation gates
Reference anchor: human mitochondrial reference sequence NC_012920.1. NCBI gene records: MT-RNR1 (Gene ID 4549) and MT-RNR2 (Gene ID 4550). Reference coordinates and annotations must be tied to accession.version and strand.
1. Preserve reference accession/version and exact coordinate convention (1-based inclusive vs 0-based half-open).
2. Independently align each proposed ORF and peptide-coding transcript to NC_012920.1; do not treat literature coordinate tables as completed local validation.
3. Evaluate mitochondrial genetic-code versus standard nuclear/cytosolic code for each candidate and state the proposed translation compartment.
4. Screen nuclear mitochondrial DNA segments (NUMTs), including MTRNR2-like nuclear paralogs, before claiming a peptide or transcript measured in a sample is mtDNA-derived.
5. Separate genomic locus, transcript detection, ribosome association, translation evidence, peptide detection and biological activity into different evidence fields.
6. Record strand, transcript processing/polyadenylation, sample type, species, tissue, cell type and assay controls.
7. Sequence-level alignment and NUMT exclusion remain NOT_RUN / HOLD in the parent N001 atlas until reproducible checks are committed.

## 5. Functional synthesis — peptide-specific, not family-wide
- Humanin: initially identified in a neuronal protection screen involving familial Alzheimer’s disease-associated insults and amyloid-beta toxicity. Additional studies report interactions with apoptosis-related proteins and receptor-mediated signaling. These are not proof of prevention or treatment of human neurodegenerative disease.
- MOTS-c: the 2015 study reports effects on insulin sensitivity/metabolic homeostasis, with a proposed skeletal-muscle target and folate-cycle/de novo purine/AMPK involvement; key metabolic protection outcomes were demonstrated in experimental models including mice. Keep human observational measurements distinct from interventional efficacy.
- SHLP2 and SHLP3: the 2016 foundational work reports reduced apoptosis/ROS and improved mitochondrial metabolism in vitro; SHLP2 also showed metabolic effects in experimental paradigms. These results do not establish a class effect for all SHLPs.
- SHLP1/4/5/6: maintain separate evidence records. The foundational paper reports differing cell-viability effects and tissue detection patterns; do not transfer SHLP2/3 mechanisms to the other family members.
- MDPs are signaling molecules, not direct ATP synthase substrates and not evidence of increased ATP production by themselves. Keep peptide signaling separate from ATP concentration, ATP flux, oxygen consumption rate (OCR), respiratory capacity and mitochondrial membrane potential.

## 6. Cross-room map
### Room 01 — Genome & Epigenome
MTDNA reference; MT-RNR1 / MT-RNR2; candidate sORFs; strand and genetic code; transcript processing; NUMT/MTRNR2L confounds; nuclear/mitochondrial genotype and heteroplasmy. A candidate sequence is not proof of translation or tissue expression.

### Room 02 — Mitochondrial Peptide Atlas
Canonical HN, MOTS-c and SHLP1–6 registry; expanded candidates separated; peptide sequence/length variants; transcript/translation/peptide assay evidence; source, tissue, species and model. Maintain peptide-specific evidence and aliases without destructive renaming.

### Room 03 — Energy & Ion Homeostasis
Candidate links to AMPK, folate/one-carbon metabolism, purine synthesis, glucose handling, insulin sensitivity, redox/ROS, Ca2+, NAD(H), ATP/ADP/AMP and OXPHOS. These are research edges with tissue/model labels; MDP abundance does not equal ATP production or respiratory flux.

### Room 04 — Organelle & Vesicle Network
Mitochondrial stress and retrograde signaling; cytosolic/nuclear localization; secretion and extracellular detection. EV association and exosome biogenesis are separate questions. Detection in plasma or conditioned medium does not establish exosome cargo. Require EV separation, particle characterization, topology/protease-protection controls, positive/negative marker panels and MISEV-aligned reporting before assigning EV cargo.

### Room 05 — Organ–Signal Network
Candidate tissue/organ contexts include skeletal muscle, brain, heart, liver, kidney, adipose tissue and retina, but only where a source reports that tissue/model. Map endocrine/paracrine/autocrine hypotheses without assuming a universal target organ. Add species and cell type to every tissue edge.

### Room 06 — Cell Time & Aging
Track chronological age, biological-age proxy, circadian phase, collection time/timezone, fasting/feeding, exercise, stress, disease state, medication exposure where relevant, sample handling and assay platform. Distinguish cross-sectional association, longitudinal change, acute exercise response, animal lifespan and human clinical outcome.

## 7. Evidence states and project-local grade
Evidence state: VERIFIED_PRIMARY, SUPPORTED_PRIMARY_MODEL_LIMITED, REVIEW_ONLY, HUMAN_OBSERVATIONAL, PRECLINICAL, HYPOTHESIS, DISPUTED, NOT_RUN, UNKNOWN_HOLD.
Project-local grade (not formal GRADE): A = replicated direct human primary evidence for the exact claim; B = direct primary experimental evidence but model/replication limits remain; C = review or indirect synthesis; D = hypothesis/weak indirect; U = unassessed.
A paper can support one narrow claim while leaving adjacent claims on HOLD. Grade each edge, not the whole peptide.

## 8. Assay and data quality contract
Every measurement record should include:
- peptide identity/isoform and sequence reference;
- assay platform, antibody/epitope or mass-spectrometry transition/fragment details;
- analytical specificity, cross-reactivity, LOD/LOQ, recovery, matrix effects and validation controls where reported;
- specimen type, collection time, storage, freeze-thaw and processing;
- species, tissue, cell type, age, sex when reported, intervention/exposure and comparator;
- concentration units and normalization basis;
- source DOI/URL, publication date, figure/table/page and extraction date.
Do not pool unlike assays or specimens without a comparability analysis. Keep missing values null; no imputation or fabricated measurements.

## 9. External evidence anchors
1. Hashimoto et al. (2001), "A rescue factor abolishing neuronal cell death by a wide spectrum of familial Alzheimer's disease genes and Aβ", PNAS. https://doi.org/10.1073/pnas.101133498
2. Lee et al. (2015), "The Mitochondrial-Derived Peptide MOTS-c Promotes Metabolic Homeostasis and Reduces Obesity and Insulin Resistance", Cell Metabolism. https://doi.org/10.1016/j.cmet.2015.02.009
3. Cobb et al. (2016), "Naturally occurring mitochondrial-derived peptides are age-dependent regulators of apoptosis, insulin sensitivity, and inflammatory markers", Aging. https://pmc.ncbi.nlm.nih.gov/articles/PMC4925829/
4. Miller et al. (2022), "Mitochondria-derived peptides in aging and healthspan", JCI. https://doi.org/10.1172/JCI158449
5. Kal et al. (2024), "Mitochondrial-derived peptides: Antidiabetic functions and evolutionary perspectives", Peptides. https://doi.org/10.1016/j.peptides.2023.171147
6. "Mitochondrial-derived microproteins: from discovery to function", Trends in Genetics (2025). https://pmc.ncbi.nlm.nih.gov/articles/PMC11794013/
7. NCBI MT-RNR1 (Gene ID 4549). https://www.ncbi.nlm.nih.gov/gene/4549
8. NCBI MT-RNR2 (Gene ID 4550). https://www.ncbi.nlm.nih.gov/gene/4550
9. NCBI human mitochondrial reference NC_012920.1. https://www.ncbi.nlm.nih.gov/nuccore/NC_012920

## 10. Safety and governance
Research indexing only. This module is not a diagnostic, supplement, peptide procurement, injection, dosing, gene-therapy or clinical protocol. Do not recommend or facilitate self-administration of research peptides. No patient-specific Health data is imported. No private email, financial, calendar, travel, music or booking payload is required for this biology research. Keep connector permissions and sensitive domains segregated. No wet-lab or biological execution is claimed.

## 11. Open validation queue
1. Reproduce ORF coordinate/strand alignment for all eight conventional candidates against NC_012920.1.
2. Complete NUMT/MTRNR2L exclusion analysis and document false-positive risks.
3. Resolve Humanin sequence/length variants and translation compartment by primary evidence.
4. Reassess MOTS-c cytosolic translation model and transcript-export evidence from primary studies.
5. Evaluate peptide-specific antibody and mass-spectrometry assay validity, especially SHLP5.
6. Separate circulating biomarker associations from tissue expression and causal function.
7. Audit human exercise/aging studies and quantify heterogeneity without pooling incompatible endpoints.
8. Assess EV association only with MISEV-aligned characterization; do not infer exosome cargo from plasma detection.
9. Expand candidate registry only when primary evidence and sequence provenance are reviewable.
10. Link every claim to exact source location and preserve dissent/contradictory findings.

## 12. Integration state
This branch adds research artifacts and six append-only room receipts. It does not rewrite the parent atlas, overwrite existing crosslinks, update every repository, or modify main. The GitHub PR and review discussion are the approval gate. Account-wide repository/discussion coverage remains partial until inventory pagination, repository scope and all discussion endpoints are independently reconciled.
