import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SYSTEM = ROOT / "research/ckmb/CKMB_SYSTEM.json"

def validate():
    data = json.loads(SYSTEM.read_text(encoding="utf-8"))
    assert data["module_id"] == "N001:MODULE:CKMB"
    assert data["mode"] == "SIMULATION_ONLY"
    assert data["version"] == "NO_VERSION"
    assert len(data["room_paths"]) == 6
    node_ids = {n["node_id"] for n in data["nodes"]}
    assert len(node_ids) == len(data["nodes"])
    assert any(n["node_id"].endswith("CKM_GENE") for n in data["nodes"])
    assert any(n["node_id"].endswith("CKB_GENE") for n in data["nodes"])
    assert any(n["node_id"].endswith("CKMB_HETERODIMER") for n in data["nodes"])
    for rel in data["relationships"]:
        assert rel["from"] in {n["node_id"].split(":")[-1] for n in data["nodes"]}
        assert rel["to"] in {n["node_id"].split(":")[-1] for n in data["nodes"]}
        assert rel["source_id"]
    for item in data["room_paths"]:
        path = ROOT / item["path"]
        cross = json.loads(path.read_text(encoding="utf-8"))
        assert cross["module_id"] == data["module_id"]
        assert cross["room_code"] == item["room_code"]
        assert cross["crosslinks"]
    assert any("troponin" in s.lower() for s in data["clinical_boundary"].values() if isinstance(s, str))
    assert any("No isolated CK-MB" in s for s in data["clinical_boundary"].values())
    return True

if __name__ == "__main__":
    validate()
    print("CK-MB structure validation: PASS")
