#!/usr/bin/env python3
"""Validate the N001 Time Awareness conceptual manifest; stdlib only."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "research" / "time-awareness" / "N001_TIME_AWARENESS_MODEL.json"
EXPECTED_ROOMS = {
    "M01", "M02", "M03", "M04", "M05", "M06"
}


def validate_model(model):
    errors = []
    if model.get("record_id") != "N001-TIME-AWARENESS-001":
        errors.append("record_id must remain stable")
    if model.get("policy") != "NO_VERSION":
        errors.append("policy must be NO_VERSION")
    if model.get("mode") != "SIMULATION_ONLY":
        errors.append("mode must remain SIMULATION_ONLY")
    if model.get("change_rule") != "ADD_MORE_NEVER_ERASE":
        errors.append("change_rule must preserve append-only lineage")

    statement = model.get("source_statement", {})
    if statement.get("language") != "th" or not statement.get("text"):
        errors.append("the original Thai statement must be preserved")
    if statement.get("interpretation_status") != "WORKING_INTERPRETATION_ONLY":
        errors.append("interpretation must remain explicitly provisional")

    concepts = model.get("concepts", {})
    sati = concepts.get("sati", {})
    if "AI sentience" not in sati.get("non_claims", []):
        errors.append("sati must not be represented as AI sentience")
    jhana = concepts.get("jhana", {})
    if jhana.get("mapping_status") != "ANALOGY_ONLY_NOT_A_TRADITIONAL_JHANA_STAGE_MAPPING":
        errors.append("jhana mapping must remain analogy-only")
    if not jhana.get("non_claims"):
        errors.append("jhana non-claims must be explicit")

    insight = concepts.get("insight", {})
    if insight.get("default_status") != "UNVERIFIED_HOLD" or insight.get("automatic_action") is not False:
        errors.append("intuition must remain unverified and non-executing")

    clock = model.get("clock_contract", {})
    if clock.get("canonical_storage_timezone") != "UTC":
        errors.append("canonical storage timezone must remain UTC")
    if clock.get("local_display_timezone") != "Asia/Bangkok":
        errors.append("local display timezone must remain Asia/Bangkok")
    if clock.get("compare_monotonic_values_across_hosts") is not False:
        errors.append("monotonic values must not be compared across hosts")
    if clock.get("maximum_future_clock_skew_seconds") != 300:
        errors.append("existing future-skew threshold must remain 300 seconds")

    focus = model.get("focus_rhythm", {})
    if focus.get("user_controlled") is not True:
        errors.append("focus rhythm must remain user-controlled")
    for key in ("automatic_state_inference", "biometric_or_camera_capture",
                "microphone_capture", "automatic_nudging"):
        if focus.get(key) is not False:
            errors.append(f"{key} must remain false")

    gate = model.get("time_gate_reference", {})
    if gate.get("scalar") != "11.67" or gate.get("unit") is not None:
        errors.append("the 11.67 scalar must remain separate and unit-unknown")
    if gate.get("status") != "UNIT_UNKNOWN_HOLD":
        errors.append("the scalar must remain UNIT_UNKNOWN_HOLD")

    event = model.get("event_contract", {})
    if event.get("default_action_mode") != "NEVER_EXECUTE_BY_DEFAULT":
        errors.append("events must never execute by default")

    routes = model.get("room_routes", [])
    room_ids = {route.get("room_id") for route in routes}
    if room_ids != EXPECTED_ROOMS or len(routes) != 6:
        errors.append("exactly the six M01-M06 reference routes must be present")
    if any(route.get("automatic_write") is not False or
           route.get("automatic_broadcast") is not False for route in routes):
        errors.append("room routes must remain metadata-only without fanout")

    safety = model.get("safety", {})
    for key in ("simulation_only", "no_runtime_activation",
                "no_private_data_ingestion", "no_personal_health_or_biometric_data",
                "no_credential_or_token_storage", "no_automatic_external_messages",
                "no_automatic_room_fanout", "human_review_required_for_insight"):
        if safety.get(key) is not True:
            errors.append(f"safety invariant {key} must be true")

    return errors


def main():
    model = json.loads(MODEL_PATH.read_text(encoding="utf-8"))
    errors = validate_model(model)
    if errors:
        for error in errors:
            print(f"FAIL: {error}")
        return 1
    print("PASS: N001 Time Awareness manifest and safety invariants are structurally valid.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
