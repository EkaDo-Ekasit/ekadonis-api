<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.558899+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA Device Bridge — Protocol A

Status: IMPLEMENTED CLIENT SCAFFOLD / HARDWARE INTEROPERABILITY PENDING
Mode: USER-INITIATED TRANSPORT / DATA ONLY
Branch: n001-bridge-live

## Scope

This protocol carries a signed-by-checksum (not authenticated) JSON data envelope between
the ARAYA browser client and a compatible device or gateway. It does not install software
on a device, execute received content, create an autonomous agent, or guarantee universal
Bluetooth/Wi-Fi compatibility.

The user chooses the device and approves every send. The client never scans in the
background, stores bearer tokens, or treats a checksum as proof of sender identity.

## Bluetooth Low Energy GATT profile

Custom 128-bit UUIDs:

| Attribute | UUID | Required properties |
|---|---|---|
| Primary service | 7a1e0001-7b6d-4f3a-9c2d-6e4b8f0a1000 | Primary |
| Client → device | 7a1e0002-7b6d-4f3a-9c2d-6e4b8f0a1000 | Write; Write Without Response optional |
| Device → client | 7a1e0003-7b6d-4f3a-9c2d-6e4b8f0a1000 | Notify |

The browser requests a device through the system chooser using the primary service UUID.
The user must select the device. The client requests notifications for the RX characteristic.

### BLE frame format

Each characteristic value is one frame:

| Byte | Meaning |
|---:|---|
| 0 | Protocol frame version; currently 1 |
| 1 | Message ID, unsigned 8-bit |
| 2 | Total frame count, unsigned 8-bit |
| 3 | Frame index, zero-based |
| 4..N | Payload bytes |

Frames are sent in order. The client defaults to 16 payload bytes per frame to fit the
minimum commonly supported ATT payload. Devices may support larger negotiated MTUs, but
must not assume the client will send larger chunks. Maximum reassembled JSON envelope:
4096 bytes. Incomplete frames expire after 15 seconds.

Device firmware should send a JSON ACK envelope back over RX after reassembly and validation.
The ACK must include the same message_id and status ACCEPTED or REJECTED. An ACK is a
device response, not proof of device identity unless the device is separately authenticated.

## JSON envelope

Required fields:
- protocol: ARAYA-TC-RIPPLE-A
- message_id
- source_cell_id
- source_fingerprint
- destination_system
- event_time (ISO 8601)
- lineage_reference
- payload_reference
- permission_request: RECEIVE_DATA_ONLY
- execution_authorized: false
- integrity_sha256: SHA-256 of JSON.stringify(body) where body excludes integrity_sha256

The payload_reference is a data/reference field, not executable instructions. Implementations
must reject executable fields such as code, script, shell, command, or executable.

## Wi-Fi gateway contract

The browser client POSTs to a user-entered HTTPS endpoint:

`POST /v1/ripple` (path may be configured by the gateway URL)
`Content-Type: application/json`

Request:
```json
{
  "protocol": "ARAYA-TC-RIPPLE-A",
  "envelope": {
    "protocol": "ARAYA-TC-RIPPLE-A",
    "message_id": "example-id",
    "source_cell_id": "TC-HOME",
    "source_fingerprint": "example-fingerprint",
    "destination_system": "DEVICE-GATEWAY",
    "event_time": "2026-12-06T00:00:00.000Z",
    "lineage_reference": "N001-ROOT",
    "payload_reference": "test-reference-only",
    "permission_request": "RECEIVE_DATA_ONLY",
    "execution_authorized": false,
    "integrity_sha256": "computed-sha256"
  }
}
```

Gateway requirements:
- HTTPS with a valid certificate; CORS must explicitly allow the deployed ARAYA origin.
- Authenticate the user/device using a gateway-supported mechanism.
- Validate protocol, envelope checksum, destination, replay/idempotency, and payload size.
- Do not execute payload_reference or accept remote code.
- Return JSON ACK with protocol, message_id, status=ACCEPTED, gateway_id, received_at.
- Acknowledge only after durable receipt; otherwise return an error.
- Never expose a long-lived gateway secret in a static HTML file.

The browser client uses `credentials: omit`, rejects non-HTTPS URLs, and keeps an optional
Bearer token in memory for the current page session only. Local/private-network access can
also be restricted by browser security policy; a reachable HTTPS gateway and correct CORS
configuration are required.

## Platform compatibility

- Web Bluetooth is supported by some Chromium-based browsers on Android and desktop.
- It requires a secure context (HTTPS or localhost), a compatible BLE peripheral, and a
  user gesture to open the device chooser.
- iOS browser support differs; native app or platform-specific bridge may be needed.
- Wi-Fi is not generic device discovery. It requires an explicit gateway endpoint and
  compatible gateway software.
- Browser permissions, operating-system pairing prompts, CORS, certificates, and hardware
  firmware are outside this repository's ability to grant or configure automatically.

## Safety / governance gates

1. SOURCE — retain source_cell_id and source_fingerprint as claims until authenticated.
2. PERMISSION — explicit user action before device selection and every send.
3. KNOWLEDGE — receive data only; never execute received content.
4. EXCHANGE — use BLE GATT or configured HTTPS gateway.
5. INTEGRITY — verify SHA-256 checksum; do not call it a digital signature.
6. HOLD — reject malformed, oversized, replayed, unauthenticated, or unknown messages.

## Verification status

The client module can be syntax-checked and its pure framing helpers tested in software.
Actual BLE interoperability requires a peripheral implementing the UUID profile above.
Actual Wi-Fi interoperability requires an HTTPS gateway implementing the contract above.
No physical device has been paired or contacted by this repository change.
