#!/usr/bin/env python3
"""Standard-library checks for NOAH research artifacts and capsule schema."""
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
schema = json.loads((ROOT / "schema/LETTER_CAPSULE.schema.2020-12.json").read_text(encoding="utf-8"))
decisions = json.loads((ROOT / "research/NOAH_CYCLE_RESEARCH_DECISIONS_NO_VERSION.json").read_text(encoding="utf-8"))
report = (ROOT / "research/NOAH_CYCLE_DEEP_RESEARCH_NO_VERSION.md").read_text(encoding="utf-8")

assert schema["$schema"].endswith("/2020-12/schema")
assert schema["type"] == "object"
assert schema["additionalProperties"] is False
required = set(schema["required"])
assert {"capsule_id", "original_title", "source_reference", "verification_state", "handling_state", "provenance"} <= required
assert "USER_PROVIDED_UNVERIFIED" in schema["properties"]["verification_state"]["enum"]
assert "UNKNOWN_SOURCE_HOLD" in schema["properties"]["verification_state"]["enum"]
assert "HOLD" in schema["properties"]["handling_state"]["enum"]
assert set(schema["properties"]["payload"]["properties"]["digest"]["properties"]["algorithm"]["enum"]) == {"sha256", "sha512"}
assert decisions["version"] == "NO_VERSION"
assert decisions["status"] == "RESEARCH_PROPOSAL_NOT_RUNTIME"
assert "No live transport" in decisions["nonclaims"]
for term in ("PROV-O", "RFC 8493", "Event sourcing", "OCFL", "NIST SP 800-207", "JSON Schema"):
    assert term in report
print("NOAH_RESEARCH_ARTIFACTS_VALID")
