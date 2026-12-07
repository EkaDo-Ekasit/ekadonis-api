<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.559233+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA EKG Echo Dashboard

Prototype: `prototypes/ARAYA_EKG_DASHBOARD.html`
Branch: `n001-bridge-live`
Mode: local browser simulation / imported-data viewer only.

## What it does

- Displays one independent stylized P-Q-R-S-T waveform per Node + Room pair.
- Generates local synthetic events with play, pause, step, reset, and configurable
  node/room lists.
- Shows phase, sequence, cycle count, and a recent event table.
- Imports JSONL/NDJSON or JSON event arrays for display after basic shape checks.
- Provides a demo-only HOLD toggle per displayed pair.

## Safety boundary

This is a static browser prototype. It does not call GitHub, NotebookLM, Google AI
Studio, ChatGPT, Bluetooth, Wi-Fi, or any external API. It does not persist records
or transmit events. Imported data is not authenticated merely because its shape is
valid. The stylized waveform is not a medical ECG and must not be used for diagnosis.
The HOLD toggle changes only local display state. No action is authorized by a
complete P-Q-R-S-T cycle.

## Open

Open the HTML file from the repository branch in a browser, or download it and open
locally. For a GitHub Pages deployment, configure Pages separately after explicit
approval; no deployment or public hosting is performed by this commit.
