import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "research/elements/mercury/MERCURY_REFERENCE.json"

def validate(data):
    assert data["record_id"] == "N001-HG80-REF-001"
    assert data["mode"] == "REFERENCE_ONLY_SIMULATION_ONLY"
    identity = data["element_identity"]
    assert identity["common_oxidation_states"] == [0, 1, 2]
    species = {x["species_id"]: x for x in data["species_firewall"]}
    assert set(species) == {"HG0", "HG_I", "HG_II", "METHYLMERCURY", "ETHYLMERCURY"}
    assert species["HG0"]["formula"] == "Hg(0)"
    assert species["HG_I"]["formula"] == "Hg2(2+)"
    assert species["HG_II"]["formula"] == "Hg(2+)"
    assert species["METHYLMERCURY"]["formula"] == "CH3Hg+"
    assert data["biology_and_environment"]["no_nutritional_role"]
    assert len(data["safety_exclusions"]) >= 8
    assert all(s["url"].startswith("https://") for s in data["sources"])
    assert len(data["sources"]) >= 4
    return True

if __name__ == "__main__":
    validate(json.loads(DATA.read_text(encoding="utf-8")))
    print("PASS: N001-HG80-REF-001")
