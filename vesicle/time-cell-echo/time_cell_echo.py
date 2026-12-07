#!/usr/bin/env python3
"""Portable, offline Time-Cell Echo ledger. Python standard library only."""
from __future__ import annotations

import argparse
import hashlib
import json
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

CAPSULE_ID = "TIME-CELL-ECHO-VESICLE"
ZERO_HASH = "0" * 64
PERMISSIONS = {"HOLD", "APPROVED", "REJECTED"}
STATES = {"SIMULATION_ONLY", "RECEIVED", "VALIDATED", "IMPORTED", "EXPIRED"}


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="microseconds").replace("+00:00", "Z")


def canonical_bytes(event: dict[str, Any]) -> bytes:
    body = {k: v for k, v in event.items() if k != "event_hash"}
    return json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def digest(event: dict[str, Any]) -> str:
    return hashlib.sha256(canonical_bytes(event)).hexdigest()


def read_ledger(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    rows = []
    for line_no, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
        if not line.strip():
            continue
        try:
            rows.append(json.loads(line))
        except json.JSONDecodeError as exc:
            raise ValueError(f"invalid JSON on line {line_no}: {exc}") from exc
    return rows


def verify_events(events: list[dict[str, Any]]) -> tuple[bool, str]:
    previous = ZERO_HASH
    for expected_sequence, event in enumerate(events, 1):
        if event.get("capsule_id") != CAPSULE_ID:
            return False, f"line {expected_sequence}: unknown capsule_id"
        if event.get("sequence") != expected_sequence:
            return False, f"line {expected_sequence}: sequence mismatch"
        if event.get("permission") not in PERMISSIONS:
            return False, f"line {expected_sequence}: invalid permission"
        if event.get("state") not in STATES:
            return False, f"line {expected_sequence}: invalid state"
        if event.get("previous_hash") != previous:
            return False, f"line {expected_sequence}: previous_hash mismatch"
        actual = digest(event)
        if event.get("event_hash") != actual:
            return False, f"line {expected_sequence}: event_hash mismatch"
        previous = actual
    return True, f"verified {len(events)} event(s)"


def create_event(events: list[dict[str, Any]], source: str, scope: str,
                 message: str, permission: str = "HOLD",
                 source_time: str | None = None, ttl_seconds: int | None = None) -> dict[str, Any]:
    if permission not in PERMISSIONS:
        raise ValueError(f"permission must be one of {sorted(PERMISSIONS)}")
    if not source.strip() or not scope.strip():
        raise ValueError("source and scope must be non-empty")
    ok, detail = verify_events(events)
    if not ok:
        raise ValueError(f"refusing append: existing ledger failed verification: {detail}")
    event: dict[str, Any] = {
        "capsule_id": CAPSULE_ID,
        "event_id": str(uuid.uuid4()),
        "sequence": len(events) + 1,
        "source": source,
        "source_time": source_time,
        "observed_at": utc_now(),
        "recorded_at": utc_now(),
        "scope": scope,
        "permission": permission,
        "state": "SIMULATION_ONLY" if permission == "HOLD" else "RECEIVED",
        "message": message[:4096],
        "ttl_seconds": ttl_seconds,
        "previous_hash": events[-1]["event_hash"] if events else ZERO_HASH,
    }
    event["event_hash"] = digest(event)
    return event


def append_event(path: Path, event: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(event, sort_keys=True, ensure_ascii=False) + "\n")


def main() -> int:
    parser = argparse.ArgumentParser(description="Offline Time-Cell Echo ledger")
    sub = parser.add_subparsers(dest="command", required=True)
    create = sub.add_parser("create", help="append one event; default permission HOLD")
    create.add_argument("--ledger", required=True)
    create.add_argument("--source", required=True)
    create.add_argument("--scope", required=True)
    create.add_argument("--message", required=True)
    create.add_argument("--permission", choices=sorted(PERMISSIONS), default="HOLD")
    create.add_argument("--source-time")
    create.add_argument("--ttl-seconds", type=int)
    verify = sub.add_parser("verify", help="verify sequence and SHA-256 chain")
    verify.add_argument("--ledger", required=True)
    args = parser.parse_args()
    path = Path(args.ledger)

    if args.command == "verify":
        ok, detail = verify_events(read_ledger(path))
        print(("PASS: " if ok else "HOLD: ") + detail)
        return 0 if ok else 2

    events = read_ledger(path)
    event = create_event(events, args.source, args.scope, args.message,
                         args.permission, args.source_time, args.ttl_seconds)
    append_event(path, event)
    print(json.dumps({"event_id": event["event_id"], "sequence": event["sequence"],
                      "event_hash": event["event_hash"], "permission": event["permission"]},
                     ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
