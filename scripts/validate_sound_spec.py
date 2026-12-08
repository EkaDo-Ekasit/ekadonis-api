#!/usr/bin/env python3
"""Offline structural validator for Golden Sound Junction; no network or audio capture."""
import json
from pathlib import Path

ROOT = Path("research/golden-sound-junction")
SPEC = ROOT / "SIMULATION_SPEC.json"
SCHEMA = ROOT / "SOUND_RECORD_SCHEMA.json"
REQUIRED_MODULES = {"WAVEFORM", "SPECTRUM", "TIME_FREQUENCY", "ECHO_RESONANCE", "CROSS_MODAL"}
REQUIRED_LABELS = {"RECORDED", "MEASURED", "DERIVED", "SIMULATED", "ILLUSTRATIVE", "NOT_CALIBRATED", "RIGHTS_UNVERIFIED"}
REQUIRED_ROOMS = {"M01", "M02", "M03", "M04", "M05", "M06"}

def main():
    spec = json.loads(SPEC.read_text(encoding="utf-8"))
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    assert spec["module"] == "GOLDEN_SOUND_JUNCTION"
    assert spec["mode"] == "SIMULATION_ONLY"
    assert spec["version_policy"] == "NO_VERSION"
    assert REQUIRED_MODULES <= {x["id"] for x in spec["analysisModules"]}
    assert REQUIRED_LABELS == set(spec["outputLabels"])
    assert REQUIRED_ROOMS == set(spec["roomRouting"])
    assert "source_id" in schema["required"]
    assert "rights_status" in schema["required"]
    assert "evidence_state" in schema["required"]
    assert "processing_history" in schema["required"]
    assert spec["audioContract"]["units"]["sound_pressure_level"].startswith("dB SPL only")
    assert spec["validation"]["field_calibration"] == "not established"
    assert len(spec["prohibitedClaims"]) >= 5
    print("PASS: Golden Sound Junction specification and record schema are structurally valid.")
    print("PASS: provenance, rights, calibration, simulation and six-room routing safeguards are present.")

if __name__ == "__main__":
    main()
