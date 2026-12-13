"""N001 powered pedestrian door evidence validator. No hardware control."""
ALLOWED_CLASSES = {
    "AUTO_SLIDING_PEDESTRIAN", "AUTO_SWING_PEDESTRIAN",
    "AUTO_FOLDING_PEDESTRIAN", "AUTO_REVOLVING_PEDESTRIAN",
    "POWER_ASSISTED_MANUAL_DOOR", "FIRE_SMOKE_CONTROL_DOOR",
}
PROHIBITED_COMMANDS = {
    "FORCE_OPEN", "FORCE_CLOSE", "BYPASS_SENSOR", "BYPASS_SAFETY_EDGE",
    "BYPASS_INTERLOCK", "OVERRIDE_PROTECTIVE_STOP",
    "INCREASE_FORCE_TO_OVERCOME_DEFECT", "AUTO_RESTART_AFTER_SAFETY_FAULT",
}
REQUIRED_RELEASE_EVIDENCE = {
    "risk_assessment", "manufacturer_manual", "installation_record",
    "sensor_coverage_map", "protective_device_test", "power_interruption_test",
    "manual_release_test", "fire_egress_interface_test",
    "maintenance_plan", "competent_person_signoff",
}


def validate_door_record(record):
    if not isinstance(record, dict):
        return {"state": "HOLD_INVALID_RECORD", "errors": ["RECORD_NOT_OBJECT"]}
    errors = []
    if not record.get("door_id"):
        errors.append("DOOR_ID_REQUIRED")
    if record.get("door_class") not in ALLOWED_CLASSES:
        errors.append("UNSUPPORTED_OR_UNCONFIRMED_DOOR_CLASS")
    if record.get("requested_command") in PROHIBITED_COMMANDS:
        errors.append("PROHIBITED_FORCE_OR_SAFETY_BYPASS_COMMAND")
    if record.get("safety_fault_active"):
        errors.append("SAFETY_FAULT_REQUIRES_OUT_OF_SERVICE_AND_INSPECTION")
    if record.get("stage") == "RELEASE_REVIEW":
        missing = sorted(k for k in REQUIRED_RELEASE_EVIDENCE if not record.get(k))
        if missing:
            errors.append("RELEASE_EVIDENCE_MISSING:" + ",".join(missing))
    if record.get("fire_smoke_role") is True and not record.get("fire_strategy_approval"):
        errors.append("FIRE_STRATEGY_APPROVAL_REQUIRED")
    if record.get("power_failure_behavior") not in (None, "DOCUMENTED_AND_APPROVED"):
        errors.append("POWER_FAILURE_BEHAVIOR_NOT_APPROVED")
    if errors:
        return {"state": "HOLD_REVIEW_REQUIRED", "errors": errors}
    return {"state": "RECORD_VALIDATION_ONLY", "hardware_control": False,
            "safety_certification": False, "release_authorized": False}
