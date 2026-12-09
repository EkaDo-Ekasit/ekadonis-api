#!/usr/bin/env python3
"""Structural safety/provenance validator for the N001 Pb-82 reference."""
import json
import sys
from pathlib import Path

PATH = Path(__file__).resolve().parents[1] / "research/elements/lead/PB82_LEAD_TOXICOLOGY_REFERENCE.json"
REQUIRED_SAFETY = {
    "NO_LEAD_EXTRACTION_OR_REFINING", "NO_SMELTING_OR_RECYCLING_INSTRUCTIONS",
    "NO_LEAD_COMPOUND_SYNTHESIS_OR_PREPARATION", "NO_EXPOSURE_GENERATION_OR_DOSE_CALCULATION",
    "NO_HOME_REMEDIATION_PROTOCOL", "NO_CHELATION_OR_TREATMENT_DOSING",
    "NO_DIAGNOSIS_FROM_SYMPTOMS_OR_SINGLE_MARKER", "NO_BIOLOGICAL_OR_CLINICAL_EXECUTION",
}
def validate(d):
    assert d["record_id"] == "N001-PB82-REF-001"
    assert d["identity"]["symbol"] == "Pb" and d["identity"]["atomic_number"] == 82
    assert d["status"] == "REFERENCE_ONLY" and d["mode"] == "SIMULATION_ONLY"
    assert d["version"] == "NO_VERSION"
    assert {"0", "+2", "+4"} <= set(d["identity"]["common_oxidation_states"])
    species = {x["species"] for x in d["species_firewall"]}
    assert {"Pb(0)", "Pb(II)", "Pb(IV)", "blood lead"} <= species
    assert "No known physiological function" in d["biological_status"]["essentiality"]
    assert "Venous whole-blood lead concentration (BLL)" == d["laboratory_reference"]["primary_exposure_biomarker"]
    assert "not" in d["laboratory_reference"]["limitations"][1].lower()
    safety = set(d["safety_exclusions"])
    assert REQUIRED_SAFETY <= safety
    sources = d["source_register"]
    assert len({x["id"] for x in sources}) == len(sources)
    assert all(x["url"].startswith("https://") for x in sources)
    for key in ("calcium", "iron", "zinc", "manganese"):
        assert key in d["homeostasis_and_crosslinks"]
    assert d["homeostasis_and_crosslinks"]["manganese"]["evidence_status"] == "UNKNOWN_HOLD"
    targets = {x["target"]: x["status"] for x in d["crosslink_targets"]}
    assert targets == {"Ca2+": "SUPPORTED", "Fe2+": "SUPPORTED", "Zn2+": "SUPPORTED", "Mn": "UNKNOWN_HOLD"}
    return 10

if __name__ == "__main__":
    try:
        data = json.loads(PATH.read_text(encoding="utf-8"))
        count = validate(data)
        print(f"PASS: {count} Pb-82 validation groups")
    except (OSError, json.JSONDecodeError, AssertionError, KeyError, TypeError) as exc:
        print(f"FAIL: {exc}", file=sys.stderr)
        raise SystemExit(1)
