#!/usr/bin/env python3
"""Validate the append-only NOAH portable vessel contract using stdlib only."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA = json.loads((ROOT / "NOAH_CYCLE_PORTABLE_CARRIER_NO_VERSION.json").read_text(encoding="utf-8"))

assert DATA["id"] == "N001-NOAH-CYCLE-PORTABLE-CARRIER"
assert DATA["version"] == "NO_VERSION"
assert DATA["status"] == "SIMULATION_ONLY"
assert DATA["components"]["vessel"] == "NOAH_CARRIER"
assert DATA["components"]["capsule"] == "LETTER_CAPSULE"
assert DATA["cycle"][0] == "INTAKE" and DATA["cycle"][-1] == "ARCHIVE"
assert set(DATA["room_routes"]) == {"M01", "M02", "M03", "M04", "M05", "M06"}
assert "UNKNOWN_SOURCE_HOLD" in DATA["capsule_contract"]["verification_states"]
assert "original_payload" in DATA["capsule_contract"]["immutable_fields"]
assert DATA["safety"]["no_secret_payloads"] is True
assert DATA["safety"]["no_patient_or_personal_sensitive_data"] is True
assert DATA["safety"]["no_automatic_provider_sync"] is True
assert len(DATA["example_manifest"]["capsule_ids"]) == DATA["example_manifest"]["cargo_count"]
print("NOAH_CYCLE_CONTRACT_VALID")
