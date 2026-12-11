# N001 AutoResearch Validation Protocol
Date: 2026-12-09
Parent: N001 Four-Organ Symphony
Branch: autoresearch/n001-four-organ-20261209
Mode: RESEARCH_ONLY / SIMULATION_ONLY / NO_VERSION
Policy: ADD_MORE_NEVER_ERASE

## Evaluation layers
A. Artifact checks (deterministic)
- Markdown and TSV parse; JSON schema validates where applicable.
- Every source has a stable ID, title, authorship, publication date, DOI/URL,
  source type and retrieval date.
- All quoted or paraphrased claims map to a source; retracted/corrected status
  is checked where available.
- Units, sample identity, species, tissue, cell type, compartment, assay,
  normalization and time axes are explicit.
- No source value is silently copied into a different variable or unit.

B. Process checks (reproducibility)
- Freeze input snapshot and record its checksum only when actually computed.
- Record code commit, environment, dependency lock, random seed, exact command,
  timestamps, runtime and resource limits.
- Keep raw outputs immutable; derive summaries in separate files.
- Repeat deterministic tests; disclose non-determinism and failed runs.
- One conceptual change per trial; compare against the same baseline.

C. Scientific claim checks (human review)
- Distinguish established physiology, context-dependent mechanisms,
  hypothesis, model assumption and unknown.
- Check whether evidence is primary research, review, preprint or benchmark.
- Evaluate whether a source directly supports the exact organ, species,
  population, endpoint and causal direction claimed.
- Require domain-expert review before biological interpretation is upgraded.

## Metrics
Choose one primary metric and predeclare direction and acceptance threshold.
Possible computational metrics: schema pass rate, citation precision on a
manually adjudicated sample, reproducibility rate, unit-consistency rate,
missing-data detection sensitivity, or simulation error against a fixed
synthetic ground truth. Report denominators and uncertainty.
Do not combine unlike metrics into a single score without a justified,
predeclared weighting model. No metric is currently populated by this file.

## Four-Organ data firewall
HEMODYNAMIC, NEURAL_ENDOCRINE, INTERSTITIAL_LYMPHATIC and CELLULAR_ENERGY
are separate layers. CNS glymphatic/CSF, meningeal lymphatics and peripheral
lymphatics are not interchangeable. Lymph is not inter-organ ATP transport.
ATP pool is not ATP flux; oxygen consumption is not ATP synthesis rate.

## Experiment record minimum
experiment_id, question, hypothesis, evidence_snapshot, inclusion_criteria,
baseline_commit, candidate_commit, exact_command, environment, seed,
primary_metric, baseline_value, candidate_value, status, raw_log_path,
reviewer, limitations, timestamp, notes.

## Promotion gates
G0: source provenance complete.
G1: data/schema/units/time checks pass.
G2: baseline and experiment reproducible.
G3: independent scientific review completed.
G4: all relevant reciprocal data/provenance reviews approved.
No gate is inferred from a successful software test. Current Four-Organ state:
12 directed edges retained; 12 reciprocal reviews ALL_PENDING; G3/G4 NOT MET.

## Stop / rollback
Stop immediately on scope drift, sensitive data, missing permission, unsafe
execution, untracked input mutation or evaluation-harness modification.
Revert only the experimental branch's candidate code; preserve logs and
register rows. Never delete source records or alter main.
