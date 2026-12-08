# N001 Noble Gas — Fuzz, Mutation & Randomized Property Validation

**Mode:** SIMULATION_ONLY  
**Dataset:** SYNTHETIC_ONLY  
**Version:** NO_VERSION  
**Policy:** ADD_MORE_NEVER_ERASE  
**Branch:** n001-bridge-live  
**Status:** CODE_AND_CI_WIRING_ADDED; EXECUTION_PENDING

## Scope

This layer supplements the existing false-positive/false-negative, boundary and six-room HOLD tests. It explores inputs and implementation faults that were not enumerated as individual examples. It does not validate a physical noble-gas process, instrument, reference material, biological mechanism or clinical outcome.

## Test layers

1. **Coverage-guided fuzzing — Atheris**
   - Target: `n001_noble_gas_fuzz_target.py`
   - Input: arbitrary byte strings, JSON payloads and malformed records.
   - Seed corpus: `fuzz_corpus/` contains four synthetic seeds covering isotope interference, calibration drift, inventory residual and recovery residual.
   - Invalid UTF-8 and invalid JSON are expected rejects; unexpected exceptions or malformed guard outputs are findings.
   - CI budget: 5,000 fuzz iterations, maximum input length 4,096 bytes.

2. **Mutation testing — explicit seeded mutants**
   - Runner: `n001_noble_gas_mutation_runner.py`
   - Mutants: boundary comparator `>` to `>=`; disable isotope-interference branch; invert HOLD receipt promotion flag.
   - Expected: all three mutants killed by focused invariant oracles.
   - Reported mutation score is scoped only to these three seeded mutants; it is not a whole-codebase mutation score.

3. **Randomized property-based testing — Hypothesis**
   - Tests generate balanced inventory tuples and arbitrary destination-room lists.
   - Invariants: balanced inventory does not create a residual; HOLD receipts remain quarantined and non-promotable; release gate returns only HOLD or REVIEW_READY, never ACCEPTED.
   - Deterministic Hypothesis settings are used in CI; counterexamples are minimized by Hypothesis.

4. **Seeded deterministic fuzz regression**
   - 1,500 randomized structured records and 1,000 arbitrary byte strings.
   - Seed values are fixed for reproducibility; this is regression coverage, not a substitute for longer fuzz campaigns.

## CI

Workflow: `.github/workflows/n001-noble-gas-unified.yml`

- Installs Hypothesis and Atheris in the ephemeral CI runner.
- Runs all Noble Gas unit/property/fuzz regression tests.
- Executes the seeded mutation gate.
- Executes the bounded Atheris fuzz campaign.
- Existing upstream validation test command remains in place.

## HOLD and room propagation

The six room `crosslinks.json` files receive append-only metadata references to this suite. Crosslinks document shared validation scope; they do not mean distributed execution, external room activation, or automatic evidence promotion.

## Interpretation limits

- Randomized testing samples the declared input domain; it cannot prove correctness for all possible inputs.
- Atheris results are bounded by the CI run budget and target coverage.
- Three killed mutants demonstrate that these focused oracles detect those exact seeded changes only.
- A clean run means the configured synthetic software tests passed, not that real-world noble-gas measurements are valid.
- Unknown provenance, incomplete permissions, unreviewed evidence and failed integrity checks remain HOLD.
