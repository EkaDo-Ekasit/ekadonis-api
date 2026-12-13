"""N001 door test register validation; no laboratory compliance verdicts."""
from collections import Counter

ALLOWED_PROVINCES = {"Nonthaburi", "Bangkok", "Nakhon Pathom"}
ALLOWED_RESULTS = {"HOLD_NO_TEST_DATA", "MEASURED_PENDING_REVIEW", "REVIEWED"}
REQUIRED_MEASUREMENT_METADATA = (
    "measured_values", "acceptance_criteria", "source_file",
)


def validate_door_test_register(register):
    if not isinstance(register, dict):
        return {"state": "HOLD_INVALID_REGISTER", "errors": ["REGISTER_NOT_OBJECT"]}
    sites = register.get("sites")
    rows = register.get("site_test_records")
    catalog = register.get("test_catalog")
    if not isinstance(sites, list) or not isinstance(rows, list) or not isinstance(catalog, list):
        return {"state": "HOLD_INVALID_REGISTER", "errors": ["MISSING_COLLECTIONS"]}

    site_ids = {s.get("site_id") for s in sites if isinstance(s, dict)}
    test_codes = {t.get("test_code") for t in catalog if isinstance(t, dict)}
    errors = []
    counts = Counter()
    for row in rows:
        if not isinstance(row, dict):
            errors.append("ROW_NOT_OBJECT")
            continue
        sid, code = row.get("site_id"), row.get("test_code")
        if sid not in site_ids:
            errors.append("UNKNOWN_SITE_ID")
        if code not in test_codes:
            errors.append("UNKNOWN_TEST_CODE")
        result = row.get("result")
        if result not in ALLOWED_RESULTS:
            errors.append("UNKNOWN_RESULT_STATE")
        site = next((s for s in sites if isinstance(s, dict) and s.get("site_id") == sid), None)
        if site and site.get("province") not in ALLOWED_PROVINCES:
            errors.append("UNSUPPORTED_PROVINCE")
        if result == "HOLD_NO_TEST_DATA" and row.get("measured_values") is not None:
            errors.append("HOLD_ROW_MUST_NOT_CLAIM_MEASUREMENTS")
        if result in {"MEASURED_PENDING_REVIEW", "REVIEWED"}:
            if any(row.get(k) in (None, "") for k in REQUIRED_MEASUREMENT_METADATA):
                errors.append("MEASUREMENT_PROVENANCE_INCOMPLETE")
            if not isinstance(row.get("measured_values"), dict):
                errors.append("MEASURED_VALUES_MUST_BE_OBJECT")
        counts[(site.get("province") if site else "UNKNOWN", result)] += 1

    if errors:
        return {"state": "HOLD_DATA_QUALITY", "errors": sorted(set(errors))}
    return {
        "state": "REGISTER_VALIDATION_ONLY",
        "rows": len(rows),
        "site_count": len(site_ids),
        "counts_by_province_and_state": {
            f"{province}:{state}": count
            for (province, state), count in sorted(counts.items())
        },
        "compliance_decision": "NOT_EVALUATED",
        "certification": False,
    }
