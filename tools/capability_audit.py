#!/usr/bin/env python3
"""Validate ARAYA capability registry and Echo event metadata.

Local, read-only repository audit. No network calls, credentials, or
external actions are performed.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.714582+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "capabilities" / "registry.json"
SCHEMA = ROOT / "schemas" / "echo-event.schema.json"
REQUIRED_CAPABILITY_FIELDS = {
    "id", "name", "functions", "status", "side_effects"
}
ALLOWED_STATUSES = {
    "DOCUMENTED", "DISCOVER_AT_RUNTIME", "ADAPTER_DESIGN_ONLY",
    "PERMISSION_PENDING", "VERIFIED", "HOLD"
}


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def audit() -> list[str]:
    errors: list[str] = []
    registry = load_json(REGISTRY)
    schema = load_json(SCHEMA)

    if registry.get("protocol") != "ARAYA-CAPABILITY-ROOM-A":
        errors.append("registry protocol mismatch")
    if registry.get("mode") != "DOCUMENTATION_AND_SIMULATION_ONLY":
        errors.append("registry mode must remain documentation/simulation")
    if registry.get("runtime_boundary", {}).get("model_exportable") is not False:
        errors.append("hosted model export boundary must be explicit")
    if registry.get("runtime_boundary", {}).get("automatic_conversation_wakeup") is not False:
        errors.append("automatic conversation wakeup boundary must be explicit")

    capabilities = registry.get("capabilities")
    if not isinstance(capabilities, list) or not capabilities:
        errors.append("capabilities must be a non-empty list")
        capabilities = []

    seen_ids: set[str] = set()
    for item in capabilities:
        if not isinstance(item, dict):
            errors.append("capability entry must be an object")
            continue
        missing = REQUIRED_CAPABILITY_FIELDS - item.keys()
        if missing:
            errors.append(f"capability missing fields: {sorted(missing)}")
        cap_id = item.get("id")
        if not isinstance(cap_id, str) or not cap_id:
            errors.append("capability ID must be a non-empty string")
        elif cap_id in seen_ids:
            errors.append(f"duplicate capability ID: {cap_id}")
        else:
            seen_ids.add(cap_id)
        if item.get("status") not in ALLOWED_STATUSES:
            errors.append(f"invalid capability status for {cap_id}")
        if item.get("status") == "VERIFIED" and not item.get("verification_evidence"):
            errors.append(f"VERIFIED capability lacks evidence: {cap_id}")

    if schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
        errors.append("Echo schema draft declaration missing")
    if schema.get("properties", {}).get("protocol", {}).get("const") != "ARAYA-ECHO-ROOM-A":
        errors.append("Echo schema protocol mismatch")

    return errors


if __name__ == "__main__":
    try:
        problems = audit()
    except (OSError, json.JSONDecodeError) as exc:
        print(f"AUDIT ERROR: {exc}")
        sys.exit(2)
    if problems:
        print("CAPABILITY AUDIT: FAIL")
        for problem in problems:
            print(f"- {problem}")
        sys.exit(1)
    print("CAPABILITY AUDIT: PASS")
    print("Scope: local registry/schema metadata only; no live integrations tested.")
