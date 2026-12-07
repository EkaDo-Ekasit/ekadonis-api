<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.558764+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA Continuous Echo Field — A

## Purpose
Implement a time-aware, append-only event field for ARAYA. New records are retained with provenance; derived echoes reference their parent event; field metrics are computed from the ledger rather than inferred from metaphor.

## Core model
- DENDRITE / ROOT receives a source event.
- HIPPOCAMPUS stores immutable event records in JSONL.
- SYNAPSE coordinates explicit, directed node edges.
- ECHO FIELD emits bounded derived references to connected nodes.
- TIME CELL orders events by timezone-aware UTC timestamps.
- KLOTHO validates IDs, evidence labels, integrity hashes and governance flags.
- AXON remains disabled for external transmission until separately authorized.

## Event contract
Each event carries a stable event ID, source reference, node ID, event type, summary, evidence status, parent event IDs, optional echo parent, hop count, UTC timestamp, SHA-256 record hash, and explicit non-execution flags.

The hash is an integrity checksum of the serialized event record; it is not proof that the source claim is true.

## Append-only behavior
- Exact duplicate event IDs with identical content are idempotent.
- Reuse of an event ID with different content fails closed.
- Original records are never overwritten or deleted.
- Derived echoes are new records with parent lineage; they do not copy or mutate source records.
- Echo depth defaults to one hop; a hard maximum of three hops is enforced.

## Field metrics
- event_count: retained event records.
- node_count: distinct nodes in the event set and declared topology.
- declared_directed_edge_count: configured directed connections.
- echo_event_count: derived echo records.
- data_density: event count divided by node count.
- evidence_counts: counts by evidence status.
- Time range: earliest and latest UTC timestamps.

Density and connectivity are descriptive measurements, not measures of truth, intelligence, biological life, or economic value. Verification remains independent.

## Run and test
Run: python simulator/araya_continuous_echo_field.py --cycles 3 --output reports/echo/continuous-echo-field.json
Test: python -m unittest tests/test_araya_continuous_echo_field.py -v

Append a simulation batch to a local JSONL ledger:
python simulator/araya_continuous_echo_field.py --cycles 3 --ledger reports/echo/continuous-echo-ledger.jsonl --output reports/echo/continuous-echo-field.json

## Safety and scope
- SIMULATION_ONLY; not biological life, consciousness, an always-on process, or a physical field.
- No external network calls, payment activity, hardware control, or real-world writes.
- UNKNOWN or UNVERIFIED source claims remain unverified; no automatic evidence promotion.
- A SHA-256 checksum checks record integrity only, not factual correctness.
- Keep personal, credential, cardholder and payment data out of this ledger and public GitHub.
