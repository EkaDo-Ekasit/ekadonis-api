<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.572270+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA Echo Room A — GitHub Relay

Status: PUBLIC READ-ONLY DEMO INDEX / EVENT-DRIVEN REPOSITORY
Room: NEBULA-N001-GITHUB-ECHO
Branch: n001-bridge-live

## What this room is

GitHub is an additional durable Echo room: it stores versioned event records, preserves
history, and gives compatible clients a stable HTTPS read location. The current bootstrap
index is:

`https://raw.githubusercontent.com/EkaDo-Ekasit/ekadonis-api/n001-bridge-live/echo/room-index.json`

The ESP32 example polls this public JSON index over HTTPS. It does not need Bluetooth or a
local phone-to-device Wi-Fi link, but the ESP32 itself still needs an Internet route (Wi-Fi,
Ethernet, cellular modem, or another supported network interface).

## What it is not

- GitHub is not a real-time message broker or always-on connection.
- A commit does not automatically appear inside a ChatGPT conversation.
- A GitHub Actions workflow is event-driven; scheduled runs are best-effort and are not
  guaranteed to run at an exact time.
- GitHub cannot reach a device that has no network path at all.
- Public raw files are readable by anyone. Never place personal data, access tokens,
  private keys, passwords, health data, or confidential payloads in this room.

## Data path

1. An authorized producer creates a data-only Echo event.
2. A trusted integration commits an append-only event record and updates the room index.
3. A device polls the public index over HTTPS, checks sequence and SHA-256 integrity, then
   accepts the data record.
4. The device emits a local serial receipt. No command is executed.
5. For device-to-GitHub publishing, use a separate HTTPS relay service that holds a
   narrowly scoped GitHub App credential server-side. Do not embed a GitHub token in
   ESP32 firmware, a browser page, or a public repository.

## Cadence and delivery semantics

The example firmware polls every 30 seconds. This is demonstration polling, not continuous
streaming. GitHub raw-content caching and network delays mean delivery is eventual and may
be delayed. Use a dedicated broker (for example MQTT over TLS) or authenticated relay
service when low latency, bidirectional delivery, acknowledgements, or device fleets are
required.

## Append-only rules

- Preserve each event as a new file under `echo/events/` in production.
- Update `room-index.json` only as a pointer to the latest approved event.
- Never overwrite an event to change its meaning; append a correction event.
- Require authenticated producer identity and explicit permission before publishing.
- Treat SHA-256 as integrity checking, not proof of identity or a digital signature.
- All events must carry `execution_authorized: false` in this data-only prototype.

## ChatGPT / Mintra boundary

Repository commits and raw files are not automatically streamed into this chat. A connected
GitHub integration or an explicitly invoked retrieval step is needed to bring events into a
conversation. Likewise, this room cannot automatically broadcast to every API, Plugin,
search provider, or device. Each destination needs a supported adapter, credentials where
required, and its own permission gate.


## N001 Roof Leak Repair — service-system reference
- [Workflow and safety note](../research/roof-repair/N001_ROOF_LEAK_REPAIR.md)
- This is an external service-workflow documentation pointer, not an Echo biological subsystem.
