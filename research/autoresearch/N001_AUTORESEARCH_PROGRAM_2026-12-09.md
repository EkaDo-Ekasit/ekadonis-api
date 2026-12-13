# N001 AutoResearch Program — Karpathy-inspired adaptation
Date: 2026-12-09 (Asia/Bangkok)
Project: NEBULA N-001 / Four-Organ Symphony
Mode: RESEARCH_ONLY / SIMULATION_ONLY
Version: NO_VERSION
Branch: autoresearch/n001-four-organ-20261209
Policy: ADD_MORE_NEVER_ERASE

## Objective
Build a reproducible, evidence-auditable research loop for literature synthesis,
data-contract validation and bounded computational simulations concerning
HEART, BRAIN, KIDNEY and LYMPHATIC systems. This is an adaptation of the
workflow pattern in karpathy/autoresearch, not a claim that N-001 is the
original training system or that biological discovery has been automated.

## Research loop
1. Define one falsifiable question and its scope.
2. Freeze the evidence set, data snapshot, units, inclusion criteria and metric.
3. Record a baseline before changing code, assumptions or model parameters.
4. Propose one isolated change per experiment.
5. Run only a deterministic, bounded, non-clinical computational test.
6. Record command, environment, input identifiers, commit, seeds, logs,
   metric, resource use, warnings and failure state.
7. Independently verify calculations, citations and data lineage.
8. KEEP only if the predeclared metric improves without violating guardrails;
   otherwise DISCARD or HOLD while preserving the record.
9. Append the result; never erase failed trials or overwrite source evidence.
10. Human review is required before any integration beyond this branch.

## Fixed evaluation contract
- Metrics must be selected before a run and must match the research question.
- Never compare different populations, species, tissues, compartments,
  assay methods, units or sampling phases without an explicit justified model.
- Separate ATP pool/concentration, ATP synthesis rate, ATP turnover, oxygen
  consumption rate and glycolytic rate.
- Keep event time, observation time, ingestion time, perturbation-relative
  time, circadian phase and developmental stage distinct.
- No imputation of missing primary measurements; label MISSING or HOLD.
- A literature association, shared timestamp, cross-link or review article
  does not establish causation.
- Keep healthy, acute perturbation, chronic disease, animal, cell-culture and
  human clinical evidence in separate strata.
- No patient-level inference, diagnosis, clinical threshold or treatment advice.

## Allowed scope
- Literature retrieval and source-quality assessment.
- Citation and metadata validation.
- Schema, lineage, timestamp, unit and missingness checks.
- Reproducible calculations on supplied, permitted, de-identified or synthetic
  data, clearly labelled by provenance.
- Hypothesis comparison and explicitly labelled simulation.
- Static documentation and branch-local experiment records.

## Prohibited without separate explicit authorization and appropriate oversight
- Clinical decisions, diagnosis, treatment or patient monitoring.
- Wet-lab, animal, human-subject or biological intervention.
- Fabricating primary assays, ATP values, organ measurements or outcomes.
- Writing to production databases, sending messages, changing calendars,
  deploying services, merging to main or fan-out edits across repositories.
- Autonomous unbounded execution or continuing after a stop request.

## Decision states
BASELINE | KEEP | DISCARD | CRASH | HOLD | NEEDS_HUMAN_REVIEW
A better score does not override a safety, provenance, reproducibility or
scope violation. HOLD is not failure and does not imply rejection of the
whole project.

## Stop conditions
Stop on missing/changed inputs, schema drift, unclear permissions, unexpected
network access, non-deterministic evaluation, resource/time limit, sensitive
data exposure, or any request to leave the approved scope. Ask for human review.

## Source basis
- Karpathy, autoresearch repository and README:
  https://github.com/karpathy/autoresearch
- Karpathy, program.md experiment protocol:
  https://github.com/karpathy/autoresearch/blob/master/program.md
- Zhang et al. (2026), How Is Automated Research Evaluated? A Survey of
  Benchmarks and Evaluation Practices, Findings of AACL 2026:
  https://aclanthology.org/2026.findings-aacl.148/
- Gao, Yu & Li (2026), Large Language Model Agents for Autonomous Scientific
  Research: A Lifecycle Survey of Methods, Systems, Benchmarks, and Risks:
  https://doi.org/10.3390/superintelligence1020008
- Ding et al. (2026), Autonomous Research Agents: A Survey of AI Scientists
  and the Verification Gap:
  https://arxiv.org/abs/2608.05179

## Current status
Program and register are documentation only. No training run, GPU benchmark,
biological experiment, clinical validation or autonomous research loop has
been executed by this commit. Four-Organ Symphony's 12 reciprocal reviews
remain PENDING; integration remains PENDING_RECIPROCAL_REVIEW.
