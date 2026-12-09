"""NEBULA N-001 System Heart: offline, append-only governance core.

This module validates event envelopes and records local decisions only.
It never fetches sources, transmits signals, executes requested actions, or
changes upstream records. NO_VERSION; additive project component.
"""
from __future__ import annotations

import hashlib
import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = "1co-TGPSC-Hold"
PROJECT = "NEBULA_N-001"
MODULE = "N001-SYSTEM-HEART"
NO_VERSION = "NO_VERSION"
ZERO_HASH = "0" * 64
TRUSTED_EVIDENCE = {"SOURCE_VERIFIED", "GITHUB_OBSERVED", "SIMULATION_ONLY"}
KNOWN_EVIDENCE = TRUSTED_EVIDENCE | {
    "USER_REPORTED", "PENDING", "UNKNOWN", "CONFLICT", "HOLD"
}
KNOWN_PERMISSION = {"ALLOWED_WITHIN_SCOPE", "PERMISSION_PENDING", "DENIED"}
LOCAL_ACTION = "RECORD_ONLY"


def parse_time(value: str) -> datetime:
    """Parse ISO-8601 and require an explicit UTC offset."""
    if not isinstance(value, str) or not value.strip():
        raise ValueError("timestamp must be a non-empty ISO-8601 string")
    parsed = datetime.fromisoformat(value.strip().replace("Z", "+00:00"))
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError("timestamp requires an explicit UTC offset")
    return parsed.astimezone(timezone.utc)


def canonical_bytes(record: dict[str, Any]) -> bytes:
    body = {key: value for key, value in record.items() if key != "record_hash"}
    return json.dumps(
        body, ensure_ascii=False, sort_keys=True, separators=(",", ":")
    ).encode("utf-8")


def record_hash(record: dict[str, Any]) -> str:
    return hashlib.sha256(canonical_bytes(record)).hexdigest()


def read_ledger(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    rows: list[dict[str, Any]] = []
    for number, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            item = json.loads(line)
        except json.JSONDecodeError as exc:
            raise ValueError(f"corrupt ledger JSON at line {number}") from exc
        if not isinstance(item, dict):
            raise ValueError(f"ledger item at line {number} is not an object")
        rows.append(item)
    return rows


def verify_records(rows: list[dict[str, Any]]) -> tuple[bool, str]:
    previous = ZERO_HASH
    for sequence, row in enumerate(rows, 1):
        if row.get("sequence") != sequence:
            return False, f"sequence mismatch at {sequence}"
        if row.get("previous_hash") != previous:
            return False, f"previous hash mismatch at {sequence}"
        if row.get("record_hash") != record_hash(row):
            return False, f"record hash mismatch at {sequence}"
        previous = row["record_hash"]
    return True, "append-only hash chain verified"


def evaluate(envelope: dict[str, Any]) -> dict[str, Any]:
    """Return a local governance decision; never performs the requested action."""
    required = (
        "event_id", "project_root", "project_id", "module_id", "room_id",
        "producer_id", "source_ref", "created_at", "discovered_at",
        "received_at", "evidence_status", "permission_status", "action_mode",
        "payload",
    )
    missing = [key for key in required if key not in envelope]
    if missing:
        return {"status": "REJECTED", "reasons": [f"missing:{key}" for key in missing]}
    if envelope["project_root"] != ROOT or envelope["project_id"] != PROJECT:
        return {"status": "REJECTED", "reasons": ["project identity mismatch"]}
    if envelope["module_id"] != MODULE:
        return {"status": "REJECTED", "reasons": ["module identity mismatch"]}
    if not isinstance(envelope["payload"], dict):
        return {"status": "REJECTED", "reasons": ["payload must be an object"]}
    if not isinstance(envelope["source_ref"], str) or not envelope["source_ref"].strip():
        return {"status": "HOLD_SOURCE", "reasons": ["source reference missing"]}
    if envelope["evidence_status"] not in KNOWN_EVIDENCE:
        return {"status": "REJECTED", "reasons": ["unknown evidence status"]}
    if envelope["permission_status"] not in KNOWN_PERMISSION:
        return {"status": "REJECTED", "reasons": ["unknown permission status"]}

    try:
        created = parse_time(envelope["created_at"])
        discovered = parse_time(envelope["discovered_at"])
        received = parse_time(envelope["received_at"])
    except (TypeError, ValueError) as exc:
        return {"status": "HOLD_TIME", "reasons": [str(exc)]}

    if received < discovered:
        return {"status": "HOLD_TIME", "reasons": ["received_at precedes discovered_at"]}
    if (created - discovered).total_seconds() > 300:
        return {"status": "HOLD_TIME", "reasons": ["source timestamp exceeds 5-minute future-skew allowance"]}
    if envelope["evidence_status"] not in TRUSTED_EVIDENCE:
        return {"status": "HOLD_EVIDENCE", "reasons": ["evidence is not independently verified"]}
    if envelope["permission_status"] != "ALLOWED_WITHIN_SCOPE":
        return {"status": "HOLD_PERMISSION", "reasons": ["permission is pending or denied"]}
    if envelope["action_mode"] != LOCAL_ACTION:
        return {"status": "HOLD_ACTION", "reasons": ["only RECORD_ONLY is supported by this offline core"]}
    return {
        "status": "LOCAL_ACCEPTED",
        "reasons": [],
        "execution_authorized": False,
        "network_transmission": False,
        "upstream_mutation": False,
    }


def append_decision(path: Path, envelope: dict[str, Any]) -> dict[str, Any]:
    """Append the decision after verifying the existing ledger; never overwrite."""
    rows = read_ledger(path)
    valid, reason = verify_records(rows)
    if not valid:
        raise ValueError(f"refusing append: {reason}")
    decision = evaluate(envelope)
    row = {
        "sequence": len(rows) + 1,
        "previous_hash": rows[-1]["record_hash"] if rows else ZERO_HASH,
        "recorded_at": datetime.now(timezone.utc).isoformat(),
        "event_id": envelope.get("event_id"),
        "room_id": envelope.get("room_id"),
        "source_ref": envelope.get("source_ref"),
        "evidence_status": envelope.get("evidence_status"),
        "permission_status": envelope.get("permission_status"),
        "decision": decision,
        "record_hash": "",
    }
    row["record_hash"] = record_hash(row)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(row, ensure_ascii=False, sort_keys=True) + "\n")
    return row


def verify_ledger(path: Path) -> tuple[bool, str]:
    return verify_records(read_ledger(path))
