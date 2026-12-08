#!/usr/bin/env python3
"""Offline structural and boundary validator for N001 G6PD research."""
import json
from pathlib import Path

ROOT = Path("research/hematology/g6pd-quantitative")
SPEC = ROOT / "CLASSIFICATION.json"
README = ROOT / "README.md"
LEDGER = ROOT / "EVIDENCE_LEDGER.md"
ROUTING = ROOT / "ROOM_ROUTING.md"

def main():
    s = json.loads(SPEC.read_text(encoding="utf-8"))
    assert s["module"] == "N001_G6PD_QUANTITATIVE"
    assert s["mode"] == "SIMULATION_ONLY"
    assert s["version_policy"] == "NO_VERSION"
    assert s["measurement"]["absolute_cutoff_policy"].startswith("LABORATORY_AND_METHOD_SPECIFIC")
    who = s["who_2018_operational_percentage_framework"]
    assert who["male"]["deficient"] == "<30%"
    assert who["female"]["intermediate"] == ">=30% and <80%"
    assert "NOT_INDIVIDUAL_PATIENT" in s["who_2022_variant_classes"]["scope"]
    assert len(s["confounders"]) >= 6
    assert s["validation"]["patient_data_connected"] is False
    assert s["validation"]["clinical_validation"] == "NOT_ESTABLISHED"
    assert len(s["room_routing"]) == 6
    for p in (README, LEDGER, ROUTING):
        assert p.is_file() and p.stat().st_size > 100
    print("PASS: G6PD framework, assay-specific cutoffs, WHO scope distinction and confounders.")
    print("PASS: six-room routing, provenance and no-patient-data safety boundary.")

if __name__ == "__main__":
    main()
