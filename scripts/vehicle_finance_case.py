"""N001 vehicle-finance record validator; not a lending or legal approval engine."""
PATHWAYS = {
    "BOT_TITLE_LOAN", "LICENSED_PAWNSHOP_PLEDGE",
    "HIRE_PURCHASE_OR_LEASING", "OTHER_COLLATERAL_OR_PRIVATE_CONTRACT",
}
HOLD_STATES = {
    "HOLD_UNLICENSED_OR_UNVERIFIED_PRODUCT",
    "HOLD_RESTRICTED_PAWNSHOP_HOURS",
    "HOLD_UNVERIFIED_OWNER_OR_AUTHORITY",
    "HOLD_STOLEN_OR_ENCUMBERED_VEHICLE",
    "HOLD_MISSING_CONSENT",
    "HOLD_UNSUPPORTED_VALUATION",
    "HOLD_UNDISCLOSED_COST_OR_RATE",
    "HOLD_AFFORDABILITY_REVIEW",
    "HOLD_UNSAFE_CUSTODY_OR_INSURANCE",
    "HOLD_PRIVACY_OR_SECURITY_INCIDENT",
}
PUBLIC_SECRET_FIELDS = {"national_id", "id_document", "vin", "chassis_number",
                        "engine_number", "plate_number", "bank_account", "precise_location"}


def validate_case(case):
    if not isinstance(case, dict):
        return {"state": "HOLD_INVALID_CASE", "errors": ["CASE_NOT_OBJECT"]}
    errors = []
    if not case.get("case_id"):
        errors.append("CASE_ID_REQUIRED")
    pathway = case.get("product_pathway")
    if pathway not in PATHWAYS:
        errors.append("PRODUCT_PATHWAY_UNCLASSIFIED")
    if case.get("synthetic") is True and case.get("evidence_label") != "SYNTHETIC_ONLY_NOT_REAL_CUSTOMER_OR_VEHICLE_DATA":
        errors.append("SYNTHETIC_DATA_MUST_BE_LABELLED")
    if case.get("public_log_fields") and PUBLIC_SECRET_FIELDS.intersection(case["public_log_fields"]):
        errors.append("PERSONAL_OR_VEHICLE_IDENTIFIERS_FORBIDDEN_IN_PUBLIC_LOG")
    if case.get("stage") in {"OFFER", "CONTRACT", "FUNDING"}:
        required = ["authorization_reference", "owner_verified", "encumbrance_checked",
                    "valuation_reference", "affordability_review_reference",
                    "compliance_approval_reference", "disclosure_reference"]
        missing = [k for k in required if not case.get(k)]
        if missing:
            errors.append("REQUIRED_EVIDENCE_MISSING:" + ",".join(missing))
    if pathway == "LICENSED_PAWNSHOP_PLEDGE":
        if not case.get("pawnshop_license_reference"):
            errors.append("PAWNSHOP_LICENSE_REQUIRED")
        if case.get("transaction_local_hour") is not None:
            hour = case["transaction_local_hour"]
            if not isinstance(hour, int) or not 0 <= hour <= 23:
                errors.append("INVALID_LOCAL_HOUR")
            elif 18 <= hour or hour < 8:
                errors.append("PAWNSHOP_RESTRICTED_HOURS_18_TO_08")
    if case.get("stage") == "CUSTODY" and not all(case.get(k) for k in (
        "legal_custody_basis_reference", "insurance_reference",
        "signed_handover_reference", "secure_storage_reference"
    )):
        errors.append("CUSTODY_EVIDENCE_INCOMPLETE")
    if set(case.get("risk_flags", [])) & HOLD_STATES:
        errors.append("RISK_HOLD_PRESENT")
    if errors:
        return {"state": "HOLD_REVIEW_REQUIRED", "errors": errors}
    return {"state": "RECORD_VALIDATION_ONLY", "live_lending": False,
            "legal_approval": False, "funding_enabled": False}


