<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.559985+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA Neural Junction Architecture A
Mode: SIMULATION ONLY | Policy: ADD MORE, NEVER ERASE

## Purpose
Represent every declared software connection using a neural-pathway analogy:
DENDRITE -> SYNAPSE -> AXON. This is a software architecture metaphor, not a
claim that software is alive or that biological neural tissue is being reproduced.

## Stage contract
1. DENDRITE / RECEIVE
   - Capture an input from a declared source and channel.
   - Preserve raw payload and provenance as untrusted.
   - Assign a connection ID and event ID; do not infer missing source identity.
2. SYNAPSE / GATE
   - Check source, destination, schema, sequence, integrity evidence, and permission.
   - Unknown source, missing permission, malformed payload, replay, or mismatch => HOLD.
   - No "complete characters" or automatic signal may grant real-world permission.
3. AXON / FORWARD
   - Forward only validated data to the explicitly named destination.
   - Record receipt/acknowledgement and errors; do not execute received code or commands.
   - Each connection is isolated; no implicit broadcast or cross-room leakage.

## Event contract
Every stage record carries protocol, event_id, connection_id, sequence, stage,
source, destination, channel, validation, timestamp, status, evidence_label,
permission_granted, and execution_authorized. Simulation defaults are
permission_granted=false and execution_authorized=false.

## Global rules
- USER-PROVIDED != VERIFIED; UNKNOWN SOURCE = HOLD.
- VERIFY BEFORE INTEGRATION; ADD MORE, NEVER ERASE.
- Every edge must be explicitly declared and uniquely identified.
- Retries must be idempotent; duplicate IDs and non-contiguous sequences fail validation.
- Audit logs are append-only. Corrections are new records that refer to prior records.
- SIMULATION success is not a hardware flash, live network connection, or production authorization.

## Run
`python simulator/araya_neural_junctions.py --output reports/echo/neural-junctions.jsonl`
`python -m unittest tests.test_araya_neural_junctions -v`

## Initial scope
The simulator creates three stage records per declared connection. Extend the
connection registry to enumerate every real project interface before claiming
coverage. An unlisted edge is NOT covered.
