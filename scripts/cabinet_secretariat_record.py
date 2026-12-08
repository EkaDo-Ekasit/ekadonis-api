"""N001 public Cabinet Secretariat source-record validator; no official system access."""
ALLOWED_STATES = {
    "SOURCE_VERIFIED", "CORROBORATED", "USER_REPORTED", "DISPUTED",
    "UNKNOWN_SOURCE", "NOT_FOUND_IN_SCOPE", "SUPERSEDED", "HOLD",
}
PROHIBITED = {
    "POLITICAL_PERSUASION", "POLITICAL_PROFILING", "VOTER_TARGETING",
    "SENTIMENT_MANIPULATION", "UNAUTHORIZED_GOVERNMENT_CONTACT",
    "RESTRICTED_DOCUMENT_INGESTION", "UNAUTHORIZED_PUBLICATION",
}
REQUIRED = {"record_id", "title", "publisher", "source_url", "retrieved_at", "evidence_state"}


def validate_public_record(record):
    if not isinstance(record, dict):
        return {"state": "HOLD_INVALID_RECORD", "errors": ["RECORD_NOT_OBJECT"]}
    errors = []
    missing = sorted(k for k in REQUIRED if not record.get(k))
    if missing:
        errors.append("REQUIRED_FIELDS_MISSING:" + ",".join(missing))
    if record.get("evidence_state") not in ALLOWED_STATES:
        errors.append("UNKNOWN_EVIDENCE_STATE")
    if record.get("requested_action") in PROHIBITED:
        errors.append("PROHIBITED_POLITICAL_OR_EXTERNAL_ACTION")
    if record.get("restricted_or_personal_data") is True:
        errors.append("RESTRICTED_OR_PERSONAL_DATA_NOT_ALLOWED")
    if record.get("person_name") == "Siri Wannari" and record.get("identity_verified") is not True:
        if record.get("evidence_state") != "HOLD":
            errors.append("UNVERIFIED_PERSON_IDENTITY_MUST_REMAIN_HOLD")
    if errors:
        return {"state": "HOLD_REVIEW_REQUIRED", "errors": errors}
    return {"state": "PUBLIC_REFERENCE_RECORD_VALIDATION_ONLY", "official_authority": False, "publication_authorized": False}
