"""N001 forklift record validator; not an engineering calculator or lift authorization."""
ALLOWED_EQUIPMENT = {
    "WAREHOUSE_FORKLIFT", "SIDE_LOADER", "COUNTERBALANCE_FORKLIFT",
    "TELEHANDLER", "INDUSTRIAL_FORKLIFT", "ROUGH_TERRAIN_FORKLIFT",
    "WALKIE_STACKER", "ORDER_PICKER", "REACH_TRUCK", "REACH_STACKER",
    "OTHER_POWERED_FORKLIFT", "MANUAL_PALLET_TRUCK", "OTHER_NON_POWERED_DEVICE",
}
HOLD_FLAGS = {
    "missing_or_illegible_oem_data_plate", "missing_capacity_chart",
    "unknown_load_mass_or_centre_of_gravity", "capacity_or_attachment_mismatch",
    "damaged_or_unstable_load", "safety_critical_truck_defect",
    "operator_training_not_evidenced", "unsafe_floor_or_gradient",
    "unprotected_dock_edge", "pedestrian_route_not_segregated",
    "blind_travel_without_controls", "overhead_obstruction",
    "unapproved_attachment", "person_under_elevated_load",
    "attempt_to_carry_person_on_forks", "weather_outside_oem_limits",
}
REQUIRED_EVIDENCE = (
    "oem_capacity_chart_reference", "actual_load_mass_kg",
    "mass_source", "load_centre_mm", "centre_of_gravity_source",
    "floor_capacity_evidence", "operator_training_evidence",
    "pre_use_inspection_reference", "lift_plan_reference",
)


def validate_forklift_job(job):
    if not isinstance(job, dict):
        return {"state": "HOLD_INVALID_JOB", "errors": ["JOB_NOT_OBJECT"]}
    errors = []
    if not isinstance(job.get("job_id"), str) or not job["job_id"].strip():
        errors.append("JOB_ID_REQUIRED")
    if job.get("equipment_type") not in ALLOWED_EQUIPMENT:
        errors.append("UNKNOWN_EQUIPMENT_TYPE")
    if job.get("synthetic") is True and job.get("evidence_label") != "SYNTHETIC_ONLY_NOT_MEASURED_DATA":
        errors.append("SYNTHETIC_DATA_MUST_BE_LABELLED")
    flags = set(job.get("safety_hold_conditions", []))
    if flags & HOLD_FLAGS and job.get("lift_started") is True:
        errors.append("LIFT_BLOCKED_BY_SAFETY_HOLD")
    if job.get("stage") in {"READY_TO_LIFT", "LIFT_IN_PROGRESS", "COMPLETED"}:
        evidence = job.get("evidence", {})
        missing = [key for key in REQUIRED_EVIDENCE if not evidence.get(key)]
        if missing:
            errors.append("LIFT_EVIDENCE_MISSING:" + ",".join(missing))
    if job.get("stage") == "COMPLETED" and job.get("post_lift_stability_check") is not True:
        errors.append("POST_LIFT_STABILITY_CHECK_REQUIRED")
    if errors:
        return {"state": "HOLD_DATA_OR_SAFETY", "errors": errors}
    return {
        "state": "RECORD_VALIDATION_ONLY",
        "job_id": job["job_id"],
        "truck_actuation_live": False,
        "lift_authorized": False,
        "operator_certified": False,
        "legal_compliance_certified": False,
    }
