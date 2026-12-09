import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "research/phosphate/PHOSPHATE_SYSTEM.json"
REGISTRY = ROOT / "echo/heart/human-cell-time-organ-atlas/GLOBAL_CROSS_ROOM_REGISTRY.json"

def validate():
    module = json.loads(MODULE.read_text(encoding="utf-8"))
    registry = json.loads(REGISTRY.read_text(encoding="utf-8"))

    assert module["record_id"] == "N001-PHOSPHATE-SYSTEM-001"
    assert module["mode"] == "SIMULATION_ONLY"
    assert module["version"] == "NO_VERSION"
    assert module["rule"] == "ADD_MORE_NEVER_ERASE"
    assert len(module["nodes"]) == 21
    assert len(module["relationships"]) == 27
    assert len(module["room_paths"]) == 6

    registry_node_ids = {n["node_id"] for n in registry["nodes"]}
    registry_rel_ids = {r["relationship_id"] for r in registry["relationships"]}
    registry_source_ids = {s["source_id"] for s in registry["sources"]}

    assert len(registry_node_ids) == len(registry["nodes"])
    assert len(registry_rel_ids) == len(registry["relationships"])
    module_source_ids = [s["source_id"] for s in module["sources"]]
    assert len(module_source_ids) == len(set(module_source_ids))
    assert set(module_source_ids).issubset(registry_source_ids)

    for node in module["nodes"]:
        assert node["node_id"] in registry_node_ids
    for rel in module["relationships"]:
        assert rel["relationship_id"] in registry_rel_ids
        assert rel["from_node_id"] in registry_node_ids
        assert set(rel["to_node_ids"]).issubset(registry_node_ids)
        assert set(rel["source_id"]).issubset(registry_source_ids)

    for room in module["room_paths"]:
        room_path = ROOT / room["path"]
        data = json.loads(room_path.read_text(encoding="utf-8"))
        assert data["module_id"] == module["record_id"]
        assert data["room_code"] == room["room_code"]
        assert data["links"]

    assert module["identity_firewall"]["phosphate_is_mdp"] is False
    assert module["identity_firewall"]["phosphate_is_ev_cargo"] is False
    assert module["identity_firewall"]["serum_phosphate_is_mitochondrial_flux_measure"] is False
    assert any("No patient-specific diagnosis" in x for x in module["safety_guardrails"])
    return True

if __name__ == "__main__":
    validate()
    print("N001 Phosphate System structural validation: PASS")
