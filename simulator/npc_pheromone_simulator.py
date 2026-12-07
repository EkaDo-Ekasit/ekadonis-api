"""Offline, deterministic NPC pheromone simulator.

This is a local simulation only. It does not call GitHub, transmit network traffic,
read credentials, execute payload instructions, or mutate source records.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.689766+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any

SCHEMA_VERSION = "npc-envelope/0.1"
SIGNAL_TYPES = {
    "DISCOVERY", "REQUEST", "RESPONSE", "ACK", "CORROBORATION", "CONFLICT",
    "WARNING", "RESOURCE", "ROUTE_HINT", "SUPERSESSION", "RETRACTION",
    "HEARTBEAT", "AUDIT",
}
EVIDENCE = {
    "SOURCE_VERIFIED", "GITHUB_OBSERVED", "USER_REPORTED", "SIMULATION_ONLY",
    "PROPOSED", "PENDING", "NOT_FOUND_IN_SCOPE", "UNKNOWN", "HOLD",
}
PERMISSIONS = {"CHECK_REQUIRED", "ALLOWED_WITHIN_SCOPE", "PERMISSION_PENDING", "DENIED"}
INTEGRITY = {"UNCHECKED", "VERIFIED", "FAILED", "HOLD"}
ID_RE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9._:-]+$")


def parse_time(value: str) -> datetime:
    """Parse an ISO-8601 timestamp and require an explicit timezone."""
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("created_at must include a timezone")
    return parsed.astimezone(timezone.utc)


def validate_signal(signal: dict[str, Any]) -> list[str]:
    """Return validation errors; intentionally conservative and dependency-free."""
    errors: list[str] = []
    required = (
        "schema_version", "signal_id", "created_at", "producer_id",
        "project_root", "project_id", "module_id", "room_id", "signal_type",
        "scope", "payload", "source_refs", "evidence_status",
        "permission_status", "integrity_status", "action_mode",
    )
    for key in required:
        if key not in signal:
            errors.append(f"missing required field: {key}")
    if errors:
        return errors
    if signal["schema_version"] != SCHEMA_VERSION:
        errors.append("unsupported schema_version")
    if not isinstance(signal["signal_id"], str) or not ID_RE.fullmatch(signal["signal_id"]):
        errors.append("invalid signal_id")
    try:
        parse_time(signal["created_at"])
    except (TypeError, ValueError):
        errors.append("created_at must be ISO-8601 with timezone")
    if signal["project_root"] != "1co-TGPSC-Hold":
        errors.append("project_root mismatch")
    if signal["project_id"] != "NEBULA_N-001":
        errors.append("project_id mismatch")
    if signal["module_id"] != "N001-NPC-001":
        errors.append("module_id mismatch")
    if signal["signal_type"] not in SIGNAL_TYPES:
        errors.append("unknown signal_type")
    if signal["scope"] not in {"LOCAL", "GLOBAL_REQUEST"}:
        errors.append("invalid scope")
    if not isinstance(signal["payload"], dict):
        errors.append("payload must be an object")
    if not isinstance(signal["source_refs"], list) or len(signal["source_refs"]) > 32:
        errors.append("source_refs must be an array of at most 32 items")
    if signal["evidence_status"] not in EVIDENCE:
        errors.append("invalid evidence_status")
    if signal["permission_status"] not in PERMISSIONS:
        errors.append("invalid permission_status")
    if signal["integrity_status"] not in INTEGRITY:
        errors.append("invalid integrity_status")
    if signal["action_mode"] != "NEVER_EXECUTE_BY_DEFAULT":
        errors.append("action_mode must be NEVER_EXECUTE_BY_DEFAULT")
    if signal["scope"] == "GLOBAL_REQUEST" and signal["permission_status"] != "ALLOWED_WITHIN_SCOPE":
        errors.append("GLOBAL_REQUEST requires ALLOWED_WITHIN_SCOPE permission")
    if "ttl_seconds" in signal and (
        not isinstance(signal["ttl_seconds"], int) or not 1 <= signal["ttl_seconds"] <= 31_536_000
    ):
        errors.append("ttl_seconds must be between 1 and 31536000")
    if "hop_count" in signal and (not isinstance(signal["hop_count"], int) or signal["hop_count"] < 0):
        errors.append("hop_count must be a non-negative integer")
    if "max_hops" in signal and (not isinstance(signal["max_hops"], int) or signal["max_hops"] < 0):
        errors.append("max_hops must be a non-negative integer")
    if "hop_count" in signal and "max_hops" in signal and signal["hop_count"] > signal["max_hops"]:
        errors.append("hop_count exceeds max_hops")
    for field in ("parent_signal_ids", "supersedes_signal_ids"):
        if field in signal and (not isinstance(signal[field], list) or len(signal[field]) > 64):
            errors.append(f"{field} must be an array of at most 64 items")
    return errors


def read_ledger(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    records = []
    with path.open("r", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                records.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"invalid ledger JSON on line {line_number}") from exc
    return records


def append_event(path: Path, event: dict[str, Any]) -> None:
    """Append one event; never rewrite or delete earlier ledger lines."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")


def process_signal(
    signal: dict[str, Any],
    ledger_path: Path,
    *,
    now: datetime | None = None,
) -> dict[str, Any]:
    """Validate, deduplicate, gate and append a single signal event."""
    now = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    records = read_ledger(ledger_path)
    errors = validate_signal(signal)
    if errors:
        result = {"event": "REJECTED", "signal_id": signal.get("signal_id"), "reasons": errors}
        append_event(ledger_path, {"record_type": "NPC_EVENT", "at": now.isoformat(), **result})
        return result

    existing_ids = {
        item.get("signal_id") for item in records
        if item.get("record_type") == "NPC_EVENT" and item.get("event") not in {"REJECTED"}
    }
    existing_deliveries = {
        item.get("delivery_id") for item in records
        if item.get("delivery_id") is not None
    }
    if signal["signal_id"] in existing_ids:
        return {"event": "DUPLICATE_SIGNAL", "signal_id": signal["signal_id"]}
    delivery_id = signal.get("delivery_id")
    if delivery_id is not None and delivery_id in existing_deliveries:
        return {"event": "DUPLICATE_DELIVERY", "signal_id": signal["signal_id"]}

    created = parse_time(signal["created_at"])
    expires = parse_time(signal["expires_at"]) if signal.get("expires_at") else None
    if expires is None and signal.get("ttl_seconds") is not None:
        expires = created + timedelta(seconds=signal["ttl_seconds"])
    if expires is not None and now >= expires:
        status = "EXPIRED"
    elif signal.get("hop_count", 0) >= signal.get("max_hops", 32) and signal.get("hop_count", 0) > 0:
        status = "HOLD_MAX_HOPS"
    elif signal["evidence_status"] in {"UNKNOWN", "HOLD", "PENDING", "NOT_FOUND_IN_SCOPE"}:
        status = "HOLD_EVIDENCE"
    elif signal["permission_status"] != "ALLOWED_WITHIN_SCOPE":
        status = "HOLD_PERMISSION"
    elif signal["integrity_status"] in {"FAILED", "HOLD"}:
        status = "HOLD_INTEGRITY"
    elif signal["scope"] == "GLOBAL_REQUEST":
        status = "HOLD_GLOBAL_REVIEW"
    else:
        status = "LOCAL_ACCEPTED"

    event = {
        "record_type": "NPC_EVENT",
        "event": status,
        "signal_id": signal["signal_id"],
        "delivery_id": delivery_id,
        "producer_id": signal["producer_id"],
        "scope": signal["scope"],
        "signal_type": signal["signal_type"],
        "created_at": signal["created_at"],
        "processed_at": now.isoformat(),
        "expires_at": expires.isoformat() if expires else None,
        "parent_signal_ids": signal.get("parent_signal_ids", []),
        "supersedes_signal_ids": signal.get("supersedes_signal_ids", []),
        "payload": signal["payload"],
        "reasons": [],
        "execution_authorized": False,
        "source_records_mutated": False,
    }
    append_event(ledger_path, event)
    return {"event": status, "signal_id": signal["signal_id"]}


def demo_signal(signal_id: str, *, now: datetime) -> dict[str, Any]:
    return {
        "schema_version": SCHEMA_VERSION,
        "signal_id": signal_id,
        "created_at": now.isoformat(),
        "producer_id": "NPC_SIMULATOR_FIXTURE",
        "project_root": "1co-TGPSC-Hold",
        "project_id": "NEBULA_N-001",
        "module_id": "N001-NPC-001",
        "room_id": "NPC-LOCAL-LAB",
        "signal_type": "DISCOVERY",
        "scope": "LOCAL",
        "payload": {"summary": "Synthetic ant-inspired coordination test event"},
        "source_refs": ["SIMULATION_FIXTURE_ONLY"],
        "evidence_status": "SIMULATION_ONLY",
        "permission_status": "ALLOWED_WITHIN_SCOPE",
        "integrity_status": "VERIFIED",
        "ttl_seconds": 3600,
        "parent_signal_ids": [],
        "supersedes_signal_ids": [],
        "delivery_id": f"delivery-{signal_id}",
        "hop_count": 0,
        "max_hops": 4,
        "action_mode": "NEVER_EXECUTE_BY_DEFAULT",
    }


def run_demo(ledger: Path, output: Path) -> dict[str, Any]:
    now = datetime(2026, 12, 7, 0, 0, tzinfo=timezone.utc)
    results = []
    for suffix in ("0001", "0002", "0003"):
        results.append(process_signal(demo_signal(f"NPC-SIM-{suffix}", now=now), ledger, now=now))
    report = {
        "module_id": "N001-NPC-001",
        "mode": "SIMULATION_ONLY",
        "results": results,
        "ledger_records": len(read_ledger(ledger)),
        "execution_authorized": False,
        "network_transmission": False,
        "credentials_accessed": False,
        "source_records_mutated": False,
    }
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true", help="write three synthetic local signals")
    parser.add_argument("--ledger", type=Path, default=Path("reports/npc/npc-ledger.jsonl"))
    parser.add_argument("--output", type=Path, default=Path("reports/npc/npc-demo-report.json"))
    args = parser.parse_args(argv)
    if not args.demo:
        parser.error("only --demo is supported; live transport is not implemented")
    report = run_demo(args.ledger, args.output)
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
