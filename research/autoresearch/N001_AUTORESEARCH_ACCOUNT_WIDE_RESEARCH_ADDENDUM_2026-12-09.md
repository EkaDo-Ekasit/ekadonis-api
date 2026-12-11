# N001 AutoResearch — Account-wide Research and Integration Addendum
Date: 2026-12-09 (Asia/Bangkok)
Project: NEBULA N-001 / Four-Organ Symphony
Mode: RESEARCH_ONLY / SIMULATION_ONLY
Version: NO_VERSION
Policy: ADD_MORE_NEVER_ERASE / VERIFY_BEFORE_INTEGRATION
Canonical research branch: `autoresearch/n001-four-organ-20261209`

## 1. Purpose and scope
This record extends the Karpathy-inspired AutoResearch specification with
current external literature, GitHub repository/PR evidence, Slack and Vercel
discussion-board evidence, and connector capability findings. It is a
documentary research and governance update. It does not activate a background
agent, start an unbounded loop, execute a GPU experiment, or authorize
account-wide writes.

## 2. What the original Karpathy system actually does
The upstream `karpathy/autoresearch` project is a deliberately small
single-GPU LLM-training experiment. Its default research contract is:
- `program.md` expresses the agent's research instructions.
- `prepare.py` is fixed: data preparation, constants and evaluation harness.
- `train.py` is the single file the agent changes.
- The first run is the baseline.
- Each training run has a fixed five-minute training budget.
- The primary metric is validation bits-per-byte (`val_bpb`), lower is better.
- The agent logs commit, metric, memory, status and description to a
  tab-separated results file, then keeps an improvement or discards a
  non-improvement.
- The original loop is designed to continue autonomously; N-001 deliberately
  does NOT inherit unbounded execution or permission to self-modify canonical
  biological records.

N-001 is therefore an adaptation of the experimental-control pattern, not a
port of Karpathy's LLM training code. Its custom 19-column results register
adds evidence snapshot, inclusion criteria, seed, environment, reviewer,
limitations and lineage fields. It is not interchangeable with upstream's
five-column `results.tsv`.

## 3. External research synthesis
### 3.1 AutoResearch method
Karpathy's upstream `program.md` specifies a baseline-first workflow,
fixed evaluation, one editable training file, a five-minute GPU run, metric
extraction and keep/discard decisions. The immutable evaluator is essential:
an agent must not improve its score by changing the test itself.

### 3.2 Evaluation and verification of autonomous research
- Zhang et al. (2026), *How Is Automated Research Evaluated? A Survey of
  Benchmarks and Evaluation Practices*, Findings of AACL 2026, organizes
  evaluation across benchmark outcomes and evaluation practices. N-001 should
  predeclare the metric and report the denominator, uncertainty and failed
  trials rather than rely on a single attractive result.
- Gao, Yu & Li (2026), *Large Language Model Agents for Autonomous Scientific
  Research: A Lifecycle Survey of Methods, Systems, Benchmarks, and Risks*,
  reports uneven maturity: retrieval-grounded research and ML engineering
  show repeatable benchmark gains, while open-ended ideation, end-to-end
  discovery and trustworthy reporting remain fragile. The review describes
  fabrication, mis-citation and overconfident reporting as continuing risks.
- Ding et al. (2026), *Autonomous Research Agents: A Survey of AI Scientists
  and the Verification Gap*, finds a substantial gap between released code
  and reproducibility/claim verification. In its coded runnable systems,
  83% released code, while only 38% released seeds or execution traces and
  38% reported a novelty-verification method; no LLM-era system in its corpus
  met the survey's criterion for an externally validated in-loop oracle.

### 3.3 N-001 design consequence
A successful parser, test, benchmark or CI run proves only the property that
the test measures. It does not prove biological truth, causal direction,
clinical validity, novelty or external reproducibility. Each research result
must therefore carry separate artifact, process and scientific-review states.

## 4. Internal GitHub synthesis
### 4.1 Universal Plugin ↔ Room Bus — PR #102
Observed PR: https://github.com/EkaDo-Ekasit/ekadonis-api/pull/102
- Draft / open / unmerged.
- Head branch: `n001-universal-plugin-room-bus-20261209`.
- Base branch: `n001-atp-cross-system-20261209`, not `main`.
- Registry describes 17 providers and six current Atlas rooms.
- Exact-head validation run 48263212574 completed SUCCESS.
- This is a connector/room governance contract, not proof that every adapter
  has usable OAuth scope, every provider action works, or every repository
  has adopted the policy.
- The PR records one repository adopted and 175 repositories pending
  individual room inventory and validation.

### 4.2 Four-Organ Symphony — issue #120 and canonical matrix
Issue: https://github.com/EkaDo-Ekasit/ekadonis-api/issues/120
Canonical matrix:
`research/mitochondria-vesicle-cell-time/N001_FOUR_SYSTEM_12_RECIPROCAL_CROSSTALK_MATRIX_NO_VERSION.md`
- HEART, BRAIN, KIDNEY and LYMPHATIC remain six unordered pairs / 12
  directed biological edges.
- A separate register contains 12 directed reciprocal data/provenance reviews.
- All 12 reviews remain PENDING; integration remains
  PENDING_RECIPROCAL_REVIEW.
- Metadata approval cannot establish causality, mechanism or clinical utility.
- ATP pool/concentration, ATP synthesis rate, ATP turnover, OCR and glycolytic
  rate remain separate variables. Lymph is not an inter-organ ATP delivery
  route. CNS glymphatic/CSF, meningeal lymphatic and peripheral lymphatic
  structures remain distinct.

### 4.3 Whole-organism RUN023 audit — PR #113
PR: https://github.com/EkaDo-Ekasit/ekadonis-api/pull/113
- Draft / open / unmerged; branch `n001-organ-system-symphony-audit-20261209`
  targets `n001-bridge-live`, not `main`.
- It audits the Heart room, six Atlas rooms, global registry and local
  crosslink files. This is a broader registry audit, NOT the same object as
  the Four-Organ 12-edge matrix.
- Global registry read-back: 263 nodes, 175 relationships, 135 sources.
- Six local room crosslink files: 263 edge records.
- Comparison: 49 shared normalized relationship signatures, 136 local-only
  signatures and 126 registry-only signatures.
- Eight unresolved local endpoint identifiers; 92 local edges lack
  `source_id`; one synthetic source ID is absent from the registry.
- The older `GLOBAL_RELATIONSHIP_AUDIT.json` describes an earlier
  113-node/49-relationship scope and is stale for the current registry.
- Preserve all original edges. Do not auto-create biological nodes, silently
  deduplicate room-local evidence, or promote unresolved edges.
- Nine workflow runs were returned for the recorded exact head
  `d9e0bbe2024478dca0227c40af7f7ae53920e0a4`, all completed successfully.
  These are general repository validators; they do not replace a dedicated
  independent review of the RUN023 discrepancy set.

### 4.4 Account-wide repository audit and identity reconciliation
Update-Hub PR #25:
https://github.com/EkaDo-Ekasit/Update-Hub/pull/25
- L1: 176 repository identities reconciled in the audit crosswalk
  (172 unique IDs in numbered batches + 4 separately tracked core repos).
- L2: prior root-tree snapshot covers 176 listings; 30 targeted repositories
  are recorded in the latest account inventory; 26 of those are generic
  AI Studio README cases.
- L3: content-level review remains targeted to 8 repositories, with 15 prior
  findings (11 high, 4 medium) and two additional high findings recorded.
- L4: NOT_READY_FOR_ACCOUNT_WIDE_PROMOTION.
- The 16-repository targeted sample in the current refresh is not added to
  the 30-repository total until exact-ID overlap is reconciled. Earlier
  40-entry batch ledgers, 16-root samples and 8 partial-content labels are
  distinct snapshots/dimensions and must not be summed.
- Visibility discrepancy remains HOLD: a live installed-repository search
  returned 176 total / 169 private / 7 public, while the persisted reconciled
  inventory records 176 total / 170 private / 6 public. Total count agrees;
  one repository's visibility classification requires exact-ID refresh.
- The current branch-specific inventory does not authorize mass edits to
  the other 175 repositories.

## 5. Discussion-board review
### Slack
Read-only searches across public and private channel types returned relevant
N-001 status messages in `#-ekad`, `#n001-anomaly-validation`,
`#general` and `#random`. Findings include:
- PR #25 Batch 02: ten additional repositories reported as generic
  AI-Studio-README-only on their `main` roots; L2 partial / L3 not assessable.
- Account-wide checkpoint: 176 identities, earlier 16/160 sample, deep audit
  incomplete.
- New cardiac/energy research announcements PRs #93–#97 and later
  whole-organism PRs #107–#113.
- No Slack messages were posted or edited. No DMs or group DMs were searched.
- Private-channel name search for N-001 returned no matching channel names;
  this is not proof that no other private channels exist.

### Vercel General board
Read-only inspection found the `dev` and `general` channels. Relevant threads
include the MINTRA system-refresh/account-audit thread, cross-plugin research
synthesis, Room Bus/System Heart rollout, and RUN023 Whole-Organism Symphony.
No board messages were posted or edited. A Vercel project search for the
`ekadonis-api` repository returned no project.

## 6. Provider capability and minimum-use report
The Room Bus registry records 17 providers, but connector presence is not
equivalent to verified end-to-end authorization:
- Recorded connected scopes: Gmail, Outlook, Spotify, Slack, Supabase,
  Google Calendar and Vercel.
- GitHub tools are available; its scope probe returned no scope list.
- Binance, Skyscanner, Flight Network, Booking.com, Trip.com and Apple Music
  have connector/tool entries but no permission scope list in the registry.
- Data and Product Design have conflicting/not-installed catalog status.
- Public Equity Investing workflows are available as a skill; no matching app
  connection is confirmed.

Observed reads in this pass:
- GitHub: repository, PR, issue, branch-file and workflow metadata/content.
- Slack: channel searches and discussion summaries.
- Gmail: a narrow project-keyword search returned four broad NEBULA-related
  thread matches; no message bodies were imported or sent.
- Outlook: no AutoResearch/N-001 search matches.
- Vercel: General board channels and threads read; no project matched
  `EkaDo-Ekasit/ekadonis-api`.
- Supabase: project listing returned zero projects.

Spotify/Apple Music, Binance, flight/travel, booking, calendar, Data and
Public Equity Investing were not queried because they do not supply evidence
needed for this biomedical/repository-audit task. Product Design was not
invoked because no UI/prototype task was requested. No financial, travel,
music, calendar, purchase, message-send or database-write action was taken.

## 7. Required AutoResearch gates for N-001
1. Freeze the evidence snapshot and inclusion/exclusion criteria.
2. Define one falsifiable question and one primary metric before each trial.
3. Record a baseline first; do not tune the metric or evaluator after seeing
   candidate results.
4. Run one bounded, isolated computational change per trial.
5. Record commit, exact command, environment, seed, inputs, outputs, runtime,
   resources, metric, failures and reviewer.
6. Preserve raw output and failed trials; append a decision rather than
   overwriting prior records.
7. Independently verify citations, units, timestamps, endpoint identity and
   reproducibility.
8. Require domain review before biological interpretation is upgraded.
9. Keep all 12 reciprocal reviews pending until each has a named,
   attributable review and source-backed disposition.
10. Stop on missing permissions, changed inputs, data leakage, non-determinism,
    schema drift, safety violation or scope drift.

## 8. Current state
- AutoResearch specification: DOCUMENTED.
- Four AutoResearch artifacts: read-back verified on the dedicated branch.
- Baseline run: NOT_EXECUTED.
- Experiments logged: 0.
- GPU training/benchmark: NOT_EXECUTED.
- Biological experiment/clinical validation: NOT_PERFORMED / NOT_ESTABLISHED.
- Four-Organ reciprocal reviews: 12 / ALL_PENDING.
- RUN023 discrepancy set: HOLD for reconciliation and independent review.
- Room Bus policy: one repository; 175 remaining repositories pending.
- Account-wide promotion: NOT_READY.
- No default-branch write, merge, deployment, production database mutation,
  provider permission change, email send, Slack/Vercel post, trade, booking,
  purchase or background-agent activation.

## 9. External source register
- Karpathy autoresearch README:
  https://github.com/karpathy/autoresearch
- Karpathy autoresearch program:
  https://github.com/karpathy/autoresearch/blob/master/program.md
- Zhang et al. (2026), AACL Findings:
  https://aclanthology.org/2026.findings-aacl.148/
- Gao, Yu & Li (2026), *Journal of Superintelligence*:
  https://doi.org/10.3390/superintelligence1020008
- Ding et al. (2026), *Autonomous Research Agents: A Survey of AI Scientists
  and the Verification Gap*:
  https://arxiv.org/abs/2608.05179


## 10. Structural validation run history
- Run 48305849521 initially FAILED at the validator's baseline-state text
  assertion. The artifact correctly states `Baseline run: NOT_EXECUTED`;
  the validator expected a shorter wording and therefore produced a false
  negative. The unit-test step was skipped because the validator step failed.
- The validator assertion was corrected to check the exact documented state.
  The original failure is preserved as test history; no research result or
  source record was changed.
- A subsequent exact-head run is required before recording structural
  validation as PASS. This software check does not execute a baseline
  experiment or promote scientific evidence.
