#!/usr/bin/env python3
"""Offline structural validator for the Pituitary–Pineal–Melatonin module."""
import json
from pathlib import Path

ROOT = Path("research/hypothalamus/pituitary-pineal-melatonin")
SPEC = ROOT / "PATHWAY_SPEC.json"
README = ROOT / "README.md"
LEDGER = ROOT / "EVIDENCE_LEDGER.md"
SAFETY = ROOT / "SAFETY_AND_LIMITATIONS.md"

def main():
    spec = json.loads(SPEC.read_text(encoding="utf-8"))
    assert spec["module"] == "PITUITARY_PINEAL_MELATONIN"
    assert spec["mode"] == "SIMULATION_ONLY"
    assert spec["version_policy"] == "NO_VERSION"
    assert spec["scope"]["primary_circulating_source"] == "PINEAL_GLAND"
    assert spec["scope"]["pituitary_role"].startswith("MELATONIN_RESPONSIVE")
    steps = spec["biosynthesis"]
    assert [x["enzyme"] for x in steps] == ["TPH", "AADC_DDC", "AANAT_AA_NAT", "ASMT_HIOMT"]
    assert [x["step"] for x in steps] == [1, 2, 3, 4]
    assert "SCN" in spec["circadian_relay"]
    assert "PVN" in spec["circadian_relay"]
    assert "SUPERIOR_CERVICAL_GANGLION" in spec["circadian_relay"]
    assert spec["pituitary_interface"]["not_a_source_of_circulating_melatonin"] is True
    assert spec["validation"]["clinical_validation"] == "NOT_ESTABLISHED"
    assert spec["validation"]["patient_data_connected"] is False
    assert spec["validation"]["wet_lab_protocol"] is False
    for path in (README, LEDGER, SAFETY):
        assert path.is_file() and path.stat().st_size > 100
    for edge in spec["network_edges"]:
        assert edge["from"] and edge["to"] and edge["source_ids"]
    print("PASS: melatonin biosynthesis sequence, circadian relay and pituitary-source distinction.")
    print("PASS: evidence provenance, qualitative-only model and safety boundaries.")

if __name__ == "__main__":
    main()
