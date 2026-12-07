#!/usr/bin/env python3
"""Read-only validator for the NEBULA Research Symphony registry."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.671480+07:00; TIMEZONE=Asia/Bangkok
import json
from pathlib import Path

PATH = Path(__file__).with_name("research_symphony_registry.json")
REQUIRED = {"root", "project", "version", "branch", "workstreams", "controls"}

def main():
    data = json.loads(PATH.read_text(encoding="utf-8"))
    missing = REQUIRED - data.keys()
    if missing:
        raise SystemExit(f"Missing registry keys: {sorted(missing)}")
    ids = [item["id"] for item in data["workstreams"]]
    if len(ids) != len(set(ids)):
        raise SystemExit("Duplicate workstream IDs")
    if data["branch"] != "n001-bridge-live":
        raise SystemExit("Unexpected branch target")
    if "main untouched" not in data["controls"]:
        raise SystemExit("Main-branch safety control missing")
    print(f"OK: {len(ids)} workstreams; append-only registry; no network or write actions.")
if __name__ == "__main__":
    main()
