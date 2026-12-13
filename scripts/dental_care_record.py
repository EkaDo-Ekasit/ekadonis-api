"""N001 dental workflow record validator. Synthetic documentation only; not an EMR."""
ALLOWED_SERVICES = {
    "PREVENTIVE_GENERAL", "RESTORATIVE_OPERATIVE", "ENDODONTICS",
    "PERIODONTICS", "PROSTHODONTICS", "IMPLANT_SURGERY",
    "ORTHODONTICS", "ORAL_MAXILLOFACIAL_SURGERY", "PEDIATRIC_DENTISTRY",
    "GERIATRIC_SPECIAL_CARE", "ORAL_MEDICINE",
    "DIGITAL_DENTISTRY_RADIOLOGY", "EMERGENCY_DENTAL",
}
HARD_HOLDS = {
    "PRIVACY_HOLD", "IDENTITY_HOLD", "CONSENT_HOLD",
    "ALLERGY_MEDICATION_HOLD", "TOOTH_SITE_HOLD",
    "INFECTION_CONTROL_HOLD", "STERILIZATION_QUARANTINE",
    "IMAGING_JUSTIFICATION_HOLD", "CLINICIAN_SIGNOFF_HOLD",
    "REFERRAL_ACK_HOLD", "INCIDENT_HOLD",
}
PROHIBITED_ACTIONS = {
    "DIAGNOSE", "PRESCRIBE", "CALCULATE_DOSE", "INTERPRET_RADIOGRAPH",
    "RECOMMEND_TREATMENT", "EMERGENCY_TRIAGE", "ACCESS_BDMS_EMR",
    "STORE_PATIENT_DATA_PUBLICLY", "AUTO_CONSENT",
}
REQUIRED_PROCEDURE_FIELDS = {
    "clinician_signoff", "patient_identity_verified", "tooth_site_verified",
    "consent_verified", "allergy_medication_reviewed",
    "infection_control_release", "procedure_description",
}


def validate_dental_record(record):
    if not isinstance(record, dict):
        return {"state": "HOLD_INVALID_RECORD", "errors": ["RECORD_NOT_OBJECT"]}
    errors = []
    if not str(record.get("patient_ref", "")).startswith("SYN-PAT-"):
        errors.append("SYNTHETIC_PATIENT_REFERENCE_REQUIRED")
    if record.get("service_domain") not in ALLOWED_SERVICES:
        errors.append("UNKNOWN_SERVICE_DOMAIN")
    if record.get("hold_state") in HARD_HOLDS:
        errors.append("HARD_HOLD_REQUIRES_AUTHORIZED_HUMAN_REVIEW")
    if record.get("requested_action") in PROHIBITED_ACTIONS:
        errors.append("PROHIBITED_CLINICAL_OR_PRIVACY_ACTION")
    if record.get("public_repository_data") is True:
        errors.append("PATIENT_DATA_MUST_NOT_BE_STORED_IN_PUBLIC_REPOSITORY")
    if record.get("stage") == "PROCEDURE_RECORD":
        missing = sorted(k for k in REQUIRED_PROCEDURE_FIELDS if not record.get(k))
        if missing:
            errors.append("PROCEDURE_EVIDENCE_MISSING:" + ",".join(missing))
    if errors:
        return {"state": "HOLD_REVIEW_REQUIRED", "errors": errors}
    return {
        "state": "SYNTHETIC_RECORD_VALIDATION_ONLY",
        "clinical_decision": False,
        "emr_connection": False,
        "patient_care_authorized": False,
    }
