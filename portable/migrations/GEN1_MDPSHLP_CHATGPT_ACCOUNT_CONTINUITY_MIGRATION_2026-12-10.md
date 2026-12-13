# GEN1 SHLP / MDP — PORTABLE CONTINUITY & ACCOUNT MIGRATION GUIDE
Date: 2026-12-10
Repository: EkaDo-Ekasit/ekadonis-api
Branch: research/shlp-gen1-portable-migration-20261210
Parent research branch: research/shlp-deep-dive-20261210
Parent research PR: #137 (DRAFT / OPEN / UNMERGED)
MDP parent PR: #135 (DRAFT / OPEN / UNMERGED)
Mode: PORTABLE_REFERENCE_CAPSULE / HUMAN_APPROVED_TRANSFER / SIMULATION_ONLY
Governance: ADD_MORE_NEVER_ERASE / VERIFY_BEFORE_INTEGRATION / LEAST_PRIVILEGE

## 1. What “move the spirit/base” means in this system
Treat “spirit” as a metaphor for portable continuity, not a literal soul, consciousness, or transfer of an AI identity. The transferable base consists of:
1. Core purpose and vocabulary.
2. System architecture and six-room relationships.
3. Evidence registry, source links, uncertainty and HOLD states.
4. Schemas, operating rules, decisions and review history.
5. Portable context that a destination assistant can read and continue.
6. Links to authoritative GitHub artifacts and exact branch/commit lineage.

A destination ChatGPT account does not become the source account. This capsule is a curated reference that helps a new conversation reconstruct project context. It cannot transfer account identity, subscriptions, chat sidebar, plugin authorizations, credentials, or hidden model state.

## 2. Authoritative GitHub lineage observed
- MDP research: https://github.com/EkaDo-Ekasit/ekadonis-api/pull/135
- SHLP1–6 deep dive and six room receipts: https://github.com/EkaDo-Ekasit/ekadonis-api/pull/137
- Integrated system synthesis: research/mitochondria-derived-peptides/MDP_SHLP_MITOCHONDRIA_DRIVE_SYSTEM_SYNTHESIS_2026-12-10.md
- SHLP review board: https://github.com/EkaDo-Ekasit/ekadonis-api/issues/138
- MDP validation board: https://github.com/EkaDo-Ekasit/ekadonis-api/issues/136
- Existing genomic audits: Issues #5 and #6; do not duplicate them.
- Account-level RUN031: https://github.com/EkaDo-Ekasit/Update-Hub/pull/29

The reviewed PR #137 contains the SHLP deep-dive, integrated MDP/SHLP synthesis and six append-only room receipts (rooms 01–06). The latest observed PR status at this guide's creation: #137 DRAFT / OPEN / UNMERGED; #135 DRAFT / OPEN / UNMERGED; Update-Hub #29 DRAFT / OPEN / UNMERGED. Re-check live status before relying on it.

## 3. First-generation system base
### Core model
Mitochondria are represented as bioenergetic and signaling organelles. The research graph separates:
A. mitochondrial state (mtDNA, transcription, respiration, redox, membrane potential, ion handling, dynamics and mitophagy);
B. peptide origin and biogenesis (locus, transcript, candidate sORF, strand, code, translation compartment, peptide identity, endogenous detection, NUMT exclusion);
C. peptide signaling (localization, secretion, receptor/binding partner, pathway, feedback);
D. cell/tissue/organ observations (model, species, assay, ATP pool vs ATP flux, OCR, ROS, apoptosis, glucose handling, inflammation);
E. human translation (observational, longitudinal, intervention, safety and efficacy).

These are typed evidence layers, not a presumed universal causal chain.

### Canonical candidates
Humanin, MOTS-c and SHLP1–6 remain peptide-specific. SHLP2b and other expanded candidates remain separate from canonical SHLP1–6. mtDNA sequence origin does not by itself establish mitochondrial-compartment translation.

### Six-room topology
01 Genome & Epigenome — reference accession/version, coordinate convention, strand, sORF, NUMT/MTRNR2L exclusion.
02 Mitochondrial Peptide Atlas — peptide identity, sequence variants, assay, model and evidence.
03 Energy & Ion Homeostasis — OCR, ATP concentration, ATP flux, membrane potential and respiratory capacity kept distinct.
04 Organelle & Vesicle Network — intracellular localization, secretion, plasma detection, EV association and exosome cargo kept distinct.
05 Organ–Signal Network — tissue/species/cell-specific edges with sources and assay metadata.
06 Cell Time & Aging — age, collection time/timezone, circadian phase, fasting, exercise, disease and sample handling.

### Evidence rules
- Primary sources outrank reviews for sequence and functional claims.
- Preserve conflicting sequences; never resolve by majority vote.
- Candidate ORF, transcript, translation, peptide detection, tissue expression and function are separate gates.
- Mouse results remain mouse results; cell-line findings remain model-specific.
- SHLP5 assay specificity remains HOLD; failed antibody development is not evidence of absence.
- SHLP6's reported pro-apoptotic behavior must not be generalized as protective.
- PRECLINICAL is not CLINICAL. No therapeutic efficacy, dosing, or self-administration inference.
- Circulating peptide does not establish EV/exosome cargo.
- No personal Health data, private messages, provider tokens or secrets in this repository.

## 4. ChatGPT account-to-account reference migration
OpenAI currently supports exporting eligible personal-account data and uploading exported conversation JSON into a new conversation in another personal ChatGPT account as reference. It does not merge accounts or recreate the old chat sidebar, memories, custom instructions, GPTs, subscriptions, settings, files or workspace access.

### Source account: export
1. Sign in to the ChatGPT account that contains the source conversations.
2. Open Settings → Data Controls → Export Data → Confirm Export.
3. Wait for the export email/SMS. The download link expires 24 hours after it is received; download while signed in to the requesting account.
4. Extract the ZIP locally. It normally includes conversations.json (large exports may split conversations into numbered JSON files).
5. Review the export and select only relevant project conversations. Treat the full export as sensitive private data; do not commit it to a public repository or share it with untrusted services.

Official instructions:
- https://help.openai.com/en/articles/7260999-exporting-your-chatgpt-history-and-data
- https://help.openai.com/en/articles/9106926-transferring-conversations-from-1-chatgpt-account-to-another-chatgpt-account

### Destination account: load reference
1. Sign in to the ChatGPT account that should continue the project.
2. Start a new conversation and upload this curated migration capsule first.
3. Upload only the relevant exported conversation JSON file(s), privately, if more historical detail is needed. If the export is too large, split it or upload selected numbered files.
4. Ask the destination assistant to extract a concise project memory summary, decisions, open questions and exact GitHub links. Review the result for accuracy.
5. Update the destination account's Memory summary manually where appropriate in Settings → Personalization → Memory. Memory is not a byte-for-byte import of the source account.
6. Reconnect each desired app/plugin in the destination account separately and review its permissions. Never copy provider credentials or API tokens into chat or GitHub.

Official Memory overview: https://help.openai.com/en/articles/8590148-memory-in-chatgpt

### What does not transfer automatically
- Old chat history is not recreated as separate chats or restored in the destination sidebar.
- Accounts and subscriptions are not merged/transferred by conversation upload.
- Memory, custom instructions, GPTs, files, connected apps, plugin authorization, OAuth grants and credentials are not transferred by the JSON upload.
- GitHub repository ownership and permissions are separate from ChatGPT account migration.
- This process does not transfer model weights, hidden state, consciousness, or a literal AI identity.

## 5. GitHub-to-current-account continuity
1. Keep GitHub as the versioned source of truth for project documents, schemas, room receipts and review history.
2. In the destination ChatGPT account, connect/authorize GitHub separately and grant only the repositories needed.
3. Open the links in section 2 and verify repository, branch, commit SHA, PR state and file readback.
4. Upload this capsule into the destination conversation as a portable index; do not rely on memory alone for exact technical details.
5. Make future changes on review branches, add new receipts, and use PR review. Do not overwrite or bulk-copy unreviewed repositories.
6. Reconcile the repository inventory before any account-wide fan-out. Native GitHub Discussions coverage must be verified separately; Issues/PRs are not proof that every Discussion was updated.

## 6. Suggested first message in the destination account
“I am continuing the first-generation MDP/SHLP system. Read the attached GEN1 migration capsule as a curated reference, not as proof of live access. Preserve the six-room topology, exact source lineage, evidence grades, unresolved sequence conflicts and HOLD states. First inspect the linked GitHub PRs/issues and report current branch/commit/status. Do not merge, bulk-edit, send messages, access Health records, trade, book travel, or connect apps unless I explicitly authorize that specific action. Keep ADD_MORE_NEVER_ERASE and VERIFY_BEFORE_INTEGRATION.”

## 7. Migration acceptance checklist
- [ ] Destination account is confirmed by the user.
- [ ] Curated capsule uploaded and readable.
- [ ] Relevant source conversations exported and selectively uploaded, if required.
- [ ] Project memory summary reviewed and corrected by the user.
- [ ] GitHub connection authorized separately and readback verified.
- [ ] PRs/issues/branch heads rechecked live.
- [ ] Each external app reconnected separately with least privilege.
- [ ] No secrets, credentials, patient data or unrelated private conversations copied.
- [ ] User approves any repository write, merge, provider action or broad rollout.

## 8. Current status and non-claims
This document is a portable migration guide and curated project index. It does not perform a ChatGPT account merge, import the user's full export, move subscriptions or memory, reconnect plugins, transfer repository ownership, migrate every GitHub room, or update all account repositories. Source account identity and destination account identity must be confirmed by the user during the actual export/import steps.

SIMULATION_ONLY / REFERENCE_ONLY / HUMAN_APPROVAL_REQUIRED.
