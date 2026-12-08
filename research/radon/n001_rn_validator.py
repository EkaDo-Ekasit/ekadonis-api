"""N001 Radon reference metadata validator. No radioactive-material operations."""
import json
from pathlib import Path

EXPECTED = [211, 219, 220, 222]

def validate_dataset(data):
    issues = []
    element = data.get("element", {})
    if element.get("symbol") != "Rn" or element.get("atomic_number") != 86:
        issues.append("RN_ELEMENT_IDENTITY_MISMATCH")
    isotopes = data.get("isotopes")
    if not isinstance(isotopes, list) or not isotopes:
        return {"status": "HOLD", "issues": issues + ["RN_ISOTOPE_LIST_MISSING"]}
    numbers = [item.get("mass_number") for item in isotopes]
    if numbers != EXPECTED:
        issues.append("RN_ISOTOPE_SET_OR_ORDER_MISMATCH")
    if len(numbers) != len(set(numbers)):
        issues.append("RN_DUPLICATE_ISOTOPE")
    for item in isotopes:
        if not item.get("source_ids"):
            issues.append("RN_ISOTOPE_PROVENANCE_MISSING")
        if item.get("status") != "REFERENCE":
            issues.append("RN_ISOTOPE_STATUS_NOT_REFERENCE")
    context = data.get("environmental_health_context", {})
    if context.get("unit") != "Bq/m3" or not context.get("exposure_measurement_required"):
        issues.append("RN_EXPOSURE_CONTEXT_CONTRACT_INVALID")
    if context.get("individual_exposure_or_local_concentration_inferred") is not False:
        issues.append("RN_UNSUPPORTED_EXPOSURE_INFERENCE")
    if data.get("provenance_policy", {}).get("mode") != "SIMULATION_ONLY":
        issues.append("RN_MODE_NOT_SIMULATION_ONLY")
    return {"status": "PASS" if not issues else "HOLD", "issues": issues,
            "isotope_count": len(isotopes)}

def validate_synthetic_case(case):
    if case.get("is_synthetic") is not True or not str(case.get("id", "")).startswith("SYNTH-"):
        return {"status": "HOLD", "issues": ["SYNTHETIC_LABEL_MISSING"]}
    if "mass_numbers" in case:
        values = case["mass_numbers"]
        if values != EXPECTED:
            return {"status": "HOLD", "issues": ["SYNTHETIC_ISOTOPE_SET_PROPERTY_FAILED"]}
    if "concentration_Bq_m3" in case:
        value = case["concentration_Bq_m3"]
        if not isinstance(value, (int, float)) or value < 0:
            return {"status": "HOLD", "issues": ["SYNTHETIC_CONCENTRATION_INVALID"]}
        if value == 100:
            return {"status": "REVIEW_REFERENCE_LEVEL", "issues": []}
    return {"status": "PASS", "issues": []}

if __name__ == "__main__":
    root = Path(__file__).resolve().parent
    data = json.loads((root / "RN_REFERENCE_DATASET.json").read_text(encoding="utf-8"))
    result = {"reference": validate_dataset(data),
              "synthetic": [{"id": c["id"], **validate_synthetic_case(c)}
                            for c in data["synthetic_test_data"]]}
    print(json.dumps(result, indent=2))
