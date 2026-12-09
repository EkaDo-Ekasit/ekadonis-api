# GEN1 MDP / SHLP — Six-Room Exchange Loop
Date: 2026-12-10
Root: N001 / NS-TC-000001
Branch: research/mdp-shlp-exchange-loop-20261210
Parent: research/shlp-gen1-portable-migration-20261210
Exchange board: https://github.com/EkaDo-Ekasit/ekadonis-api/issues/140
Related review: https://github.com/EkaDo-Ekasit/ekadonis-api/issues/138
Prior MDP PR: https://github.com/EkaDo-Ekasit/ekadonis-api/pull/135
Prior SHLP PR: https://github.com/EkaDo-Ekasit/ekadonis-api/pull/137
Continuity PR: https://github.com/EkaDo-Ekasit/ekadonis-api/pull/139

MODE=HUMAN_REVIEW_EXCHANGE / APPEND_ONLY / SIMULATION_ONLY
GOVERNANCE=ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; SOURCE_TRACE_REQUIRED; UNKNOWN=HOLD

## 1. Purpose
Create a repeatable exchange between the six N001 rooms and external reviewers. The outbound artifact asks specific, falsifiable questions. The inbound artifact is a reviewer response with source trace and limitations. The response is not automatically accepted: it is triaged, checked against primary evidence, and recorded as a new dated receipt.

The metaphor of “sending a ball” means an invitation to contribute, not a requirement for immediate reply. A delayed reply, a correction, a null result, or no reply are all retained as part of the history.

## 2. Scientific object model
Keep these evidence layers separate:
1. mtDNA reference, sequence, strand, coordinates, genetic code and candidate sORF.
2. Transcript evidence.
3. Translation / ribosome association evidence and proposed compartment.
4. Peptide identity and endogenous detection with assay specificity.
5. Localization, secretion, plasma detection and EV/exosome cargo.
6. Functional response, pathway, tissue/cell model and phenotype.
7. Human observational, longitudinal, intervention, safety and efficacy evidence.

An upstream layer does not prove a downstream layer. mtDNA encoding does not prove translation inside the mitochondrion. A change in ATP concentration does not equal ATP production flux. Plasma detection does not prove EV cargo. Preclinical activity is not clinical efficacy.

## 3. Canonical scope
- Humanin
- MOTS-c
- SHLP1, SHLP2, SHLP3, SHLP4, SHLP5, SHLP6

Keep SHLP2b and any newly proposed candidates as separate provisional entities. Do not silently fold them into canonical SHLP1–6.

## 4. Six-room outbound prompts and intake routing

### ROOM 01 — Genome & Epigenome
Outbound: Request exact reference accession/version, coordinate convention, strand, genetic code, initiation/termination rules, reproducible ORF extraction and NUMT/MTRNR2L exclusion.
Inbound checks: reference checksum or official accession, alignment resources and versions, parameters, ambiguous loci, reproducible code and independent rerun.
Current gate: genomic origin / NUMT exclusion is not promoted until the exact reference and full comparison are independently reproduced.

### ROOM 02 — Mitochondrial Peptide Atlas
Outbound: Request peptide-by-peptide sequence provenance, residue-level conflicts, transcript/translation/detection separation, assay validation and orthogonal confirmation.
Inbound checks: primary source page/figure/table, antibody or MS assay specificity, controls, peptide identity, tissue/species/model.
Current gate: preserve source-level sequence variants; SHLP5 assay specificity remains HOLD. Failure to obtain a specific antibody is not evidence of biological absence.

### ROOM 03 — Energy & Ion Homeostasis
Outbound: Request exact separation of ATP pool/concentration, ATP flux, OCR, respiratory capacity, membrane potential, ROS and ion handling.
Inbound checks: assay platform, normalization, controls, model, timing, raw-data availability and reproducibility.
Current gate: no direct ATP-synthesis claim from a downstream phenotype.

### ROOM 04 — Organelle & Vesicle Network
Outbound: Request intracellular localization, secretion, extracellular detection, EV association and exosome biogenesis as separate claims.
Inbound checks: particle characterization, purity/contamination controls, cargo-specific evidence, orthogonal assay and biogenesis evidence if “exosome” is claimed.
Current gate: circulating peptide is not EV cargo evidence.

### ROOM 05 — Organ–Signal Network
Outbound: Request tissue/cell-specific source-target relationships, receptor/binding-partner evidence, pathway, direction, dose-response in model and counterexamples.
Inbound checks: peptide identity, receptor perturbation, controls, model and independent replication.
Current gate: SHLP2 findings do not generalize to every SHLP. SHLP6's distinct reported pro-apoptotic signal must not be re-labelled as protective without new evidence.

### ROOM 06 — Cell Time & Aging
Outbound: Request age, sex where reported, collection time/timezone, circadian phase, fasting/exercise, disease state, sample handling and longitudinal/intervention design.
Inbound checks: cohort definition, time-series design, covariates, pre-registration, confounding and independent replication.
Current gate: cross-sectional association, longitudinal change and intervention effect remain separate evidence classes.

## 5. Exchange states
- OUTBOUND_DRAFT: question prepared, not yet reviewed.
- OUTBOUND_OPEN: review board link exists and is available to authorized participants.
- INTAKE_PENDING: response received but not verified.
- SOURCE_CHECK: source and method being checked.
- CONFLICT: response conflicts with an existing record or another source.
- HOLD: evidence incomplete, ambiguous or not reproducible.
- ACCEPT_CANDIDATE: evidence supports a narrowly scoped claim, pending room-owner review.
- REJECTED_CLAIM: evidence does not support the submitted claim; preserve rationale.
- APPENDED: a dated room receipt has been added without overwriting prior records.

## 6. Required inbound response schema
```text
ROOM_ID:
CLAIM_OR_QUESTION:
RESPONSE_TYPE: SUPPORT | CORRECT | COUNTEREVIDENCE | NULL_RESULT | UNKNOWN
PEPTIDE:
SPECIES / MODEL / TISSUE:
ASSAY / METHOD:
PRIMARY_SOURCE:
SOURCE_LOCATION: page / figure / table / accession / DOI
ACCESSION_VERSION / COORDINATES (if genomic):
OBSERVATION:
LIMITATIONS:
REPRODUCIBILITY_ASSET:
PROPOSED_STATUS: ACCEPT_CANDIDATE | HOLD | REJECT | NEEDS_REPLICATION
```

## 7. Inbound processing protocol
1. Capture the response verbatim with date, author/source and permalink; do not edit the original contribution.
2. Classify response type and target room.
3. Check whether the source is primary research, review, preprint, patent, database, or hypothesis.
4. Verify the exact cited passage, figure, table, sequence accession and methods.
5. Compare against current room receipts and the claim/evidence registry.
6. If conflicting, create a conflict record; do not resolve by vote or overwrite.
7. If supported, append a dated receipt with narrow claim scope, model, limitations and confidence.
8. Update cross-room edges only after source verification and room review.
9. Preserve rejected, null and unresolved results.
10. Bring the issue/PR permalink and relevant response text back into the ChatGPT workbench for synthesis. This is a user-mediated handoff; no automatic GitHub-to-chat ingestion is asserted.

## 8. External source anchors for reviewers
- Cobb et al. 2016, primary SHLP discovery and initial assays: https://pmc.ncbi.nlm.nih.gov/articles/PMC4925829/
- Gruschus et al. 2023, evolutionary analysis: https://www.nature.com/articles/s41598-023-41053-0
- Kal et al. 2024, MDP review: https://pmc.ncbi.nlm.nih.gov/articles/PMC10838678/
- Kim et al. 2023, SHLP2 and hypothalamic neurons: https://www.nature.com/articles/s41467-023-40082-7
- 2025 cardiovascular review: https://pmc.ncbi.nlm.nih.gov/articles/PMC11924172/
- 2026 liver disease review: https://pubmed.ncbi.nlm.nih.gov/41543486/

Reviews are maps for finding claims, not substitutes for primary studies. Evolutionary conservation is not a direct assay of peptide function. The 2026 liver review is a secondary synthesis and should be traced to its cited primary experiments before accepting any mechanistic claim.

## 9. Handoff ritual
When the user says they have released the prompt to the other side:
- Wait for the user to bring the reply; do not claim to monitor external rooms continuously.
- Accept a link, pasted comment, exported thread or redacted file.
- Preserve original response and identify exact target room.
- Produce a comparison: existing claim / incoming claim / source quality / agreement / conflict / next verification.
- Draft a new append-only receipt and cross-room map update for review.
- Do not merge or fan out to other repositories without explicit approval.

## 10. Platform and privacy boundary
GitHub Issues and PRs are currently used as review boards. This artifact does not claim that native GitHub Discussions were read or written. Do not copy private mail, Slack messages, calendar entries, travel bookings, financial records, Health records, credentials, access tokens or unrelated private data into this research repository.

No Gmail, Outlook, Slack, Spotify, Apple Music, Binance, investing, travel, Booking.com, Trip.com, calendar, Supabase, Vercel, Canva or Health action is implied by the presence of their names in the request. Connectors must be separately authorized and used only for a relevant, explicit task. No trade, booking, outbound private message, deployment or Health-record import is part of this research exchange.

## 11. Promotion gate
No merge to main until:
- primary-source claims are checked;
- sequence / coordinate discrepancies are preserved and resolved by reproducible analysis, not consensus voting;
- NUMT/MTRNR2L audit is independently reproduced;
- assay specificity and model boundaries are documented;
- each room has reviewed its proposed receipt;
- cross-room dependencies and conflicts are explicit;
- the user approves promotion.

SIMULATION_ONLY / NO_CLINICAL_CLAIM / HUMAN_REVIEW_REQUIRED.
