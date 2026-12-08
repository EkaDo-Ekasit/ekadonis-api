#!/usr/bin/env python3
"""Offline validator for NEBULA Travel Luggage metadata; no network or PII."""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
FORBIDDEN = {"passenger_name", "passport_number", "booking_reference", "home_address",
             "baggage_tag_number", "private_tracking_url", "precise_live_location",
             "lock_combination", "password", "api_secret", "access_token"}

def load(name):
    with (BASE / name).open("r", encoding="utf-8") as handle:
        return json.load(handle)

def walk_keys(value):
    if isinstance(value, dict):
        for key, child in value.items():
            yield str(key).lower()
            yield from walk_keys(child)
    elif isinstance(value, list):
        for child in value:
            yield from walk_keys(child)

def validate():
    errors = []
    manifest = load("NEBULA_TRAVEL_LUGGAGE_001.json")
    schema = load("TRAVEL_BAG_SCHEMA.json")
    rules = load("AIR_TRAVEL_RULES_TH_2026.json")
    routing = load("ROOM_ROUTING.json")
    fixtures = load("SYNTHETIC_FIXTURES.json")
    tests = load("LUGGAGE_TEST_PLAN.json")

    if manifest.get("mode") != "SIMULATION_ONLY":
        errors.append("mode must remain SIMULATION_ONLY")
    if manifest.get("version") != "NO_VERSION":
        errors.append("version must remain NO_VERSION")
    if manifest.get("runtime_activation") is not False:
        errors.append("runtime activation must be false")
    if manifest.get("account_wide_fanout") is not False:
        errors.append("account-wide fanout must be false")
    if "battery_configuration" not in schema.get("properties", {}):
        errors.append("bag schema must include battery configuration")
    if len(routing.get("project_rooms", [])) != 6:
        errors.append("routing must include six project rooms")
    if routing.get("routing_type") != "METADATA_ONLY":
        errors.append("room routing must be metadata only")
    if routing.get("human_cell_time_organ_atlas", {}).get("direct_population") is not False:
        errors.append("biological Atlas direct population must remain false")
    if fixtures.get("synthetic") is not True or fixtures.get("not_physical_measurements") is not True:
        errors.append("fixtures must be marked synthetic, not physical measurements")
    if tests.get("no_certification_claim") is not True:
        errors.append("test plan must not claim certification")

    rule_ids = {rule.get("rule_id") for rule in rules.get("rules", [])}
    required = {"TH-POWERBANK-001", "TH-SPARE-LI-001", "TH-SMART-BAG-001"}
    if not required.issubset(rule_ids):
        errors.append("Thailand battery safety rules are incomplete")

    for name in ("NEBULA_TRAVEL_LUGGAGE_001.json", "TRAVEL_BAG_SCHEMA.json",
                 "AIR_TRAVEL_RULES_TH_2026.json", "ROOM_ROUTING.json",
                 "SYNTHETIC_FIXTURES.json"):
        bad = FORBIDDEN.intersection(walk_keys(load(name)))
        if bad:
            errors.append(f"{name} contains prohibited field names: {sorted(bad)}")

    for case in fixtures.get("cases", []):
        dims = case.get("dimensions_cm", {})
        if dims and dims.get("includes_wheels_handles") is not True:
            if case.get("expected") != "REJECT_DIMENSIONS_EXCLUDE_WHEELS_HANDLES":
                errors.append(f"{case.get('case_id')} must be held/rejected when wheels/handles excluded")
    return errors

if __name__ == "__main__":
    problems = validate()
    if problems:
        raise SystemExit("\n".join(problems))
    print("NEBULA Travel Luggage metadata validation: PASS")
