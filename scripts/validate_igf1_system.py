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
    assert len({room["room_code"] for room in payload["room_paths"]}) == 6
    ids = {node["node_id"] for node in payload["nodes"]}
    assert "N001:NODE:IGF1_GENE" in ids
    assert "N001:NODE:IGF1R" in ids
    rels = {rel["relationship_id"] for rel in payload["relationships"]}
    assert len(rels) == len(payload["relationships"])
    assert any(rel["from"] == "IGF1R" and rel["to"] == "PI3K_AKT_MTOR" for rel in payload["relationships"]) is False
    assert any(rel["from"] == "IGF1_RECEPTOR" and rel["to"] == "PI3K_AKT_MTOR_SIGNALING" for rel in payload["relationships"])
    assert payload["risk_guardrails"]["higher_IGF1_not_assumed_better"] is True
    assert payload["risk_guardrails"]["no_hormone_dosing_or_self_administration_guidance"] is True
    assert len(payload["sources"]) >= 4
    return True

def main():
    payload = json.loads(MODULE.read_text(encoding="utf-8"))
    validate(payload)
    for room in payload["room_paths"]:
        directory = ROOM_ROOT / room["path"].split("/")[-1]
        crosslink = directory / "crosslinks.json"
        assert crosslink.exists(), f"missing room crosslink: {crosslink}"
    print("IGF1_MODULE_STRUCTURE_VALID")

if __name__ == "__main__":
    main()
