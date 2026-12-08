import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "research/elements/promethium/PROMETHIUM_REFERENCE.json"
CROSS = ROOT / "research/elements/promethium/PROMETHIUM_CROSS_ROOM_MAP.json"

def validate(data, cross):
    assert data["record_id"] == "N001-PM61-REF-001"
    assert data["canonical_version"] == "NO_VERSION"
    assert data["mode"] == "SIMULATION_ONLY"
    assert data["identity"]["atomic_number"] == 61
    assert data["identity"]["symbol"] == "Pm"
    assert data["identity"]["common_oxidation_state"] == "+3"
    assert data["identity"]["standard_atomic_weight"] is None
    isotopes = data["isotopes"]
    assert isotopes["stable_isotopes"] == []
    assert "No stable isotope" in isotopes["natural_abundance"]
    radio = {x["isotope"]: x for x in isotopes["key_radionuclides"]}
    assert {"147Pm", "145Pm", "146Pm", "143Pm"}.issubset(radio)
    assert data["chemistry"]["no_known_biological_role"] is True
    assert data["synthetic_test_fixture"]["classification"] == "SYNTHETIC_ONLY_NOT_MEASURED_DATA"
    assert len(data["safety_exclusions"]) >= 8
    assert len(data["sources"]) >= 6
    assert all(x["url"].startswith("https://") for x in data["sources"])
    assert cross["source_record"] == data["record_id"]
    assert {x["room"] for x in cross["rooms"]} == {"M01", "M02", "M03", "M04", "M05", "M06"}
    assert any("no automatic fanout" in item.lower() for item in cross["constraints"])
    return True

if __name__ == "__main__":
    validate(json.loads(DATA.read_text(encoding="utf-8")), json.loads(CROSS.read_text(encoding="utf-8")))
    print("PASS: N001-PM61-REF-001")
