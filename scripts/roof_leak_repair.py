"""N001 roof-leak service workflow validator; not a field diagnosis or authorization."""
ALLOWED_STAGES = {
    "NEW_REQUEST", "REMOTE_TRIAGE", "SITE_INSPECTION_BOOKED",
    "INSPECTION_COMPLETE", "CAUSE_UNCONFIRMED_HOLD", "QUOTE_DRAFTED",
    "WAITING_CUSTOMER_APPROVAL", "APPROVED_TO_SCHEDULE", "SCHEDULED",
    "WORK_IN_PROGRESS", "REPAIR_COMPLETE_PENDING_TEST",
    "TEST_PASSED_PENDING_HANDOVER", "CLOSED_WITH_WARRANTY_RECORD",
    "REVISIT_OR_WARRANTY_REVIEW", "CANCELLED",
}
CLOSURE_EVIDENCE = (
    "verified_cause", "approved_scope", "customer_approval_reference",
    "repair_record", "completion_photos", "water_test_result",
    "handover_reference", "warranty_terms_reference",
)
SAFETY_STOPS = {
    "lightning_or_thunderstorm", "wet_slippery_or_wind_unsafe_roof",
    "unprotected_edge_or_no_safe_access", "suspected_structural_instability",
    "suspected_asbestos_or_legacy_sheet_disturbance",
    "water_near_live_electrical_equipment",
    "unsafe_ladder_scaffold_or_fall_protection",
    "uncontrolled_public_or_occupant_access",
}


def validate_roof_job(job):
    if not isinstance(job, dict):
        return {"state": "HOLD_INVALID_JOB", "errors": ["JOB_NOT_OBJECT"]}
    errors = []
    if not isinstance(job.get("job_id"), str) or not job["job_id"].strip():
        errors.append("JOB_ID_REQUIRED")
    if job.get("stage") not in ALLOWED_STAGES:
        errors.append("UNKNOWN_JOB_STAGE")
    if job.get("synthetic") is True and job.get("evidence_label") != "SYNTHETIC_ONLY_NOT_CUSTOMER_DATA":
        errors.append("SYNTHETIC_DATA_MUST_BE_LABELLED")
    stops = set(job.get("safety_stop_conditions", []))
    if stops & SAFETY_STOPS and job.get("roof_access_started") is True:
        errors.append("ROOF_ACCESS_BLOCKED_BY_SAFETY_HOLD")
    if job.get("stage") == "CLOSED_WITH_WARRANTY_RECORD":
        evidence = job.get("closure_evidence", {})
        missing = [key for key in CLOSURE_EVIDENCE if not evidence.get(key)]
        if missing:
            errors.append("CLOSURE_EVIDENCE_MISSING:" + ",".join(missing))
        if job.get("water_test_result") not in {"PASS", "NOT_APPLICABLE_WITH_REASON"}:
            errors.append("WATER_TEST_NOT_RESOLVED")
        if job.get("water_test_result") == "NOT_APPLICABLE_WITH_REASON" and not job.get("water_test_reason"):
            errors.append("WATER_TEST_REASON_REQUIRED")
    if errors:
        return {"state": "HOLD_DATA_OR_SAFETY", "errors": errors}
    return {
        "state": "WORKFLOW_RECORD_VALIDATION_ONLY",
        "job_id": job["job_id"],
        "booking_live": False,
        "repair_authorized": False,
        "warranty_activated": False,
        "building_compliance_certified": False,
    }
