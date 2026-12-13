#!/usr/bin/env python3
"""Read-only structural validator for the N001 fT3 research module."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "research/ft3/FT3_SYSTEM.json"
REGISTRY = ROOT / "echo/heart/human-cell-time-organ-atlas/GLOBAL_CROSS_ROOM_REGISTRY.json"

def load(path):
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)

def validate():
    module = load(MODULE)
    registry = load(REGISTRY)
    assert module["schema"] == "N001_FT3_SYSTEM"
    assert module["mode"] == "SIMULATION_ONLY"
    assert module["version"] == "NO_VERSION"
    assert module["rule"] == "ADD_MORE_NEVER_ERASE"
    assert module["identity_firewall"]["fT3_is_mitochondrial_derived_peptide"] is False
    assert len(module["room_paths"]) == 6
    assert len(module["sources"]) >= 6
    assert len(module["relationships"]) >= 10

    node_ids = {node["node_id"] for node in registry["nodes"]}
    assert "N001:NODE:FT3" in node_ids
    for node in module["nodes"]:
        assert node["node_id"] in node_ids, node["node_id"]
    for relationship in module["relationships"]:
        assert relationship["from_node_id"] in node_ids, relationship["relationship_id"]
        assert relationship["to_node_ids"]
        assert set(relationship["to_node_ids"]).issubset(node_ids), relationship["relationship_id"]

    source_ids = {source["source_id"] for source in registry["sources"]}
    assert set(source["source_id"] for source in module["sources"]).issubset(source_ids)
    for room in module["room_paths"]:
        path = ROOT / room["path"]
        assert path.is_file(), room["path"]
        crosslink = load(path)
        assert crosslink["module_id"] == module["record_id"]
        assert crosslink["room_code"] == room["room_code"]
    assert registry["ft3_system_module"]["record_id"] == module["record_id"]
    print("fT3 structure: PASS (repository structure only; no biological or clinical validation)")

if __name__ == "__main__":
    validate()
