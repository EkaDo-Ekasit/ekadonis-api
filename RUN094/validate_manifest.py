#!/usr/bin/env python3
"""Validate the RUN094 distributed NEBULA routing manifest; no network access."""
import json
import sys
from pathlib import Path

EXPECTED_ROOMS = {"R01", "R02", "R03", "R04", "R05", "R06"}
REQUIRED_FALSE = {
    "biological_action", "wet_lab_operation", "biological_release",
    "patient_identifiable_data", "network_flooding", "unauthorized_access",
}

def validate(data):
    assert data.get("master_board") == "NS-TC-000001"
    assert data.get("run") == "RUN094"
    assert data.get("layout") == "DISTRIBUTED_REPOSITORIES_WITH_SINGLE_MASTER_IDENTITY"
    assert data.get("storage") == "APPEND_ONLY"
    assert data.get("bio_simulation_only") is True
    assert data.get("no_fabricated_data") is True
    rooms = data.get("rooms")
    assert isinstance(rooms, list) and {r.get("id") for r in rooms} == EXPECTED_ROOMS
    assert len(rooms) == len(EXPECTED_ROOMS), "duplicate or missing room IDs"
    safety = data.get("safety", {})
    assert all(safety.get(key) is False for key in REQUIRED_FALSE)
    governance = data.get("governance", {})
    assert governance.get("merge_requires_human_approval") is True
    assert governance.get("deployment_requires_human_approval") is True
    assert governance.get("external_writes_disabled") is True
    return True

def main():
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).with_name("distributed-map.json")
    data = json.loads(path.read_text(encoding="utf-8"))
    validate(data)
    print("RUN094 manifest valid: 6 rooms; append-only; simulation-only; guarded writes.")

if __name__ == "__main__":
    main()
