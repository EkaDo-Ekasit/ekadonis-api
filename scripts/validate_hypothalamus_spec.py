#!/usr/bin/env python3
"""Offline structural validator for the Hypothalamus research specification."""
import json
from pathlib import Path

ROOT = Path("research/hypothalamus")
SPEC = ROOT / "SIMULATION_SPEC.json"
SCHEMA = ROOT / "PATHWAY_RECORD_SCHEMA.json"
REQUIRED_AXES = {"HPA", "HPT", "HPG", "GH_IGF1", "PROLACTIN", "NEUROHYPOPHYSIS"}
REQUIRED_ROOMS = {"M01", "M02", "M03", "M04", "M05", "M06"}
REQUIRED_LABELS = {"ANATOMY_REFERENCE", "HUMAN_EVIDENCE", "ANIMAL_MODEL", "MECHANISTIC_HYPOTHESIS", "SIMULATED", "ILLUSTRATIVE", "UNKNOWN", "HOLD"}

def main():
    spec = json.loads(SPEC.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    assert spec["module"] == "HYPOTHALAMUS"
    assert spec["mode"] == "SIMULATION_ONLY"
    assert spec["version_policy"] == "NO_VERSION"
    assert REQUIRED_AXES <= {axis["id"] for axis in spec["axes"]}
    assert REQUIRED_ROOMS == set(spec["roomRouting"])
    assert REQUIRED_LABELS == set(spec["labels"])
    assert "species_scope" in schema["required"]
    assert "evidence_state" in schema["required"]
    assert "source" in schema["required"]
    assert "limitations" in schema["required"]
    assert spec["validation"]["clinical_validation"] == "not established"
    assert "No medical diagnosis" in " ".join(spec["safeguards"])
    assert len(spec["anatomical_scope"]["nuclei"]) >= 8
    print("PASS: hypothalamus specification, axes, room routing and evidence safeguards are structurally valid.")
    print("PASS: species context, source lineage, uncertainty and clinical boundaries are present.")

if __name__ == "__main__":
    main()
