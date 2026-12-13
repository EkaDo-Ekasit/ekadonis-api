# Safety and state model — simulation only

## Signal observation states

`UNKNOWN` → observation recorded → `COLOR_OBSERVED`

Required context before any movement state can be evaluated:
- jurisdiction and applicable rules,
- signal head identity,
- approach and lane,
- intended movement,
- pedestrian/cyclist phase and crossing occupancy,
- observation timestamp and confidence.

A color by itself is not an authorization token. A green aspect for one approach may coexist with red for a conflicting approach. This note has no approach/head mapping, so no movement can be derived.

## Taxi-hail states

`UNKNOWN` → `REQUESTED` → `ACKNOWLEDGED` → `ASSIGNED` → `ARRIVED` → `TRIP_STARTED` → `COMPLETED`

No transition is assumed from the source note. “เรียกแท็กซี่” is stored as a mention of a hail/request, not proof that a taxi accepted or arrived.

## Radio states

`UNKNOWN` → `MESSAGE_RECORDED` → `SOURCE_VERIFIED`

No frequency, channel, call sign, dispatch identity, message content, or transmission is supplied. Do not transmit or simulate an emergency call as if real.

## Safety boundaries

- Never instruct a driver to proceed based on this record.
- Never operate traffic lights, vehicles, radios, taxi dispatch, or emergency services.
- If a real hazard or emergency is occurring, use local emergency channels and follow on-scene authorities; this archive is not an emergency service.
- Treat all unprovided details as null and append future evidence without erasing this intake.
