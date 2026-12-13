import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "research/atp/ATP_CROSS_SYSTEM_INTEGRATION.json"
REGISTRY = ROOT / "echo/heart/human-cell-time-organ-atlas/GLOBAL_CROSS_ROOM_REGISTRY.json"
MASTER = ROOT / "research/mitochondria-vesicle-cell-time/HUMAN_MITO_ORGAN_CELLTIME_MASTER_MAP_2026-12-08.json"
ATLAS = ROOT / "research/mitochondria-vesicle-cell-time/HUMAN_MITO_ORGAN_CELLTIME_RESEARCH_ATLAS_2026-12-08.md"

def validate():
    module = json.loads(MODULE.read_text(encoding="utf-8"))
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))
    master = json.loads(MASTER.read_text(encoding="utf-8"))
    assert module["record_id"] == "N001-ATP-CROSS-SYSTEM-INTEGRATION-001"
    assert module["mode"] == "SIMULATION_ONLY" and module["version"] == "NO_VERSION"
    assert module["rule"] == "ADD_MORE_NEVER_ERASE"
    assert len(module["nodes"]) == 3
    assert len(module["relationships"]) == 10
    assert len(module["room_paths"]) == 6
    node_ids = {n["node_id"] for n in registry["nodes"]}
    rel_ids = {r["relationship_id"] for r in registry["relationships"]}
    source_ids = {s["source_id"] for s in registry["sources"]}
    new_node_ids = {n["node_id"] for n in module["nodes"]}
    new_rel_ids = {r["relationship_id"] for r in module["relationships"]}
    assert new_node_ids.issubset(node_ids)
    assert new_rel_ids.issubset(rel_ids)
    assert set(module["source_refs"]).issubset(source_ids)
    assert len(new_node_ids) == len(module["nodes"])
    assert len(new_rel_ids) == len(module["relationships"])
    for rel in module["relationships"]:
        assert rel["from_node_id"] in node_ids
        assert set(rel["to_node_ids"]).issubset(node_ids)
        assert set(rel["source_id"]).issubset(source_ids)
    for room in module["room_paths"]:
        path = ROOT / room["path"]
        data = json.loads(path.read_text(encoding="utf-8"))
        assert data["module_id"] == module["record_id"]
        assert data["room_code"] == room["room_code"]
        assert len(data["links"]) >= 1
    assert master["atp_cross_system_integration"]["record_id"] == module["record_id"]
    assert "ATP Cross-System Integration" in ATLAS.read_text(encoding="utf-8")
    assert registry["node_count"] == len(registry["nodes"])
    assert registry["relationship_count"] == len(registry["relationships"])
    assert registry["source_count"] == len(registry["sources"])
    return True

if __name__ == "__main__":
    print("ATP cross-system validation:", "PASS" if validate() else "FAIL")
