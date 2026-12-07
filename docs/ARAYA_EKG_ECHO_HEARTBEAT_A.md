<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.559354+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA EKG Echo Heartbeat Protocol A

Status: DESIGN + DATA-ONLY PROTOCOL / NOT A LIVE BIOLOGICAL OR DEVICE SIGNAL
Mode: SIMULATION ONLY until independently verified
Policy: ADD MORE, NEVER ERASE
Target branch: n001-bridge-live

## Purpose

Give every registered node in every configured room its own EKG-inspired event rhythm.
P-Q-R-S-T are symbolic event phases, not a medical ECG trace and not evidence of a
human heartbeat. The protocol records software lifecycle observations only.

## Identity and isolation

Every heartbeat record MUST identify:
- node_id: stable identity of the emitting node
- room_id: one explicit destination room
- cycle_id: unique identifier for this P-Q-R-S-T cycle
- sequence: monotonic sequence within the node + room pair
- event_time_utc: timestamp supplied by the emitting runtime
- phase: P, Q, R, S, or T
- status: observed, simulated, missed, held, or unknown

A node has a separate sequence for each room. Never copy a node's pulse into another
node's identity. A multi-room broadcast is represented as separate destination records,
each with its own room_id and permission decision.

## Symbolic phase map

| Phase | Software meaning | Required evidence |
|---|---|---|
| P | Pulse begins / input observed | timestamp + source |
| Q | Validation and transition check | schema + permission result |
| R | Main event / processing checkpoint | event reference; no claim beyond observed work |
| S | State recorded / result classified | result + integrity digest |
| T | Cycle closed / next cycle eligible | close timestamp + sequence |

ECHO is the append-only event envelope created after T. It does not itself start a new
cycle or grant permission.

## Event flow

SOURCE -> P -> Q -> R -> S -> T -> ECHO -> next cycle

Missing phase, out-of-order phase, duplicate sequence, unknown source, invalid digest,
or missing permission MUST be marked HOLD. Do not interpolate a missing heartbeat as
if it had occurred. A timeout is a monitoring observation, not proof that a node died.

## Node and room registry

The registry is authoritative for configured identities only. A node not present in the
registry is UNKNOWN_SOURCE and remains HOLD. Room membership is explicit; no implicit
global broadcast. Initial rollout is protocol/template only until each node-room pair
has a tested adapter and permission.

## EKG-inspired display

A display may draw a stylized P-Q-R-S-T waveform for each node-room pair. The plotted
points must be derived from recorded phase timestamps and status. Do not fabricate
clinical units (mV, bpm, PR/QRS/QT intervals) or label the plot as a medical ECG.
If a phase is absent, show a gap/unknown marker rather than synthesizing it.

## Security and governance

- execution_authorized defaults to false.
- Heartbeat events are telemetry metadata, never executable commands.
- Each room destination requires its own permission.
- Public GitHub data must contain no personal data, health data, secrets, tokens,
  private messages, or sensitive identifiers.
- SHA-256 supports integrity checking; it does not authenticate the emitter.
- Use authenticated transport and signed identity claims before treating a node as trusted.
- No real-world action is auto-approved by a complete P-Q-R-S-T cycle.

## Rollout stages

1. Protocol and JSON schema: documentation only.
2. Simulator: generate deterministic test cycles for fake node IDs and room IDs.
3. Receiver: validate identity, phase order, sequence, timestamp, digest, and permission.
4. Dashboard: plot each node-room pair separately; expose missing/held states.
5. Real adapter: only after explicit destination permission, credentials, tests, and
   end-to-end verification.

## Current scope

This commit defines the protocol and schema only. It does not register every real node,
connect every room, start a continuous service, or prove that any device is online.
GitHub remains a versioned archive, not a permanent message broker. The existing
scheduled heartbeat workflow remains subject to its documented default-branch activation
boundary; do not merge to main without explicit owner approval.
