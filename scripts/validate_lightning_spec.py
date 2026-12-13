#!/usr/bin/env python3
"""Validate the NEBULA LIGHTNING research specification; no network access."""
import json
from pathlib import Path

SPEC = Path("research/lightning-mystery/SIMULATION_SPEC.json")
REQUIRED_COMPONENTS = {
    "CLOUD_CHARGE",
    "STEPPED_LEADER",
    "STREAMER_ATTACHMENT",
    "RETURN_STROKE",
    "THUNDER_DELAY",
}
REQUIRED_LABELS = {"SIMULATED", "NOT A MEASUREMENT", "NOT A WARNING"}
FORBIDDEN_CLAIMS = {
    "predicts exact lightning strike location or time",
    "measures real atmospheric electric field",
    "detects lightning without an integrated validated sensor/network",
    "reproduces the complete physical discharge process",
}

def main():
    data = json.loads(SPEC.read_text(encoding="utf-8"))
    assert data["module"] == "NEBULA_LIGHTNING"
    assert data["mode"] == "SIMULATION_ONLY"
    assert data["version_policy"] == "NO_VERSION"
    assert set(data["outputs"]["labels"]) == REQUIRED_LABELS
    component_ids = {item["id"] for item in data["components"]}
    assert REQUIRED_COMPONENTS <= component_ids
    assert FORBIDDEN_CLAIMS <= set(data["prohibitedClaims"])
    assert set(data["roomRouting"]) == {"M01", "M02", "M03", "M04", "M05", "M06"}
    assert data["validation"]["observational_validation"] == "not yet performed"
    assert data["validation"]["physical_validation"] == "not established"
    print("PASS: lightning simulation specification is structurally valid.")
    print("PASS: simulation-only, no-version, safety labels and validation limits are present.")

if __name__ == "__main__":
    main()
