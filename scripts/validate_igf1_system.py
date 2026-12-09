import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODULE = ROOT / "research/igf1/IGF1_SYSTEM.json"
ROOM_ROOT = ROOT / "echo/heart/human-cell-time-organ-atlas"

def validate(payload):
    assert payload["record_id"] == "N001-IGF1-SYSTEM-001"
    assert payload["mode"] == "SIMULATION_ONLY"
    assert payload["version"] == "NO_VERSION"
    assert payload["rule"] == "ADD_MORE_NEVER_ERASE"
    assert payload["identity_firewall"]["IGF1_is_mitochondrial_derived_peptide"] is False
    assert len(payload["room_paths"]) == 6
    assert {room["room_code"] for room in payload["room_paths"]} == {"01","02","03","04","05","06"}
    ids = {node["node_id"] for node in payload["nodes"]}
    assert "N001:NODE:IGF1_GENE" in ids
    assert "N001:NODE:IGF1R" in ids
    rels = {rel["relationship_id"]: rel for rel in payload["relationships"]}
    assert len(rels) == len(payload["relationships"])
    assert rels["N001:REL:IGF1:008"]["from"] == "IRS_AND_SHC_ADAPTORS"
    assert rels["N001:REL:IGF1:008"]["to"] == "PI3K_AKT_MTOR_SIGNALING"
    assert rels["N001:REL:IGF1:009"]["to"] == "RAS_RAF_MEK_ERK_SIGNALING"
    assert payload["risk_guardrails"]["higher_IGF1_not_assumed_better"] is True
    assert payload["risk_guardrails"]["no_hormone_dosing_or_self_administration_guidance"] is True
    assert len(payload["sources"]) >= 4
    for room in payload["room_paths"]:
        crosslink = ROOT / room["path"]
        assert crosslink.exists(), f"missing IGF1 room crosslink: {crosslink}"
        doc = json.loads(crosslink.read_text(encoding="utf-8"))
        assert doc["module_id"] == payload["record_id"]
        assert doc["links"], f"empty IGF1 room links: {crosslink}"
    return True

def main():
    payload = json.loads(MODULE.read_text(encoding="utf-8"))
    validate(payload)
    print("IGF1_MODULE_STRUCTURE_VALID")

if __name__ == "__main__":
    main()
