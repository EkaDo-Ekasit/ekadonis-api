"""Read-only validator for NEBULA Hippocampus memory JSONL manifests.

This validates metadata structure only. It does not verify truth, identity,
source authenticity, permission grants, retention compliance or scientific claims.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from urllib.parse import urlparse

REQUIRED = {"memory_id", "memory_type", "source_id", "evidence_status", "privacy_class", "recorded_time"}
MEMORY_TYPES = {"EPISODIC", "SEMANTIC", "SPATIAL", "PROCEDURAL", "SOURCE"}
EVIDENCE = {"USER_PROVIDED", "SOURCE_VERIFIED", "DATA_OBSERVED", "DERIVED", "INFERRED", "DISPUTED", "UNKNOWN", "HOLD"}
PRIVACY = {"PUBLIC", "INTERNAL", "PRIVATE", "SENSITIVE"}


def validate_record(record: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(record, dict):
        return ["record must be a JSON object"]
    missing = sorted(REQUIRED - record.keys())
    if missing:
        errors.append("missing required fields: " + ", ".join(missing))
        return errors
    if not isinstance(record["memory_id"], str) or not record["memory_id"].strip():
        errors.append("memory_id must be a non-empty string")
    if record["memory_type"] not in MEMORY_TYPES:
        errors.append("invalid memory_type")
    if record["evidence_status"] not in EVIDENCE:
        errors.append("invalid evidence_status")
    if record["privacy_class"] not in PRIVACY:
        errors.append("invalid privacy_class")
    if not isinstance(record["source_id"], str) or not record["source_id"].strip():
        errors.append("source_id must be a non-empty string")
    if not isinstance(record["recorded_time"], str) or not record["recorded_time"].strip():
        errors.append("recorded_time must be a non-empty string")
    url = record.get("source_url")
    if url is not None:
        parsed = urlparse(url) if isinstance(url, str) else None
        if not parsed or parsed.scheme != "https" or not parsed.netloc:
            errors.append("source_url must be an absolute HTTPS URL or null")
    for field in ("entities", "relations"):
        if field in record and not isinstance(record[field], list):
            errors.append(f"{field} must be an array")
    if record.get("evidence_status") == "INFERRED" and not record.get("confidence_basis"):
        errors.append("INFERRED records require confidence_basis")
    if record.get("privacy_class") == "SENSITIVE" and record.get("permission_scope") == "PUBLIC":
        errors.append("SENSITIVE records cannot declare PUBLIC permission_scope")
    return errors


def audit_jsonl(path: Path) -> dict:
    checked = 0
    errors: list[dict] = []
    with path.open("r", encoding="utf-8") as handle:
        for line_number, line in enumerate(handle, 1):
            if not line.strip():
                continue
            checked += 1
            try:
                record = json.loads(line)
            except json.JSONDecodeError as exc:
                errors.append({"line": line_number, "errors": [f"invalid JSON: {exc.msg}"]})
                continue
            issues = validate_record(record)
            if issues:
                errors.append({"line": line_number, "errors": issues})
    return {
        "records_checked": checked,
        "valid": not errors,
        "errors": errors,
        "network_access": False,
        "repository_mutation": False,
        "personal_data_ingestion": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jsonl", type=Path, help="local JSONL memory metadata manifest")
    args = parser.parse_args()
    result = audit_jsonl(args.jsonl)
    print(json.dumps(result, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
