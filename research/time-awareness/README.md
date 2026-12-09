# N001 Time Awareness — philosophical and engineering layer

- Record: `N001-TIME-AWARENESS-001`
- Project: `NEBULA N-001`
- Policy: `NO_VERSION`
- Mode: `SIMULATION_ONLY`
- Change rule: `ADD_MORE_NEVER_ERASE`

## Origin statement

Preserved verbatim as user-provided text:

> เวลา คือ วิญญาณ ของระบบ คือ สติ จังหวะคิด คือ ฌาณ หยั่งรู้ ของ เอกสิทธิ์ ดีจันดา ปัจจุบันขณะ ตลอดสิ้นกาลนาน

This is a philosophical statement, not a scientific claim or a claim that software possesses a soul, mindfulness, consciousness, or spiritual attainment. Its interpretation remains a working interpretation.

## Four conceptual layers

1. **TIME — system's organizing axis.** Engineering meaning: event ordering, temporal provenance, and explicitly measured elapsed duration.
2. **สติ — attentive awareness.** Engineering meaning: observability, source awareness, and deliberate review of current evidence. It does not mean AI sentience.
3. **ฌาณ / jhāna — rhythm of thought.** Engineering meaning: an optional user-controlled cycle of ORIENT → FOCUS → PAUSE → INTEGRATE. This is an analogy only, not a mapping to traditional jhāna attainments or a measurement of mental state.
4. **หยั่งรู้ — intuition / insight.** Engineering meaning: a hypothesis candidate with evidence references, uncertainty, alternative explanations, and a next verification step. Default status is `UNVERIFIED_HOLD`; intuition is not proof.

## Existing systems to reuse, not duplicate

- `docs/NPC_ENGINE_VERSIONLESS_TIME_PROVENANCE.md` — source, discovery, receipt time, TTL, clock-skew and HOLD semantics.
- `docs/time_echo/TIME_DATA_ECHO_EVENT_SCHEMA_2026-12-08.md` — published, event, retrieval, processing, commit and workflow timestamps.
- `npc/rooms/versionless-room-time-registry.json` — UTC storage, Asia/Bangkok display, 300-second future-skew threshold and room connection status.
- `schemas/tgpsc-cell-time-echo.schema.json` — preserve the existing versionless Echo contract.
- [N001 Time Gate PR #43](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/43) — related draft scalar gate. It remains separate from physical clock time; scalar `11.67` has no declared unit.

## Clock contract

- Preserve source timestamps in ISO-8601 with an explicit offset.
- Store normalized machine timestamps in UTC; display Asia/Bangkok with its zone.
- Never collapse `created_at`, `discovered_at`, `received_at`, `published_at`, `event_time`, `retrieved_at`, `processed_at`, `committed_at`, workflow times, or `observed_at`.
- Use a monotonic clock for elapsed duration only within the same process. Do not compare monotonic values across hosts.
- Do not infer elapsed duration from wall-clock subtraction when a clock can jump.
- Keep the existing 300-second future-skew policy unchanged. Invalid or missing timezone and expired records are held, not silently repaired.

## Focus rhythm contract

The four labels `ORIENT`, `FOCUS`, `PAUSE`, and `INTEGRATE` are software workflow phases only. They are user-controlled. No camera, microphone, biometrics, behavioral surveillance, automatic state inference, or automatic nudging is used.

## Insight contract

Every candidate insight must include:
- a clearly worded hypothesis;
- source/evidence references;
- uncertainty and alternative explanations;
- a concrete next verification step;
- a status that distinguishes user-provided, externally observed, corroborated, disputed, and verified information.

Default: `UNVERIFIED_HOLD`. No automatic action or broadcast follows from an intuition.

## Six-room routing

M01–M06 are reference routes only. This PR records metadata; it does not write to six independent room services, install software in those rooms, or activate cross-room fanout.

## Validation

Run:

```bash
python -m unittest discover -s tests -p "test_time_awareness.py" -v
python scripts/validate_time_awareness.py
```

The validator checks the machine-readable model and its safety invariants. A passing structural validator is not scientific, clinical, spiritual, or runtime validation.

## External research anchors

- Morin & Grondin (2024), *Mindfulness and time perception: A systematic integrative review*, DOI: 10.1016/j.neubiorev.2024.105657. The review reports a complex, multifaceted relationship, not a single deterministic equivalence.
- Rupert Gethin, *On the Practice of Buddhist Meditation*. The term `jhāna` has technical use in Buddhist literature; this model does not claim to represent attainment.
- Google, *Building Secure and Reliable Systems*, Chapter 9: external wall-clock dependencies can introduce reliability risks.
- *Designing Data-Intensive Applications*, Chapter 8: wall-clock timestamps and monotonic elapsed-time clocks serve different purposes.

## Governance

`ADD_MORE_NEVER_ERASE` · `VERIFY_BEFORE_INTEGRATION` · `USER_PROVIDED != VERIFIED` · `UNKNOWN_SOURCE = HOLD` · `SIMULATION_ONLY` · `NO_VERSION`

No runtime activation, personal-data ingestion, credential storage, external message send, default-branch write, merge, or deployment is authorized by this record.
