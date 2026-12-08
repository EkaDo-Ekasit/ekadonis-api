"""N001 transport manifest validation; no engineering or legal verdicts."""
ALLOWED_ASSET_TYPES = {"ROAD_VEHICLE", "VEHICLE_CARGO", "FREIGHT_CONTAINER", "HOUSE_MODULE"}
ALLOWED_STATES = {
    "HOLD_MISSING_DATA",
    "READY_FOR_ENGINEERING_REVIEW",
    "REVIEWED_NOT_AUTHORIZED",
    "REJECTED_UNSAFE",
}
REQUIRED_PROVENANCE = (
    "source_document_or_measurement_file",
    "issuer_or_measurer",
    "measurement_date",
    "method_and_units",
    "asset_id",
)


def validate_transport_manifest(manifest):
    if not isinstance(manifest, dict):
        return {"state": "HOLD_INVALID_MANIFEST", "errors": ["MANIFEST_NOT_OBJECT"]}
    assets = manifest.get("assets")
    if not isinstance(assets, list):
        return {"state": "HOLD_INVALID_MANIFEST", "errors": ["ASSETS_NOT_LIST"]}
    errors = []
    seen = set()
    for asset in assets:
        if not isinstance(asset, dict):
            errors.append("ASSET_NOT_OBJECT")
            continue
        asset_id = asset.get("asset_id")
        if not isinstance(asset_id, str) or not asset_id.strip():
            errors.append("ASSET_ID_REQUIRED")
        elif asset_id in seen:
            errors.append("DUPLICATE_ASSET_ID")
        seen.add(asset_id)
        if asset.get("asset_type") not in ALLOWED_ASSET_TYPES:
            errors.append("UNKNOWN_ASSET_TYPE")
        if asset.get("state") not in ALLOWED_STATES:
            errors.append("UNKNOWN_EVIDENCE_STATE")
        if asset.get("state") in {"READY_FOR_ENGINEERING_REVIEW", "REVIEWED_NOT_AUTHORIZED"}:
            provenance = asset.get("provenance")
            if not isinstance(provenance, dict) or any(
                provenance.get(key) in (None, "") for key in REQUIRED_PROVENANCE
            ):
                errors.append("EVIDENCE_PROVENANCE_INCOMPLETE")
        if asset.get("synthetic") is True and asset.get("evidence_label") != "SYNTHETIC_ONLY_NOT_MEASURED_DATA":
            errors.append("SYNTHETIC_DATA_MUST_BE_LABELLED")
    if errors:
        return {"state": "HOLD_DATA_QUALITY", "errors": sorted(set(errors))}
    return {
        "state": "MANIFEST_VALIDATION_ONLY",
        "asset_count": len(assets),
        "asset_types": sorted({a["asset_type"] for a in assets}),
        "dispatch_authorized": False,
        "engineering_approval": False,
        "compliance_verdict": "NOT_EVALUATED",
    }
