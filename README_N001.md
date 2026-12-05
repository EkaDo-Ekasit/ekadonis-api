# NEBULA N-001 / ARAYA — Repository Entry Point

**Root:** `1co-TGPSC-Hold`
**Project:** `NEBULA N-001 — THE LUMINOUS BLACK HOLE`
**ARAYA:** AUTO ECHO / TIME CELL / TC-HOME
**Target branch:** `n001-bridge-live`
**Operating status:** documentation + local simulation prototype; no production integrations.

## Governance

- `ADD MORE, NEVER ERASE`: preserve originals; additions go in new paths.
- `USER-PROVIDED != VERIFIED`.
- `UNKNOWN SOURCE = HOLD`.
- `VERIFY BEFORE INTEGRATION`.
- `SIMULATION ONLY` unless a separate evidence record proves a real integration.
- Never merge to `main` without a separate, explicit instruction.
- Strict holds: `LUNA_TAN`, `POTETO`, `BRD-07`.
- No autonomous execution, remote installation, account connection, payment, transaction, device control, or data sharing without explicit permission and a supported adapter.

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
- `prototypes/` — preserved HTML prototypes from the user's Library.
- `.github/workflows/n001_audit.yml` — branch-scoped audit workflow.

## Run locally

Python 3.10+; no third-party packages required.

```bash
python -m unittest discover -s tests -v
python tools/audit_n001.py
```

The simulator is offline. It creates in-memory objects only. It does not scan Bluetooth/Wi-Fi, call APIs, write device state, or contact other systems.

## Current known repository issue

The legacy `index.js` contains Python source while `package.json` declares `node index.js`. The legacy files are preserved unchanged. Do not use the old start script until the runtime is intentionally repaired in a separate reviewed change.

## Canon import status

The exact full text payload for the latest C313 / gen20 1928-character canon was not present in the available source set during this pass. It is therefore registered as `SOURCE HOLD`; this repository does not fabricate a substitute. See `docs/N001_CANON_IMPORT_HOLD.md`.

## Evidence and limits

A passing local test proves only the tested simulation code. It does not establish a physical device connection, Bluetooth/Wi-Fi pairing, API credentials, cloud synchronization, blockchain transaction, manufacturing readiness, legal ownership, or clinical validation.
