# Room routing — road / radio / taxi / traffic signal

| Room | Routed material | State |
|---|---|---|
| TIME | Event date, time, timezone | Unknown; capture time is not event time |
| MEMORY | Verbatim phrase and provenance | Preserved |
| E-LIVING | Everyday mobility context | Provisional |
| MOBILITY | Taxi-hailing process and trip state | Mention only; no dispatch |
| ROAD-SAFETY | Intersection, signal aspects, road-user conflicts | Research-only |
| RADIO-COMMUNICATION | Radio device/channel/message provenance | Mention only; details unknown |
| EVIDENCE / HOLD | Unverified facts and ambiguity | Hold |

## Update protocol

- Preserve the source phrase unchanged.
- Append each clarification with its source and observation time.
- Keep green and red indications attached to distinct signal-head/approach fields; do not infer conflict from color words alone.
- Separate taxi request, acknowledgement, assignment, arrival, and completed trip.
- Keep radio communication separate from public emergency services and live dispatch.
- No write to real-world traffic systems or mobility providers.
