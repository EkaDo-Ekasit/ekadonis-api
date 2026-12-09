# RUN031 — MDP / SHLP External Evidence Delta and Six-Room Integration Plan
Date: 2026-12-10
Repository: EkaDo-Ekasit/ekadonis-api
Branch: research/shlp-deep-dive-20261210
Parent PR: #137 (DRAFT; NOT MERGED)
Review board: Issue #138
Rule: ADD_MORE_NEVER_ERASE
Mode: RESEARCH_INDEX_ONLY / SIMULATION_ONLY

## 1. Purpose and trace
This file extends RUN030 and the existing MDP/SHLP synthesis. It does not replace the parent module, sequence audit, six room receipts, or prior evidence. Current branch head before this addition was the RUN030 commit 09ec3f5d9f6de3d69a598cf5272daecffaa6dafe. Existing Issues #5 and #6 remain the authoritative genomic/NUMT audit tracks.

## 2. External evidence delta (newly indexed)
### A. 2025 cardiovascular review
"Mitochondria-derived peptides: Promising microproteins in cardiovascular diseases" (2025 review; PMCID PMC11924172).
- Reviews Humanin and MOTS-c in cardiovascular disease models and discusses MDP biology.
- It also emphasizes that the mitochondrial genome encodes only 13 canonical proteins and that most mitochondrial-function-related proteins are nuclear encoded.
- Treat as a review-level synthesis, not proof of clinical efficacy or SHLP-specific cardiovascular treatment.
Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC11924172/

### B. 2026 liver-disease review
"Mitochondrial-derived peptides in liver disease: Emerging regulators of hepatic metabolism and therapeutic targets" (PMCID PMC12788896).
- Summarizes proposed intracellular, autocrine, paracrine and endocrine signaling roles of MDPs.
- Notes proposed export routes including extracellular vesicles and unconventional secretion, but mechanisms remain incompletely resolved.
- Plasma detection alone cannot establish EV/exosome packaging, cellular origin or causal liver effects.
Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC12788896/

### C. 2026 pain review
"Mitochondrial-derived peptides: emerging therapeutic targets at the intersection of mitochondrial dysfunction and pain" (PMCID PMC13760266).
- Focuses primarily on Humanin and MOTS-c preclinical pain models.
- Explicitly notes SHLPs, including SHLP2, have not been directly studied in pain in the reviewed literature; proposed links are indirect hypotheses.
- This is a useful negative-evidence boundary: do not create a SHLP analgesic claim from broader MDP findings.
Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC13760266/

### D. Canonical family versus expanded candidate
Canonical family for this project remains Humanin, MOTS-c and SHLP1–6 (eight MDPs).
SHMOOSE is a separately reported additional candidate in later reviews. Keep it in an EXPANDED_CANDIDATE registry; do not silently add it to the canonical SHLP/MDP eight or conflate it with SHLP2b.
Source: https://pmc.ncbi.nlm.nih.gov/articles/PMC11924172/

## 3. Integrated scientific model (claim-safe)
Mitochondrial state / stress
  -> mtDNA transcription and candidate sORF context
  -> candidate MDP translation / biogenesis (mechanism can differ by peptide)
  -> intracellular signaling and/or extracellular release (each edge needs direct evidence)
  -> cell-specific response
  -> tissue / organ observation
  -> organism-level phenotype
  -> clinical translation (NOT ESTABLISHED)

This is a directed evidence graph, not a universal causal pathway. Every edge must carry: source, species, tissue/cell model, assay, direction, effect size if reported, replication status, confidence grade, contradiction links and unresolved confounders.

Do not collapse:
- mitochondrial respiration vs MDP production;
- MDP abundance vs MDP signaling activity;
- ATP pool vs ATP flux;
- OCR vs respiratory capacity;
- mitochondrial membrane potential vs ATP synthesis;
- intracellular peptide vs plasma peptide vs EV cargo;
- animal model outcome vs human clinical efficacy.

## 4. Six-room integration contract
01 Genome & Epigenome
- Own accession/version, strand, coordinate conventions, sORF extraction, translation table, reference checksums and NUMT/MTRNR2L alignment.
- No mitochondrial-origin VERIFIED status before Issues #5/#6 pass.

02 Mitochondrial Peptide Atlas
- Canonical entities: Humanin, MOTS-c, SHLP1–6.
- Separate aliases/forms: Humanin 21-aa and 24-aa reports; SHLP2b expanded candidate; SHMOOSE expanded candidate.
- Preserve SHLP5 assay HOLD and SHLP6 peptide-specific pro-apoptotic findings.

03 Energy & Ion Homeostasis
- Link each peptide to exact measured endpoints and model.
- No inference that a peptide directly generates ATP or uniformly increases mitochondrial output.

04 Organelle & Vesicle Network
- Separate mitochondrial localization, cytosolic localization, secretion, plasma detection and EV/exosome cargo.
- Require MISEV-aligned isolation, characterization, controls and cargo evidence before EV assignment.

05 Organ–Signal Network
- Preserve species/tissue/organ/model and route (intracellular, autocrine, paracrine, endocrine) as distinct fields.
- Do not transfer mouse tissue findings to human tissues.

06 Cell Time & Aging
- Capture age, sex where reported, tissue, fasting/time-of-day, activity/stress context, sample handling and assay platform.
- Treat cross-sectional age association separately from longitudinal change and causal aging mechanisms.

## 5. Evidence governance additions
- EVIDENCE_TYPE: PRIMARY_IN_VITRO | PRIMARY_ANIMAL | HUMAN_OBSERVATIONAL | HUMAN_INTERVENTIONAL | REVIEW | COMPUTATIONAL.
- CLAIM_SCOPE: PEPTIDE_SPECIFIC | MODEL_SPECIFIC | TISSUE_SPECIFIC | ORGANISM_LEVEL | CLINICAL.
- NEGATIVE_EVIDENCE and NOT_STUDIED must be explicit values; absence of a study is not a positive result.
- A review cannot upgrade a claim beyond the underlying primary evidence.
- Expanded candidates must never overwrite canonical registry membership.
- Any new edge must include a provenance URL/DOI/PMID/PMCID and a verification date.

## 6. External/internal research workflow
1. Search external primary studies and reviews; record bibliographic identity and publication type.
2. Search existing GitHub issues, branches, room receipts and source files before creating a new object.
3. Compare new claims with existing internal claims; preserve disagreements as linked records.
4. Classify claim type, model, evidence level and negative evidence.
5. Append to this branch and link the record in Issue #138.
6. Require room review receipts and independent genomic/assay gates before any merge.
7. Keep personal Health, email bodies, financial, travel and account credentials outside the public research repository.

## 7. Account-wide implementation boundary
The available GitHub tool snapshot exposes a first-page repository listing of 100 repositories; this is not a complete content-level inventory of every repository, branch, issue, discussion or project board. The work in this RUN is confined to ekadonis-api and its MDP/SHLP branch and review board.
No account-wide write, external account synchronization, financial transaction, travel booking, email modification, Health-data ingestion, Supabase schema change or Vercel deployment was performed.
Other providers require explicit account connection and authorization; directory availability is not authenticated access.

## 8. Current gate status
SIX_ROOM_ARCHITECTURE: DEFINED_IN_EXISTING_BRANCH
NEW_EXTERNAL_REVIEW_DELTA: INDEXED_HERE
SHMOOSE: EXPANDED_CANDIDATE_ONLY
SHLP_PAIN_EVIDENCE: NOT_DIRECTLY_STUDIED_IN_REVIEWED_2026_REVIEW
OFFICIAL_NC_012920.1_CHECKSUM: PENDING
GRCh38.p14 / RHNumtS.2 / MTRNR2L_ALIGNMENT: NOT_RUN
NUMT_EXCLUSION: NOT_PASSED
SHLP5_ASSAY: HOLD
PR_137: DRAFT / NOT_MERGED
ACCOUNT_WIDE_REPOSITORY_AUDIT: INCOMPLETE
ACCOUNT_WIDE_SERVICE_SYNC: NOT_PERFORMED
MAIN_DEPLOYMENT: NOT_AUTHORIZED
