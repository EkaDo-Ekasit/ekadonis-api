<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.631886+07:00; TIMEZONE=Asia/Bangkok -->
# ESP32 Echo Receiver — Setup

## What it does

The ESP32 polls the public GitHub Echo Room index over HTTPS every 30 seconds,
verifies the SHA-256 digest of the exact canonical JSON body, checks that the event is
data-only, and prints a receipt to Serial Monitor. It does not execute payloads or control
GPIO outputs.

This is a one-way GitHub → ESP32 demonstration. It is not a bidirectional broker.

## Hardware / software

- ESP32 DevKit board with Arduino framework support.
- A working Internet connection available to the ESP32. The example uses Wi-Fi.
- PlatformIO Core or PlatformIO IDE.
- ArduinoJson 7.x (declared in platformio.ini).

If the phone has no Bluetooth or local Wi-Fi, it may still use the cloud route through its
mobile-data connection when the relevant application has Internet access. The ESP32 also
needs its own Internet route; it does not inherit the phone's connection automatically.

## Local configuration

1. Copy `secrets.example.h` to a local file named `secrets.h`.
2. Enter the Wi-Fi SSID and password in that local file only.
3. Obtain the current trusted CA certificate chain for
   `raw.githubusercontent.com` from a trusted certificate source and set its PEM in
   `ROOT_CA_PEM` in the sketch.
4. Never use `setInsecure()`; certificate verification must remain enabled.
5. Build with `pio run` from this folder and flash only to your own test board.
6. Open Serial Monitor at 115200 baud.

The committed example uses placeholder network credentials and a placeholder CA string.
It is safe to build but will not connect successfully until configured locally. Do not
commit `secrets.h` or private certificates/keys.

## Current limitations

- Polling interval: 30 seconds; GitHub/raw-content caching can add delay.
- Sequence state is RAM-only, so reboot may replay the latest event.
- The demo room index exposes its contents publicly; publish only non-sensitive test data.
- No device-to-GitHub writes. For uplink, use a separate HTTPS relay service holding a
  narrowly scoped GitHub App credential server-side.
- No Bluetooth, speaker, flashlight, or actuator support in this sketch.
- No network means no cloud Echo. Use a local store-and-forward queue in a future offline
  adapter if offline operation is required.
