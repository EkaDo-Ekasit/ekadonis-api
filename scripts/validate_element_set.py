import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "research/elements/atomic-number-set-1-3-12-34-33-42-5-7-11/ELEMENT_SET.json"
EXPECTED = [1, 3, 12, 34, 33, 42, 5, 7, 11]

def validate(data):
    assert data["record_id"] == "N001-ELEMENT-SET-001"
    assert data["mode"] == "REFERENCE_ONLY_SIMULATION_ONLY"
    elements = data["elements"]
    assert [e["atomic_number"] for e in elements] == EXPECTED
    assert len({e["symbol"] for e in elements}) == len(EXPECTED)
    assert all(e["symbol"] and e["name"] and e["standard_atomic_weight"] > 0 for e in elements)
    by_symbol = {e["symbol"]: e for e in elements}
    assert by_symbol["As"]["nutritional_status"] == "not an essential human nutrient"
    assert "HIGH_HAZARD" in by_symbol["As"]["safety_note"]
    assert by_symbol["B"]["nutritional_status"].startswith("not classified")
    assert by_symbol["Li"]["nutritional_status"] == "essentiality in humans not established"
    assert "H+" in by_symbol["H"]["common_chemical_forms"]
    assert "N2" in by_symbol["N"]["common_chemical_forms"]
    assert "Na+" in by_symbol["Na"]["common_chemical_forms"]
    assert "Mg2+" in by_symbol["Mg"]["common_chemical_forms"]
    assert len(data["safety_exclusions"]) >= 8
    assert all(s["url"].startswith("https://") for s in data["sources"])
    assert all(s["id"] and s["supports"] for s in data["sources"])
    return True

if __name__ == "__main__":
    payload = json.loads(DATA.read_text(encoding="utf-8"))
    validate(payload)
    print("PASS: N001-ELEMENT-SET-001")
