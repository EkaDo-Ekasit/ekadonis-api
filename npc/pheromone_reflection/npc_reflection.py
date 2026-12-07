#!/usr/bin/env python3
"""Parse and validate a TGPSC NPC reflection capsule (offline, no network).\n\nResearch crosswalk: ant multimodal cues; SOCIAL_SIGNAL/PRIVATE_CONTEXT;\nA2A and MCP are future adapter candidates only, never live by implication.\n"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.641184+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations
import argparse
import json
from pathlib import Path

REQUIRED = {
    "ROOT", "PROJECT", "MODULE", "MODE", "VERSION_POLICY",
    "SIGNAL_SCOPE", "EVIDENCE_STATUS", "PERMISSION_STATUS",
    "ACTION_MODE", "SOURCE_REF", "PAYLOAD"
}
ALLOWED = REQUIRED | {"TIMESTAMP", "PARENT", "STATUS", "NOTES", "RESEARCH_REF", "COMMUNICATION_MODEL", "INTEROPERABILITY", "END"}
SAFE_MODES = {"SIMULATION_ONLY"}
SAFE_ACTIONS = {"NEVER_EXECUTE_BY_DEFAULT"}
SAFE_SCOPES = {"LOCAL", "GLOBAL_REQUEST"}
SAFE_EVIDENCE = {
    "SOURCE_VERIFIED", "GITHUB_OBSERVED", "USER_REPORTED",
    "SIMULATION_ONLY", "PROPOSED", "PENDING",
    "NOT_FOUND_IN_SCOPE", "UNKNOWN", "HOLD"
}
SAFE_PERMISSION = {
    "CHECK_REQUIRED", "ALLOWED_WITHIN_SCOPE",
    "PERMISSION_PENDING", "DENIED"
}

def parse_capsule(text: str) -> dict[str, str]:
    values: dict[str, str] = {}
    for line_no, raw in enumerate(text.splitlines(), 1):
        line = raw.strip()
        if not line or line.startswith("#") or line.startswith(";"):
            continue
        if "=" not in line:
            raise ValueError(f"line {line_no}: expected KEY=VALUE")
        key, value = line.split("=", 1)
        key, value = key.strip(), value.strip()
        if key not in ALLOWED:
            raise ValueError(f"line {line_no}: unknown key {key!r}")
        if key in values:
            raise ValueError(f"line {line_no}: duplicate key {key!r}")
        values[key] = value
    missing = sorted(REQUIRED - values.keys())
    if missing:
        raise ValueError("missing required fields: " + ", ".join(missing))
    return values

def validate(values: dict[str, str]) -> list[str]:
    errors = []
    if values["ROOT"] != "1co-TGPSC-Hold":
        errors.append("ROOT mismatch")
    if values["PROJECT"] != "NEBULA_N-001":
        errors.append("PROJECT mismatch")
    if values["MODULE"] != "N001-NPC-001":
        errors.append("MODULE mismatch")
    if values["MODE"] not in SAFE_MODES:
        errors.append("MODE must remain SIMULATION_ONLY")
    if values["VERSION_POLICY"] != "NO_VERSION":
        errors.append("VERSION_POLICY must remain NO_VERSION")
    if values["SIGNAL_SCOPE"] not in SAFE_SCOPES:
        errors.append("invalid SIGNAL_SCOPE")
    if values["EVIDENCE_STATUS"] not in SAFE_EVIDENCE:
        errors.append("invalid EVIDENCE_STATUS")
    if values["PERMISSION_STATUS"] not in SAFE_PERMISSION:
        errors.append("invalid PERMISSION_STATUS")
    if values["ACTION_MODE"] not in SAFE_ACTIONS:
        errors.append("ACTION_MODE must prohibit execution")
    return errors

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("capsule", type=Path, help="path to .tzm text capsule")
    args = parser.parse_args()
    values = parse_capsule(args.capsule.read_text(encoding="utf-8"))
    errors = validate(values)
    report = {
        "record_type": "NPC_REFLECTION_VALIDATION",
        "status": "VALID_FOR_SIMULATION_REVIEW" if not errors else "HOLD",
        "fields": values,
        "errors": errors,
        "network_transmission": False,
        "credentials_accessed": False,
        "execution_authorized": False,
        "source_records_mutated": False,
    }
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0 if not errors else 2

if __name__ == "__main__":
    raise SystemExit(main())
