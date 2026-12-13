import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
SYSTEM = ROOT / "research/homocysteine/HOMOCYSTEINE_SYSTEM.json"
def validate():
    d = json.loads(SYSTEM.read_text(encoding="utf-8"))
    assert d["module_id"] == "N001:MODULE:HOMOCYSTEINE"
    assert d["mode"] == "SIMULATION_ONLY" and d["version"] == "NO_VERSION"
    assert len(d["room_paths"]) == 6
    ids = {n["node_id"].split(":")[-1] for n in d["nodes"]}
    assert {"TOTAL_HOMOCYSTEINE", "METHIONINE_CYCLE", "REMETHYLATION_PATHWAY", "TRANSSULFURATION_PATHWAY", "MTR_METHIONINE_SYNTHASE", "CBS", "MTHFR"} <= ids
    for r in d["relationships"]:
        assert r["from"] in ids and r["to"] in ids and r["source_id"]
    for item in d["room_paths"]:
        c = json.loads((ROOT / item["path"]).read_text(encoding="utf-8"))
        assert c["module_id"] == d["module_id"] and c["room_code"] == item["room_code"]
        assert c["nodes"] or c["relationships"]
    assert "within 1 hour" in " ".join(d["laboratory"]["specimen_handling"])
    assert d["interpretation"]["no_universal_cutoff"] is True
    assert d["identity_firewall"]["is_mdp"] is False
    assert d["identity_firewall"]["is_ev_cargo"] is False
    return True
if __name__ == "__main__":
    validate()
    print("N001 Homocysteine structure validation: PASS")
