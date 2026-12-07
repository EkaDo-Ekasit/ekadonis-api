#!/usr/bin/env python3
"""Read-only governance audit for the NEBULA N-001 / ARAYA repository."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.714039+07:00; TIMEZONE=Asia/Bangkok
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[1]
REQUIRED=["README_N001.md","docs/ARAYA_ARCHITECTURE.md","docs/NEBULA_CANON_INDEX.md",
"docs/N001_CANON_IMPORT_HOLD.md","src/araya_sim.py","tests/test_araya_sim.py"]
STRICT_HOLDS=("LUNA_TAN","POTETO","BRD-07")
FAILURES=[]
def require(condition,message):
    if not condition: FAILURES.append(message)
def main():
    for relative in REQUIRED: require((ROOT/relative).is_file(),f"missing required file: {relative}")
    readme=(ROOT/"README_N001.md").read_text(encoding="utf-8")
    canon=(ROOT/"docs/NEBULA_CANON_INDEX.md").read_text(encoding="utf-8")
    hold=(ROOT/"docs/N001_CANON_IMPORT_HOLD.md").read_text(encoding="utf-8")
    architecture=(ROOT/"docs/ARAYA_ARCHITECTURE.md").read_text(encoding="utf-8")
    for token in ("ADD MORE, NEVER ERASE","USER-PROVIDED != VERIFIED","UNKNOWN SOURCE = HOLD","n001-bridge-live"):
        require(token in readme,f"README missing governance token: {token}")
    for token in STRICT_HOLDS: require(token in canon,f"canon index missing strict hold: {token}")
    require("SOURCE HOLD" in hold,"missing canon import HOLD status")
    require("is created or fabricated" in hold,"missing no-fabrication statement")
    require("No scanning or connecting" in architecture,"architecture must state no live device scanning")
    legacy=ROOT/"index.js"
    if legacy.exists():
        require("import sqlite3" in legacy.read_text(encoding="utf-8"),
                "legacy index.js changed unexpectedly; review manually")
    if FAILURES:
        print("N001 AUDIT: FAIL")
        for failure in FAILURES: print("-",failure)
        return 1
    print("N001 AUDIT: PASS")
    print("Required documents:",len(REQUIRED))
    print("Strict holds retained:",", ".join(STRICT_HOLDS))
    print("Canonical C313/gen20 payload: SOURCE HOLD (not fabricated)")
    print("Legacy index.js: preserved; not executed")
    return 0
if __name__=="__main__": sys.exit(main())
