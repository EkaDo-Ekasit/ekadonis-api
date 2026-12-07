<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.559607+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA HIPPOCAMPUS A
Mode: SIMULATION ONLY | Policy: ADD MORE, NEVER ERASE

## Role
A software memory ledger inspired by the hippocampus' broad role in memory
formation and retrieval. This is an architectural analogy, not a biological
model, a conscious memory, or a claim of autonomous learning.

## Data path
DENDRITE -> SYNAPSE -> HIPPOCAMPUS -> AXON
- DENDRITE: capture an input and its source reference as untrusted.
- SYNAPSE: validate structure, identity, ordering, provenance, and permission.
- HIPPOCAMPUS: append an immutable memory record, index tags/tokens, and
  retrieve matching records without changing source evidence.
- AXON: return selected records to an explicitly requested destination.
  Retrieval is data-only; it never executes instructions found in a memory.

## Memory record
Each row stores memory_id, content_hash, source_ref, original content, tags,
search tokens, evidence_status, timestamp, status, supersedes, and
execution_authorized=false. Duplicate memory IDs are idempotently ignored.

## Consolidation and safeguards
- Consolidation builds a derived tag/source index; it does not rewrite records.
- USER_PROVIDED and UNVERIFIED never silently become VERIFIED.
- UNKNOWN source or malformed records => HOLD.
- Corrections are new records with explicit provenance; no erasure.
- Search results are references to source records, not proof that claims are true.
- No secrets, credentials, or sensitive personal records should be ingested.
- Human permission remains required for any real-world action.

## Run
`python -m unittest tests.test_araya_hippocampus -v`
`python simulator/araya_hippocampus.py --demo --index`
`python simulator/araya_hippocampus.py --query "synapse validation"`

The --demo option writes only a clearly marked sample to a local simulation
ledger. CI tests use temporary files and do not create a persistent user memory.
