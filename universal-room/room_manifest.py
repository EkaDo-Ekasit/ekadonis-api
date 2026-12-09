#!/usr/bin/env python3
"""Dependency-free validator for NEBULA Universal Room Manifest."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path
from typing import Any

STATES = {"REGISTERED", "READ_ONLY_AUDITED", "WRITE_APPROVED", "HOLD", "DISCONNECTED"}
CONNECTORS = {
    "GMAIL", "OUTLOOK_EMAIL", "SLACK", "DATA", "BINANCE", "SKYSCANNER",
    "FLIGHT_NETWORK", "SUPABASE", "GITHUB", "VERCEL", "GOOGLE_CALENDAR",
    "APPLE_MUSIC", "SPOTIFY", "PUBLIC_EQUITY_INVESTING", "BOOKING_COM",
    "TRIP_COM", "PRODUCT_DESIGN",
}
SOURCE_KINDS = {"GITHUB_FILE", "PUBLIC_URL", "USER_PROVIDED", "DISCUSSION_THREAD", "CONNECTOR_RECORD", "UNKNOWN"}
VERIFICATIONS = {"SOURCE_VERIFIED", "GITHUB_OBSERVED", "USER_REPORTED", "PENDING", "NOT_QUERIED", "HOLD"}


def validate(manifest: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    required = {
        "schema_version", "room_id", "project", "repository", "branch", "state",
        "purpose", "authorization", "sources", "connectors", "governance",
    }
    missing = sorted(required - manifest.keys())
    if missing:
        errors.append("missing required fields: " + ", ".join(missing))
        return errors

    if manifest["schema_version"] != "1.0":
        errors.append("schema_version must be 1.0")
    if manifest["project"] != "NEBULA N-001":
        errors.append("project must be NEBULA N-001")
    if not isinstance(manifest["room_id"], str) or not re.fullmatch(r"[a-z0-9][a-z0-9._-]{2,63}", manifest["room_id"]):
        errors.append("room_id must be 3-64 lowercase letters/digits/dot/underscore/hyphen")
    if not isinstance(manifest["repository"], str) or not re.fullmatch(r"[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+", manifest["repository"]):
        errors.append("repository must be OWNER/REPOSITORY")
    if not isinstance(manifest["branch"], str) or not manifest["branch"].strip() or len(manifest["branch"]) > 255:
        errors.append("branch must be a non-empty branch/ref string")
    if manifest["state"] not in STATES:
        errors.append("state is not an allowed room state")
    if not isinstance(manifest["purpose"], str) or not manifest["purpose"].strip() or len(manifest["purpose"]) > 500:
        errors.append("purpose must be 1-500 characters")

    auth = manifest["authorization"]
    if not isinstance(auth, dict):
        errors.append("authorization must be an object")
        auth = {}
    read = auth.get("read")
    write = auth.get("write")
    scope = auth.get("scope")
    refs = auth.get("evidence_ref")
    if not isinstance(read, bool) or not isinstance(write, bool):
        errors.append("authorization.read and authorization.write must be booleans")
    if scope not in {"NONE", "ROOM_READ", "ROOM_WRITE"}:
        errors.append("authorization.scope must be NONE, ROOM_READ or ROOM_WRITE")
    if not isinstance(refs, list) or any(not isinstance(x, str) or not x.strip() for x in refs):
        errors.append("authorization.evidence_ref must be an array of non-empty strings")
    else:
        if len(refs) > 20:
            errors.append("authorization.evidence_ref may contain at most 20 entries")
    if isinstance(read, bool) and isinstance(write, bool) and isinstance(scope, str):
        if write and (not read or scope != "ROOM_WRITE" or not refs):
            errors.append("write requires read=true, ROOM_WRITE scope and evidence_ref")
        if read and not write and scope not in {"ROOM_READ", "ROOM_WRITE"}:
            errors.append("read=true requires ROOM_READ or ROOM_WRITE scope")
        if not read and not write and scope != "NONE":
            errors.append("no permissions requires NONE scope")
    if manifest["state"] == "WRITE_APPROVED" and not (write is True and scope == "ROOM_WRITE" and refs):
        errors.append("WRITE_APPROVED requires explicit room-write authorization evidence")
    if manifest["state"] == "READ_ONLY_AUDITED" and not (read is True and write is False and scope == "ROOM_READ" and refs):
        errors.append("READ_ONLY_AUDITED requires evidenced read-only authorization")
    if manifest["state"] in {"HOLD", "DISCONNECTED", "REGISTERED"} and write is True:
        errors.append("REGISTERED/HOLD/DISCONNECTED cannot carry write permission")

    sources = manifest["sources"]
    if not isinstance(sources, list) or not sources:
        errors.append("sources must be a non-empty array")
    else:
        for i, source in enumerate(sources):
            if not isinstance(source, dict):
                errors.append(f"sources[{i}] must be an object")
                continue
            if not isinstance(source.get("source_id"), str) or not source["source_id"].strip():
                errors.append(f"sources[{i}].source_id must be non-empty")
            if source.get("kind") not in SOURCE_KINDS:
                errors.append(f"sources[{i}].kind is invalid")
            if source.get("verification") not in VERIFICATIONS:
                errors.append(f"sources[{i}].verification is invalid")
            if source.get("kind") == "UNKNOWN" and source.get("verification") != "HOLD":
                errors.append(f"sources[{i}] UNKNOWN source must be HOLD")

    connectors = manifest["connectors"]
    if not isinstance(connectors, list) or any(x not in CONNECTORS for x in connectors):
        errors.append("connectors must be an array of supported connector identifiers")
    elif len(connectors) != len(set(connectors)):
        errors.append("connectors must not contain duplicates")

    gov = manifest["governance"]
    expected = {
        "mode": "SIMULATION_ONLY",
        "version": "NO_VERSION",
        "change_policy": "ADD_MORE_NEVER_ERASE",
        "unknown_source": "HOLD",
        "pdpa_zero_store": True,
    }
    if not isinstance(gov, dict):
        errors.append("governance must be an object")
    else:
        for key, value in expected.items():
            if gov.get(key) != value:
                errors.append(f"governance.{key} must equal {value!r}")

    return errors


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python room_manifest.py PATH_TO_MANIFEST.json", file=sys.stderr)
        return 2
    path = Path(argv[1])
    try:
        manifest = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"INVALID: unable to read JSON: {exc}", file=sys.stderr)
        return 2
    if not isinstance(manifest, dict):
        print("INVALID: top-level JSON value must be an object", file=sys.stderr)
        return 2
    errors = validate(manifest)
    if errors:
        print("INVALID")
        for error in errors:
            print(f"- {error}")
        return 1
    print(f"VALID: {manifest['room_id']} ({manifest['state']})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
