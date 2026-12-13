#!/usr/bin/env python3
"""Read-only validator for the seven portable N001 room capsules."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
EVENT = "N001-LETTER-RHYTHM-ECHO-20261209"
RHYTHM = "12ST | 90/180 | y2=x3+7 | A-P"
EXPECTED = (
    ("echo/heart", "heart-room", False),
    ("echo/heart/human-cell-time-organ-atlas/01-genome-epigenome-atlas", "atlas-genome-epigenome", True),
    ("echo/heart/human-cell-time-organ-atlas/02-mitochondrial-peptide-atlas", "atlas-mitochondrial-peptide", True),
    ("echo/heart/human-cell-time-organ-atlas/03-energy-ion-homeostasis", "atlas-energy-ion-homeostasis", True),
    ("echo/heart/human-cell-time-organ-atlas/04-organelle-vesicle-network", "atlas-organelle-vesicle", True),
    ("echo/heart/human-cell-time-organ-atlas/05-organ-signal-network", "atlas-organ-signal", True),
    ("echo/heart/human-cell-time-organ-atlas/06-cell-time-aging-atlas", "atlas-cell-time-aging", True),
)
EXTS = ("py", "txt", "md", "tzm", "html")

def validate():
    errors = []
    checked = 0
    for relative, room_id, manifest_required in EXPECTED:
        folder = ROOT / relative
        for ext in EXTS:
            path = folder / f"MINTRA-ROOM-PORTABLE-CAPSULE.{ext}"
            if not path.is_file():
                errors.append(f"missing:{path.relative_to(ROOT)}")
                continue
            checked += 1
            content = path.read_text(encoding="utf-8")
            if ext in ("txt", "md", "tzm") and f"ROOM_ID={room_id}" not in content:
                errors.append(f"room-id-mismatch:{path.relative_to(ROOT)}")
            if ext == "html" and f"<code>{room_id}</code>" not in content:
                errors.append(f"room-id-mismatch:{path.relative_to(ROOT)}")
            if ext == "tzm":
                for token in (f"ECHO_EVENT_ID={EVENT}", f"RHYTHM={RHYTHM}", "VERSION=NO_VERSION",
                              "MODE=SIMULATION_ONLY", "IMPORT_PERMISSION=HOLD", "SYNC=DISABLED"):
                    if token not in content:
                        errors.append(f"tzm-missing-{token.split('=')[0]}:{path.relative_to(ROOT)}")
            if ext == "txt":
                for token in (f"ROOM_ID={room_id}", f"ECHO_EVENT_ID={EVENT}", "PERMISSION_DEFAULT=HOLD"):
                    if token not in content:
                        errors.append(f"txt-missing-{token.split('=')[0]}:{path.relative_to(ROOT)}")
            if ext == "md":
                for token in (room_id, EVENT, "NO_VERSION", "SIMULATION_ONLY", "UNKNOWN_SOURCE"):
                    if token not in content:
                        errors.append(f"md-missing-{token}:{path.relative_to(ROOT)}")
            if ext == "html":
                for token in (f"<code>{room_id}</code>", EVENT, "NO_VERSION", "SIMULATION_ONLY"):
                    if token not in content:
                        errors.append(f"html-missing-{token}:{path.relative_to(ROOT)}")
        if manifest_required:
            manifest = folder / "room-manifest.json"
            if not manifest.is_file():
                errors.append(f"missing-manifest:{manifest.relative_to(ROOT)}")
            else:
                import json
                data = json.loads(manifest.read_text(encoding="utf-8"))
                if data.get("room_id") != room_id:
                    errors.append(f"manifest-room-id-mismatch:{relative}")
                auth = data.get("authorization", {})
                if auth.get("scope") != "NONE" or auth.get("read") is not False or auth.get("write") is not False:
                    errors.append(f"manifest-permission-escalation:{relative}")
    print(f"PORTABLE_ROOM_CAPSULES checked_files={checked} rooms={len(EXPECTED)}")
    if errors:
        for error in errors:
            print("FAIL " + error)
        return 1
    print("PASS all seven rooms, 35 files, TGPSC event and HOLD-only permissions")
    return 0

if __name__ == "__main__":
    sys.exit(validate())
