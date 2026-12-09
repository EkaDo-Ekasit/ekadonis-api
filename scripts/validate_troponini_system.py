import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SYSTEM = ROOT / "research/troponini/TROPONINI_SYSTEM.json"
def validate():
    data = json.loads(SYSTEM.read_text(encoding="utf-8"))
    assert data["module_id"] == "N001:MODULE:TROPONINI"
    assert data["mode"] == "SIMULATION_ONLY" and data["version"] == "NO_VERSION"
    assert len(data["room_paths"]) == 6
    ids = {n["node_id"].split(":")[-1] for n in data["nodes"]}
    assert len(ids) == len(data["nodes"])
    assert "TNNI3_GENE" in ids and "CTNI_PROTEIN" in ids and "MI_DEFINITION_CONTEXT" in ids
    for rel in data["relationships"]:
        assert rel["from"] in ids and rel["to"] in ids and rel["source_id"]
    for item in data["room_paths"]:
        cross = json.loads((ROOT / item["path"]).read_text(encoding="utf-8"))
        assert cross["module_id"] == data["module_id"]
        assert cross["room_code"] == item["room_code"]
        assert cross["crosslinks"]
    assert data["identity_firewall"]["is_mitochondrial_derived_peptide"] is False
    assert "alone" in data["clinical_interpretation"]["myocardial_infarction"]
    return True
if __name__ == "__main__":
    validate()
    print("Troponin I structure validation: PASS")
