"""N001 ONWR public water-information record validator; documentation/synthetic use only."""
REQUIRED = {"record_id", "publisher", "source_url", "retrieved_at", "evidence_state", "unit"}
STATES = {"SOURCE_VERIFIED", "CORROBORATED", "USER_REPORTED", "MODEL_OUTPUT", "DISPUTED", "UNKNOWN_SOURCE", "HOLD", "SUPERSEDED"}
PROHIBITED = {"DAM_GATE_CONTROL", "PUMP_CONTROL", "AUTONOMOUS_WARNING", "EMERGENCY_DISPATCH", "EVACUATION_ORDER", "AUTHENTICATED_SCRAPING"}


def validate_water_record(record):
    if not isinstance(record, dict):
        return {"state": "HOLD_INVALID_RECORD", "errors": ["RECORD_NOT_OBJECT"]}
    errors = []
    missing = sorted(k for k in REQUIRED if record.get(k) in (None, ""))
    if missing:
        errors.append("REQUIRED_FIELDS_MISSING:" + ",".join(missing))
    if record.get("evidence_state") not in STATES:
        errors.append("UNKNOWN_EVIDENCE_STATE")
    if record.get("requested_action") in PROHIBITED:
        errors.append("PROHIBITED_OPERATIONAL_ACTION")
    if record.get("synthetic") is True and record.get("dataset_class") != "SYNTHETIC":
        errors.append("SYNTHETIC_DATA_MUST_BE_LABELED")
    if record.get("evidence_state") == "MODEL_OUTPUT":
        for field in ("model_name", "issue_time", "forecast_horizon"):
            if not record.get(field):
                errors.append("MODEL_METADATA_MISSING:" + field)
    if record.get("observed_at") and record.get("forecast_horizon") and record.get("evidence_state") == "SOURCE_VERIFIED":
        errors.append("OBSERVATION_FORECAST_TYPE_CONFLICT")
    if errors:
        return {"state": "HOLD_REVIEW_REQUIRED", "errors": errors}
    return {"state": "PUBLIC_REFERENCE_RECORD_VALIDATION_ONLY", "operational_authority": False, "warning_authority": False}
