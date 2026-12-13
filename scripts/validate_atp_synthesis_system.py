import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE_PATH = ROOT / "research/atp/ATP_SYNTHESIS_SYSTEM.json"
REGISTRY_PATH = ROOT / "echo/heart/human-cell-time-organ-atlas/GLOBAL_CROSS_ROOM_REGISTRY.json"

def validate():
    module = json.loads(MODULE_PATH.read_text(encoding="utf-8"))
    registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    assert module["record_id"] == "N001-CELLULAR-ENERGY-AND-ATP-MODULE-001"
    assert module["mode"] == "SIMULATION_ONLY" and module["version"] == "NO_VERSION"
    assert module["rule"] == "ADD_MORE_NEVER_ERASE"
    assert (len(module["nodes"]), len(module["relationships"]), len(module["sources"])) == (5, 14, 6)
    assert len(module["room_paths"]) == 6
    node_ids = {n["node_id"] for n in registry["nodes"]}
    rel_ids = {r["relationship_id"] for r in registry["relationships"]}
    source_ids = {s["source_id"] for s in registry["sources"]}
    assert len(node_ids) == len(registry["nodes"])
    assert len(rel_ids) == len(registry["relationships"])
    assert set(module["existing_node_refs"]).issubset(node_ids)
    assert {n["node_id"] for n in module["nodes"]}.issubset(node_ids)
    assert {r["relationship_id"] for r in module["relationships"]}.issubset(rel_ids)
    assert {s["source_id"] for s in module["sources"]}.issubset(source_ids)
    for rel in module["relationships"]:
        assert rel["from_node_id"] in node_ids
        assert set(rel["to_node_ids"]).issubset(node_ids)
        assert set(rel["source_id"]).issubset(source_ids)
    for room in module["room_paths"]:
        cross = json.loads((ROOT / room["path"]).read_text(encoding="utf-8"))
        assert cross["module_id"] == module["record_id"]
        assert cross["room_code"] == room["room_code"] and cross["links"]
    sim = module["user_simulation_parameters"][0]
    assert sim["value"] == 1.696 and sim["units"] == "UNSPECIFIED"
    assert "exclude from biochemical equations" in sim["use_policy"]
    assert module["identity_firewall"]["ATP_is_peptide"] is False
    assert module["identity_firewall"]["ATP_is_MDP"] is False
    assert module["identity_firewall"]["ATP_is_measure_of_mitochondrial_flux"] is False
    assert registry["node_count"] == len(registry["nodes"])
    assert registry["relationship_count"] == len(registry["relationships"])
    assert registry["source_count"] == len(registry["sources"])
    return True

if __name__ == "__main__":
    validate()
    print("N001 ATP Synthesis System structural validation: PASS")
