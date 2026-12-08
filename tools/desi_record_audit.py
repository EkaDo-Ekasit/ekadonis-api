"""Read-only structural validator for NEBULA DESI JSONL record manifests."""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from urllib.parse import urlparse

REQUIRED = {"source_id", "release", "product", "evidence_status", "source_url"}
RELEASES = {"EDR", "DR1", "DR2", "UNKNOWN"}
EVIDENCE = {"SOURCE_VERIFIED", "DATA_OBSERVED", "DERIVED", "INFERRED", "DISPUTED", "UNKNOWN", "HOLD"}
SPECTRAL_TYPES = {"GALAXY", "QSO", "STAR", "UNKNOWN"}


def validate_record(record: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(record, dict):
        return ["record must be a JSON object"]
    missing = sorted(REQUIRED - record.keys())
    if missing:
        errors.append("missing required fields: " + ", ".join(missing))
    if record.get("release") not in RELEASES:
        errors.append("release must be EDR, DR1, DR2, or UNKNOWN")
    if record.get("evidence_status") not in EVIDENCE:
        errors.append("invalid evidence_status")
    url = record.get("source_url")
    parsed = urlparse(url) if isinstance(url, str) else None
    if not parsed or parsed.scheme != "https" or not parsed.netloc:
        errors.append("source_url must be an absolute HTTPS URL")
    if "redshift" in record and (
        not isinstance(record["redshift"], (int, float))
        or isinstance(record["redshift"], bool)
        or record["redshift"] < 0
    ):
        errors.append("redshift must be a non-negative number")
    if "redshift_warning" in record and (
        not isinstance(record["redshift_warning"], int)
        or isinstance(record["redshift_warning"], bool)
        or record["redshift_warning"] < 0
    ):
        errors.append("redshift_warning must be a non-negative integer")
    if "spectral_type" in record and record["spectral_type"] not in SPECTRAL_TYPES:
        errors.append("invalid spectral_type")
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
    return {"records_checked": checked, "valid": not errors, "errors": errors,
            "network_access": False, "repository_mutation": False}


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("jsonl", type=Path, help="local JSONL metadata manifest")
    args = parser.parse_args()
    result = audit_jsonl(args.jsonl)
    print(json.dumps(result, indent=2))
    return 0 if result["valid"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
