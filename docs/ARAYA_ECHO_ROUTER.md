<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.559063+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA Echo Router — Multi-room topology

Status: ARCHITECTURE + IMPLEMENTED GITHUB READ INDEX
Mode: DATA-ONLY / PERMISSION-GATED / NOT AN ALWAYS-ON AGENT

## One Echo identity, multiple transport rooms

Every Echo event should preserve the same event_id, sequence, source, destination,
event_time, lineage reference, payload reference, and integrity digest while passing
through explicitly configured adapters.

| Room / route | Direction | Implemented here | Boundary |
|---|---|---|---|
| Local simulator | local ↔ local | Yes | Loopback-only, in-memory |
| Browser BLE GATT | browser ↔ compatible peripheral | Client scaffold | User selects peripheral; matching custom GATT service required |
| HTTPS gateway | browser → configured gateway | Client scaffold | HTTPS endpoint, CORS, authentication, explicit send consent |
| GitHub Echo Room | GitHub → polling client | Public read index + ESP32 poller | Eventual delivery, public data only, requires Internet |
| ESP32 serial receiver | GitHub → ESP32 | Example firmware | Prints data receipt only; does not execute |
| ChatGPT / Mintra session | conversation ↔ connected tools | Not a persistent daemon | Tool use is invoked within a conversation; GitHub commits do not auto-enter chat |
| Other APIs / Plugins | route-specific | Not globally wired | Each requires a supported connector, authorization, schema mapping, and destination policy |
| Search | source retrieval → conversation | Available when invoked | Search is generally read/retrieve, not a broadcast transport |

## Event lifecycle

`SOURCE → NORMALIZE → PERMISSION → ROUTE → RECEIVE → INTEGRITY → HOLD/ACCEPT`

1. Assign a stable event ID and monotonic sequence within its room.
2. Normalize into the ARAYA Echo envelope.
3. Check the user's permission for the specific destination and operation.
4. Route only through an adapter that is actually available and configured.
5. Receiver validates schema, source claims, sequence, and digest.
6. Unknown or unauthenticated sources remain HOLD.
7. Accepted records remain data only; no command or code execution.

## GitHub's role

GitHub is the durable, versioned room and a public HTTPS read endpoint for this prototype.
It is not the central always-on router. The ESP32 example polls the room index every 30
seconds while it has Internet access. Raw-content caching and network outages may delay
delivery. GitHub Actions may validate repository events but cannot guarantee real-time
scheduling or reach an offline device.

For secure uplink (device → room), place a relay service between the device and GitHub.
The relay holds a narrowly scoped GitHub App credential server-side, validates the event,
and appends a new record. Never put a Personal Access Token or GitHub App private key in
ESP32 firmware, public source code, a static webpage, or a public JSON event.

## What "continuous" can mean

- Continuous local processing: only while the relevant app/device process is running.
- Periodic cloud polling: repeated checks while the receiver has power and Internet.
- Event-driven GitHub validation: triggered by repository changes; not a guaranteed stream.
- Always-on global fan-out: requires an independently operated server/broker, persistent
  connections or polling clients, monitoring, credentials, retries, and delivery receipts.

This repository currently implements the second pattern as a demo poller plus the
event-driven GitHub repository history. It does not run a permanent Mintra daemon.

## Safety and privacy

- Public GitHub room contains demo-only non-sensitive text.
- No private or health data, secrets, credentials, or account identifiers.
- No auto-approval of real-world actions.
- A checksum detects accidental modification; it does not authenticate the sender.
- A received Echo never grants permission to control hardware or execute software.
- "Echo to all" is not a default permission. Every destination is independently authorized.
