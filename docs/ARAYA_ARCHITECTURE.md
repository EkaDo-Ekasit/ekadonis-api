<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.558063+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA — AUTO ECHO / TIME CELL Architecture

**Record class:** user-derived design synthesis  
**Mode:** DESIGN + SIMULATION ONLY  
**State:** prototype specification; no live device or network integration is claimed.

## 1. Intent

ARAYA is a local-first temporal information system. It receives explicitly supplied events, classifies their source and permission, tracks lineage and time, computes a repeatable echo representation, and packages data for controlled exchange with another compatible system.

The terms *cell*, *growth*, *parent*, *lineage*, *membrane*, *nucleus*, *ripple*, and *echo* are information-architecture metaphors. They do not imply biological life, autonomous consciousness, reproduction, or a physical process.

## 2. Functional layers

1. **TC-HOME** — local registry root and operator-facing control surface.
2. **TC-SENSOR** — future adapter boundary for authorized observations; currently manual/test input only.
3. **TC-MINER** — future analysis boundary; currently deterministic local calculations only.
4. **TIME CELL** — event record with cell ID, source, parent, generation, timestamp, and integrity reference.
5. **AUTO ECHO** — deterministic transformation of a supplied event into a normalized echo record.
6. **RIPPLE ENVELOPE** — portable JSON message with source claims, destination, lineage, permission request, and integrity digest.
7. **PLATFORM ADAPTER** — future plug-in/API/Bluetooth/Wi-Fi bridge. No adapter is active in this repository.

## 3. Six gates

`SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD`

- **SOURCE:** retain exact source identity and provenance.
- **PERMISSION:** require explicit authorization for the requested operation.
- **KNOWLEDGE:** classify content and evidence status.
- **EXCHANGE:** package only the approved payload; sending is a separate operation.
- **INTEGRITY:** verify canonical serialization and SHA-256 digest.
- **HOLD:** stop when source, permission, destination, or evidence is unknown or conflicting.

A valid checksum proves only that the received bytes match the digest. It does not authenticate the sender or prove that the source claim is true.

## 4. Temporal coordinates

The user's `x y z t = 4D` notation is represented as four explicit fields:

- `x`, `y`, `z`: optional numeric simulation coordinates.
- `t`: event timestamp (UTC ISO-8601 text).

Coordinates are descriptive simulation metadata. They are not GPS or sensor readings unless an authorized real sensor adapter later supplies evidence and consent.

## 5. Echo and ripple behavior

An echo is a deterministic record derived from an input event and its source reference. Reprocessing the same canonical event should yield the same content digest. A ripple is an envelope prepared for transfer; creating it does not send it.

Receiver sequence:

1. Parse envelope.
2. Check required fields and protocol identifier.
3. Recompute digest over the body excluding the digest field.
4. Mark source identity as **UNAUTHENTICATED** unless a separate trusted identity mechanism exists.
5. Require a local human approval for the requested local registry action.
6. Create a local instance record only.
7. Never execute code or install a process from an envelope.

## 6. Reboot and reconnect

- **RE-BOOT:** reload the local registry from a user-controlled backup in a future persistence layer; verify integrity before accepting it.
- **RE-CONNECT:** request a new connection through a named, supported adapter; re-check permissions and endpoint identity.
- No background retry loop, auto-pairing, silent reconnect, or automatic approval is implemented.
- Loss of connectivity does not authorize bypassing a gate.

## 7. Device and platform adapters (future work)

Potential adapter categories, not active integrations:

- Bluetooth Low Energy (BLE) discovery/pairing with explicit OS permission.
- Wi-Fi local-network transport with explicit destination selection.
- HTTP API connector with documented endpoint, authentication, TLS, and rate limits.
- ChatGPT plug-in/connector integration only where the platform exposes a supported interface.
- Printer-like workflow: phone selects a discovered device, reviews the payload, then explicitly sends it.

A powered device does not necessarily expose a speaker, flashlight, controllable radio, or an open application endpoint. The system must not assume hardware capabilities from the presence of electrical power. Speaker/light feedback requires a documented, authorized device API.

## 8. Safety and privacy

- No scanning or connecting to nearby devices in the current code.
- No microphone, speaker, flashlight, camera, location, or patient/genetic data collection.
- No automatic financial, blockchain, or account transactions.
- No remote code execution or arbitrary plug-in installation.
- Do not use checksums as authentication.
- Local hash chains are tamper-evident only within the limits of their storage; they are not immutable or signed.
- Do not include credentials, tokens, personal secrets, or third-party private data in canon exports.

## 9. Simulation data model

The current Python prototype models:

- `TimeCell`: cell identity and parent lineage.
- `Observation`: source-labelled event and optional 4D coordinates.
- `EchoRecord`: deterministic event digest and temporal metadata.
- `RippleEnvelope`: portable, unsigned message with `execution_authorized=false`.
- `AppendOnlyLedger`: chained event digests for local integrity checking.

No database or network is opened by the simulator.
