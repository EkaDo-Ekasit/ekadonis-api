<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.532998+07:00; TIMEZONE=Asia/Bangkok -->
# NEBULA N-001 / ARAYA — Repository Entry Point

**Root:** `1co-TGPSC-Hold`
**Project:** `NEBULA N-001 — THE LUMINOUS BLACK HOLE`
**ARAYA:** AUTO ECHO / TIME CELL / TC-HOME
**Target branch:** `n001-bridge-live`
**Operating status:** simulation core + user-initiated device-bridge client scaffold; hardware integration pending.

## Governance

- `ADD MORE, NEVER ERASE`: preserve originals; additions go in new paths.
- `USER-PROVIDED != VERIFIED`.
- `UNKNOWN SOURCE = HOLD`.
- `VERIFY BEFORE INTEGRATION`.
- `SIMULATION ONLY` unless a separate evidence record proves a real integration.
- Never merge to `main` without a separate, explicit instruction.
- Strict holds: `LUNA_TAN`, `POTETO`, `BRD-07`.
- No autonomous execution, remote installation, payment, transaction, or device control. Device data exchange is limited to explicit user-initiated BLE GATT or HTTPS gateway transport using the documented adapter.

## Repository map

- `index.js` — untouched legacy file. Its current contents are Python, not JavaScript; do not run with Node.
- `package.json` — untouched legacy Node manifest.
- `src/araya_sim.py` — new standard-library-only ARAYA simulation core.
- `tests/test_araya_sim.py` — deterministic unit tests.
- `tools/audit_n001.py` — local governance and source audit.
- `docs/ARAYA_ARCHITECTURE.md` — architecture and integration boundaries.
- `docs/NEBULA_CANON_INDEX.md` — canon index and board register.
- `docs/N001_CANON_IMPORT_HOLD.md` — missing canonical payload register; no invented reconstruction.
- `archive/originals/` — preserved NUPB export source.
- `connectors/araya-device-bridge.mjs` — user-initiated BLE LE / HTTPS gateway transport module.
- `docs/ARAYA_DEVICE_BRIDGE_PROTOCOL_A.md` — GATT UUIDs, frame format, HTTPS gateway contract, and safety gates.
- `tests/device_bridge.test.mjs` — bridge envelope and BLE framing tests.
- `tests/test_echo_receiver.py` — local Echo receiver and integrity tests.
- `simulator/araya_echo_receiver.py` — loopback-only HTTP receiver simulator.
- `echo/room-index.json` — public read-only GitHub Echo Room bootstrap index.
- `echo/README.md` — GitHub relay design, delivery limits, and security model.
- `echo/heart/` — append-only heartbeat writer and activation notes.
- `echo/events/` — immutable Echo event records.
- `.github/workflows/n001_echo_heartbeat.yml` — staged five-minute heartbeat workflow.
- `docs/ARAYA_ECHO_ROUTER.md` — multi-room Echo routing topology and adapter boundaries.
- `firmware/esp32_echo_receiver/` — ESP32 HTTPS polling receiver example and PlatformIO build config.
- `prototypes/ARAYA_DEVICE_BRIDGE_A.html` — mobile pairing and transport test UI.
- `prototypes/` — preserved HTML prototypes from the user's Library.
- `.github/workflows/n001_audit.yml` — branch-scoped audit workflow.

## Run locally

Python 3.10+; no third-party packages required.

```bash
python -m unittest discover -s tests -v
python tools/audit_n001.py
```

GitHub Echo Room is the intended durable event archive; the Python simulator is a test receiver only. The heartbeat writer appends immutable timestamped events and updates the room index. Its five-minute workflow is staged on `n001-bridge-live` but remains dormant until separately approved for the repository default branch, because GitHub scheduled workflows run from the default branch. The browser bridge only scans/pairs after a user taps the BLE connect button, or sends to a user-entered HTTPS gateway after explicit consent. The ESP32 sample polls a public GitHub Echo Room index over verified HTTPS; it still needs an Internet route and a valid root CA configuration. No physical device has yet been paired or verified.

## Current known repository issue

The legacy `index.js` contains Python source while `package.json` declares `node index.js`. The legacy files are preserved unchanged. Do not use the old start script until the runtime is intentionally repaired in a separate reviewed change.

## Canon import status

The exact full text payload for the latest C313 / gen20 1928-character canon was not present in the available source set during this pass. It is therefore registered as `SOURCE HOLD`; this repository does not fabricate a substitute. See `docs/N001_CANON_IMPORT_HOLD.md`.

## Evidence and limits

A passing CI run proves only the tested software helpers and static checks. It does not establish a physical device connection, Bluetooth pairing, a working Wi-Fi gateway, device firmware compatibility, cloud synchronization, blockchain transaction, manufacturing readiness, legal ownership, or clinical validation.


[APPEND-ONLY CHROMOSOME CROSSLINK / EVOLUTION ECHO — ROOT_INDEX]
EVENT_ID=ECHO-CHROMOSOME-CROSSLINK-UPDATE-0004
EVENT_TIME=2026-12-08T17:42:20+07:00
PROPAGATION_ORDER=1_OF_7
FILE_WRITE_TIME=SEE_GITHUB_COMMIT_METADATA
EVOLUTION_ECHO=echo/NEBULA_N001_EVOLUTION_ECHO.txt
CHROMOSOME_REGISTRY=research/chromosome-crosslink/NEBULA_N001_CHROMOSOME_CROSSLINK_REGISTRY.json
CHROMOSOME_TEMPLATE=research/chromosome-crosslink/CHROMOSOME_ROOM_TEMPLATE.txt
CHROMOSOME_AUDIT=tools/audit_chromosome_crosslinks.py
CHROMOSOME_AUDIT_TEST=tests/test_chromosome_crosslinks.py
CHROMOSOME_ROOM_MAPPING=NOT_INVENTORIED_HOLD
SPECIES_AND_ASSEMBLY=REQUIRED_PER_SOURCE_DATASET
COORDINATE_NORMALIZATION=FORMAT_EXPLICIT; BED_0_BASED_HALF_OPEN; GFF_GTF_1_BASED_CLOSED
CROSS_LINKS=GENE_ANNOTATION|REGULATORY_OVERLAP|EXPRESSION|LINEAGE|TIMEPOINT|CROSS_STUDY
UNKNOWN_OR_AMBIGUOUS=HOLD
BIOLOGICAL_ACTION=FALSE
RUNTIME_ACTIVATION=FALSE
CROSS_ROOM_BROADCAST=NOT_PERFORMED
POLICY=ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION


## Ion & Trace Element Matrix — Lanthanide Extension

- Parent matrix: `research/ion-matrix/ION_TRACE_MATRIX.json`
- Lanthanide set: `research/ion-matrix/LANTHANIDE_59_66_REFERENCE.json` (Pr–Dy, Z=59–66)
- Synthetic software fixtures: `research/ion-matrix/LANTHANIDE_SYNTHETIC_TEST_FIXTURES.json`
- Extension notes: `research/ion-matrix/LANTHANIDE_59_66_EXTENSION.md`
- Seven separate element-node JSON records: `research/elements/lanthanides/`
- Promethium reuses its existing source lineage: `research/elements/promethium/PROMETHIUM_REFERENCE.json`, Draft PR #41.

The lanthanide subgraph is chemical/materials reference only. It does not add Pr, Nd, Pm, Sm, Eu, Gd, Tb or Dy to the human Mn/Fe/Zn/Ca nutrient axes, enzyme-cofactor matrix, or physiological homeostasis pathways. Pm has no stable isotope and no standard atomic weight. Gd3+ is not Ca2+. Synthetic fixtures are not measurements.

Implementation PR: https://github.com/EkaDo-Ekasit/ekadonis-api/pull/42 (Draft; unmerged; not deployed; CI not yet observed).
