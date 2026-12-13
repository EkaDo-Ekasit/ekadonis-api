import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "research/elements/holmium/HOLMIUM_REFERENCE.json"
CROSS = ROOT / "research/elements/holmium/HOLMIUM_CROSS_ROOM_MAP.json"

def validate(data, cross):
    assert data["record_id"] == "N001-HO67-REF-001"
    assert data["canonical_version"] == "NO_VERSION"
    assert data["identity"]["atomic_number"] == 67
    assert data["identity"]["symbol"] == "Ho"
    assert data["identity"]["common_oxidation_state"] == "+3"
    natural = data["isotopes"]["natural"]
    assert natural["isotope"] == "165Ho"
    assert natural["stability"] == "stable"
    assert natural["natural_abundance_fraction"] == 1.0
    radio = {x["isotope"]: x for x in data["isotopes"]["radionuclides"]}
    assert "166Ho" in radio and "163Ho" in radio
    assert "26.8" in radio["166Ho"]["half_life"]
    assert data["chemistry"]["no_assumed_biological_role"] is True
    assert len(data["safety_exclusions"]) >= 8
    assert len(data["sources"]) >= 6
    assert all(x["url"].startswith("https://") for x in data["sources"])
    assert cross["source_record"] == data["record_id"]
    assert {x["room"] for x in cross["rooms"]} == {"M01","M02","M03","M04","M05","M06"}
    assert cross["constraints"] and "No automatic fanout" in cross["constraints"]
    return True

if __name__ == "__main__":
    validate(json.loads(DATA.read_text(encoding="utf-8")), json.loads(CROSS.read_text(encoding="utf-8")))
    print("PASS: N001-HO67-REF-001")
