import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SYSTEM = ROOT / "research/homair_hba1c/HOMAIR_HBA1C_SYSTEM.json"
def validate():
    data = json.loads(SYSTEM.read_text(encoding="utf-8"))
    assert data["module_id"] == "N001:MODULE:HOMAIR_HBA1C"
    assert data["mode"] == "SIMULATION_ONLY" and data["version"] == "NO_VERSION"
    assert len(data["room_paths"]) == 6
    ids = {n["node_id"].split(":")[-1] for n in data["nodes"]}
    assert len(ids) == len(data["nodes"])
    assert {"HOMA1_IR", "HOMA2_MODEL", "HBA1C", "RBC_LIFESPAN", "INSULIN_ASSAY"} <= ids
    for rel in data["relationships"]:
        assert rel["from"] in ids and rel["to"] in ids and rel["source_id"]
    for item in data["room_paths"]:
        cross = json.loads((ROOT / item["path"]).read_text(encoding="utf-8"))
        assert cross["module_id"] == data["module_id"]
        assert cross["room_code"] == item["room_code"]
        assert cross["nodes"] or cross["relationships"]
    assert data["identity_firewall"]["is_hormone_receptor"] is False
    assert data["homa_ir"]["homa1_formula_mmol_l"].endswith("/ 22.5")
    assert data["homa_ir"]["homa1_formula_mg_dl"].endswith("/ 405")
    assert any("universal HOMA-IR cutoff" in item for item in data["homa_ir"]["preconditions"])
    assert "≥6.5%" in data["hba1c"]["diagnostic_context_nonpregnant_adults_ada_2026"]["diabetes_threshold"]
    return True
if __name__ == "__main__":
    validate()
    print("HOMA-IR + HbA1c structure validation: PASS")
