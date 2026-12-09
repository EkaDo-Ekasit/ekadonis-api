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


## Append-only module: ATP Synthesis System (2026-12-09)

- Research module: `research/atp/ATP_SYNTHESIS_SYSTEM.json` and `research/atp/README_ATP_SYNTHESIS_SYSTEM.md`.
- Six-room cross-links: `ATP_CROSSLINKS_20261209.json` in rooms 01–06.
- Reuses existing canonical glycolysis, TCA, electron transport, proton gradient, oxidative phosphorylation, ATP/ADP/AMP, phosphate, mitochondrial matrix phosphate and phosphocreatine-shuttle nodes; adds 5 nodes, 14 relationships and 6 source records.
- SIMULATION_ONLY / NO_VERSION; no clinical, wet-lab or sample-specific ATP-flux validation.


## ATP Cross-System Integration (2026-12-09)
- Cross-system synthesis: `research/atp/ATP_CROSS_SYSTEM_INTEGRATION.json` and `README_ATP_CROSS_SYSTEM_INTEGRATION.md`.
- Connects existing ATP, phosphate, CK-MB, CRP, HOMA-IR/HbA1c and Cell-Time modules; adds six room addenda and structural validation.
- Adds 3 context/firewall nodes, 10 relationships and 1 source record; preserves all existing canonical node identities and lineage.
- SIMULATION_ONLY / NO_VERSION; no patient-specific ATP-flux, clinical or wet-lab validation.
