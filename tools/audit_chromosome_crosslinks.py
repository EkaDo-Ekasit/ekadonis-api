#!/usr/bin/env python3
"""Validate the NEBULA chromosome cross-link registry without inventing mappings."""
from __future__ import annotations
import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "research" / "chromosome-crosslink" / "NEBULA_N001_CHROMOSOME_CROSSLINK_REGISTRY.json"
REQUIRED_TOP = {
    "registry_id", "project", "branch", "species", "assembly",
    "chromosome_room_inventory", "crosslink_types", "required_link_fields",
    "crosslink_records", "integrity", "status",
}
REQUIRED_LINK = {
    "link_id", "parent_ids", "source_accession_or_uri", "source_file_path",
    "source_file_sha256", "species", "assembly_name", "assembly_accession",
    "chromosome_accession_or_name", "coordinate_system", "start", "end",
    "strand", "feature_type", "assay", "evidence_class", "method",
    "source_publication", "retrieval_timestamp", "review_status",
}
SHA256_RE = re.compile(r"^[0-9a-f]{64}$")

def validate(data: dict[str, Any]) -> dict[str, Any]:
    missing = sorted(REQUIRED_TOP - set(data))
    if missing:
        raise ValueError(f"REGISTRY_MISSING_FIELDS:{','.join(missing)}")
    rooms = data["chromosome_room_inventory"]
    if not isinstance(rooms, dict) or not isinstance(rooms.get("room_ids"), list):
        raise ValueError("INVALID_CHROMOSOME_ROOM_INVENTORY")
    if not isinstance(data["crosslink_records"], list):
        raise ValueError("CROSSLINK_RECORDS_MUST_BE_LIST")
    records = data["crosslink_records"]
    if not records and rooms.get("status") != "NOT_INVENTORIED_HOLD":
        raise ValueError("EMPTY_MAPPING_MUST_REMAIN_HOLD")
    for i, rec in enumerate(records):
        miss = sorted(REQUIRED_LINK - set(rec))
        if miss:
            raise ValueError(f"LINK_{i}_MISSING_FIELDS:{','.join(miss)}")
        if not SHA256_RE.fullmatch(str(rec["source_file_sha256"])):
            raise ValueError(f"LINK_{i}_INVALID_SOURCE_SHA256")
        if not isinstance(rec["start"], int) or not isinstance(rec["end"], int):
            raise ValueError(f"LINK_{i}_COORDINATES_NOT_INTEGER")
        if rec["start"] < 0 or rec["end"] <= rec["start"]:
            raise ValueError(f"LINK_{i}_INVALID_INTERVAL")
        if rec["coordinate_system"] not in {"BED_0_BASED_HALF_OPEN", "GFF_GTF_1_BASED_CLOSED"}:
            raise ValueError(f"LINK_{i}_UNKNOWN_COORDINATE_SYSTEM")
        if rec["evidence_class"] == "UNKNOWN_HOLD" and rec["review_status"] != "HOLD":
            raise ValueError(f"LINK_{i}_UNKNOWN_EVIDENCE_CANNOT_BE_ACCEPTED")
    return {
        "status": "SCHEMA_PASS_MAPPING_HOLD" if not records else "SCHEMA_PASS_RECORDS_PRESENT_REVIEW_REQUIRED",
        "registry_id": data["registry_id"],
        "crosslink_record_count": len(records),
        "chromosome_room_inventory_status": rooms.get("status"),
        "execution_authorized": False,
    }

def main() -> int:
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    result = validate(data)
    print(json.dumps(result, sort_keys=True))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
