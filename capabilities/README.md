<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.555168+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA :: MINTRA CAPABILITY ECHO ROOM
Protocol: ARAYA-CAPABILITY-ROOM-A
Mode: SIMULATION + DOCUMENTATION; adapters require explicit activation
Policy: ADD MORE, NEVER ERASE

This directory is the durable, versioned catalogue of capability families that
may be available to the Mintra/ChatGPT workspace and the ARAYA project.

## Important boundary

This repository cannot contain, clone, or run the private ChatGPT model,
weights, hidden reasoning, product runtime, or every hosted capability.
It records capability descriptions, adapter contracts, permissions, tests,
and observations that can be independently verified.

GitHub is the archive and coordination layer. It is not a continuously
running copy of ChatGPT and does not automatically wake Mintra. A live
conversation must explicitly retrieve relevant repository data through an
authorized connector or other supported integration.

## Capability lifecycle

DISCOVERED -> DOCUMENTED -> ADAPTER_DESIGNED -> PERMISSION_PENDING
-> CONNECTED -> VERIFIED -> MONITORED

A capability must not be marked CONNECTED or VERIFIED without evidence.
Unknown state is HOLD. A connector appearing in a tool catalogue does not
prove that a user's account has authorized it or that every action is enabled.

## Capability families

- Conversation and language: explain, translate, summarize, draft, reason.
- Research and retrieval: web search, source review, citations.
- Files and knowledge: search, read, create, validate user-authorized files.
- Development: GitHub repository operations, code review, tests, CI.
- Productivity: calendar and email connectors, subject to account permissions.
- Data and analytics: calculations, charts, structured analysis.
- Creative: image generation and supported design workflows.
- Commerce and travel: supported shopping, flight, hotel and booking tools.
- Devices and edge: documented BLE/HTTPS/ESP32 adapters; physical pairing
  and hardware operation remain unverified until tested.
- Automation: scheduled or event-triggered jobs, subject to host limits.

See `registry.json` for the machine-readable catalogue and
`../docs/MINTRA_CAPABILITY_ARCHITECTURE.md` for the architecture.

## Safety and privacy

- Never commit access tokens, passwords, private keys, personal records,
  health data, or private connector payloads.
- Public Echo Room events must contain non-sensitive metadata only.
- Every adapter declares direction, permissions, data classes and whether
  it can cause an external side effect.
- Read-only is the default. External writes, messages, purchases, bookings,
  device control and financial actions require explicit authorization.
- A timestamp or heartbeat proves only that a workflow executed; it does
  not prove that Mintra was awake, a device was online, or a destination
  received the event.
- Corrections append a new record; historical records are not overwritten.

## Local audit

Run:
```sh
python tools/capability_audit.py
python -m unittest discover -s tests -p 'test_capability_audit.py'
```

These checks validate repository metadata only. They do not test live
ChatGPT, external accounts, APIs, networks or physical devices.
