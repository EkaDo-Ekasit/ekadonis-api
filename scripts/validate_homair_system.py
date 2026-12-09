import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SYSTEM = ROOT / "research/homair/HOMAIR_SYSTEM.json"
def validate():
    d = json.loads(SYSTEM.read_text(encoding="utf-8"))
    assert d["module_id"] == "N001:MODULE:HOMAIR"
    assert d["mode"] == "SIMULATION_ONLY" and d["version"] == "NO_VERSION"
    assert len(d["room_paths"]) == 6
    ids = {n["canonical_label"] for n in d["nodes"]}
    assert {"HOMA1_IR_APPROXIMATE_FASTING_INDEX","HOMA2_COMPUTER_SOLVED_MODEL","FASTING_PLASMA_GLUCOSE_INPUT","FASTING_PLASMA_INSULIN_INPUT","INSULIN_ASSAY_METHOD_AND_CALIBRATION"} <= ids
    for r in d["relationships"]:
        assert r["from"] in ids and r["to"] in ids and r["source_id"]
    for item in d["room_paths"]:
        p = ROOT / item["path"]
        c = json.loads(p.read_text(encoding="utf-8"))
        assert c["module_id"] == d["module_id"] and c["room_code"] == item["room_code"]
        assert c["nodes"] or c["relationships"]
    assert "/ 22.5" in d["model"]["homa1"]["formula_mmol_l"]
    assert "/ 405" in d["model"]["homa1"]["formula_mg_dl"]
    assert "nonlinear" in d["model"]["homa2"]["description"]
    assert d["interpretation"]["no_universal_cutoff"] is True
    assert d["identity_firewall"]["is_mdp"] is False
    return True
if __name__ == "__main__":
    validate()
    print("HOMA-IR structure validation: PASS")
