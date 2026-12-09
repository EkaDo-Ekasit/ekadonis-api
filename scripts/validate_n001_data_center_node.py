#!/usr/bin/env python3
"""Structural-only validator for the N-001 Data Center Node concept package."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ARCH = ROOT / "architecture/N001_DATA_CENTER_NODE_ARCHITECTURE_2026-12-09.json"
MATRIX = ROOT / "architecture/data-center-node/INTEGRATION_SCOPE_MATRIX_2026-12-09.json"
ROOMS = ROOT / "architecture/data-center-node/ROOM_ROUTING_MAP_2026-12-09.json"
ROOM_DIR = ROOT / "architecture/data-center-node/rooms"

def load(path):
    return json.loads(path.read_text(encoding="utf-8"))

def validate():
    arch = load(ARCH)
    matrix = load(MATRIX)
    rooms = load(ROOMS)
    assert arch["node"] == "N001-DATA-CENTER-NODE"
    assert arch["mode"] == "SIMULATION_ONLY"
    assert arch["version"] == "NO_VERSION"
    assert "ADD_MORE_NEVER_ERASE" in arch["policy"]
    assert len(arch["zones"]) == 8
    assert len(matrix["integrations"]) == 17
    assert len(rooms["rooms"]) == 6
    assert {r["id"] for r in rooms["rooms"]} == {"M01","M02","M03","M04","M05","M06"}
    m04 = next(r for r in rooms["rooms"] if r["id"] == "M04")
    assert m04["status"] == "HOLD"
    assert "ERA LOST ARCHIVE" in m04["name"]
    assert arch["reliability"]["unset_parameters"]
    assert "NO_AUTONOMOUS_EXECUTION" in arch["policy"]
    for room in rooms["rooms"]:
        path = ROOM_DIR / f'{room["id"]}_ADDENDUM_2026-12-09.json'
        addendum = load(path)
        assert addendum["room_id"] == room["id"]
        assert addendum["status"] == room["status"]
        assert addendum["mode"] == "SIMULATION_ONLY"
        assert addendum["version"] == "NO_VERSION"
    return True

if __name__ == "__main__":
    validate()
    print("N001_DATA_CENTER_NODE_STRUCTURAL_VALIDATION=PASS")
