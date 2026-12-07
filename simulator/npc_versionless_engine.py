"""Versionless, offline NPC coordination engine.

Append-only event processing for timestamp provenance, supersession, retraction,
independent-source corroboration, expiry, and HOLD routing. No network or credentials.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.692556+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations

import argparse
import json
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Any
from urllib.parse import urlsplit

ROOT = "1co-TGPSC-Hold"
PROJECT = "NEBULA_N-001"
MODULE = "N001-NPC-ENGINE"
NO_VERSION = "NO_VERSION"
ALLOWED_TYPES = {
    "DISCOVERY", "REQUEST", "RESPONSE", "ACK", "CORROBORATION",
    "CONFLICT", "WARNING", "RESOURCE", "ROUTE_HINT", "SUPERSESSION",
    "RETRACTION", "HEARTBEAT", "AUDIT",
}
ALLOWED_EVIDENCE = {
    "SOURCE_VERIFIED", "GITHUB_OBSERVED", "USER_REPORTED", "SIMULATION_ONLY",
    "PROPOSED", "PENDING", "NOT_FOUND_IN_SCOPE", "UNKNOWN", "HOLD",
}
ALLOWED_PERMISSION = {"CHECK_REQUIRED", "ALLOWED_WITHIN_SCOPE", "PERMISSION_PENDING", "DENIED"}


def parse_timestamp(value: str) -> datetime:
    """Parse ISO-8601 and reject timestamps without an explicit UTC offset."""
    if not isinstance(value, str):
        raise ValueError("timestamp must be a string")
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("timestamp must include an explicit timezone offset")
    return parsed.astimezone(timezone.utc)


def source_origin(ref: str) -> str:
    """Return a conservative origin key; non-URL references are not independent origins."""
    parsed = urlsplit(ref)
    if parsed.scheme not in {"http", "https"} or not parsed.hostname:
        return ""
    return parsed.hostname.lower().removeprefix("www.")


def read_events(path: Path) -> list[dict[str, Any]]:
    if not path.exists():
        return []
    events: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                events.append(json.loads(line))
            except json.JSONDecodeError as exc:
                raise ValueError(f"corrupt append-only ledger at line {line_no}") from exc
    return events


def append_event(path: Path, event: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8", newline="\n") as stream:
        stream.write(json.dumps(event, ensure_ascii=False, sort_keys=True) + "\n")


def time_state(source_time: str, discovered_at: str, received_at: str,
               ttl_seconds: int | None = None) -> dict[str, Any]:
    source = parse_timestamp(source_time)
    discovered = parse_timestamp(discovered_at)
    received = parse_timestamp(received_at)
    skew = (source - discovered).total_seconds()
    age = max(0.0, (received - source).total_seconds())
    if skew > 300:
        state = "FUTURE_CLOCK_SKEW_HOLD"
    elif ttl_seconds is not None and age > ttl_seconds:
        state = "EXPIRED"
    else:
        state = "FRESH"
    return {
        "source_timestamp": source.isoformat(),
        "discovered_at": discovered.isoformat(),
        "received_at": received.isoformat(),
        "age_seconds": int(age),
        "clock_skew_seconds": int(skew),
        "time_state": state,
    }


def process(envelope: dict[str, Any], ledger: Path,
            now: datetime | None = None) -> dict[str, Any]:
    now = (now or datetime.now(timezone.utc)).astimezone(timezone.utc)
    received_at = now.isoformat()
    events = read_events(ledger)

    required = (
        "signal_id", "created_at", "discovered_at", "producer_id", "room_id",
        "signal_type", "payload", "source_refs", "evidence_status",
        "permission_status", "action_mode",
    )
    missing = [key for key in required if key not in envelope]
    if missing:
        return {"status": "REJECTED", "reasons": [f"missing:{key}" for key in missing]}
    if envelope.get("project_root") != ROOT or envelope.get("project_id") != PROJECT:
        return {"status": "REJECTED", "reasons": ["project identity mismatch"]}
    if envelope.get("module_id") != MODULE:
        return {"status": "REJECTED", "reasons": ["module identity mismatch"]}
    if envelope["signal_type"] not in ALLOWED_TYPES:
        return {"status": "REJECTED", "reasons": ["unknown signal_type"]}
    if not isinstance(envelope["payload"], dict) or not isinstance(envelope["source_refs"], list):
        return {"status": "REJECTED", "reasons": ["payload/source_refs type mismatch"]}
    if envelope["evidence_status"] not in ALLOWED_EVIDENCE:
        return {"status": "REJECTED", "reasons": ["invalid evidence_status"]}
    if envelope["permission_status"] not in ALLOWED_PERMISSION:
        return {"status": "REJECTED", "reasons": ["invalid permission_status"]}
    if envelope["action_mode"] != "NEVER_EXECUTE_BY_DEFAULT":
        return {"status": "REJECTED", "reasons": ["execution mode forbidden"]}

    try:
        timing = time_state(
            envelope["created_at"], envelope["discovered_at"], received_at,
            envelope.get("ttl_seconds"),
        )
    except (TypeError, ValueError) as exc:
        return {"status": "REJECTED", "reasons": [str(exc)]}

    signal_id = envelope["signal_id"]
    if any(e.get("signal_id") == signal_id for e in events):
        return {"status": "DUPLICATE_SIGNAL", "signal_id": signal_id}

    status = "ACCEPTED_LOCAL"
    target_ids = envelope.get("target_signal_ids", [])
    if timing["time_state"] != "FRESH":
        status = "HOLD_TIME"
    elif envelope["evidence_status"] in {"UNKNOWN", "HOLD", "PENDING", "NOT_FOUND_IN_SCOPE"}:
        status = "HOLD_EVIDENCE"
    elif envelope["permission_status"] != "ALLOWED_WITHIN_SCOPE":
        status = "HOLD_PERMISSION"
    elif envelope.get("scope", "LOCAL") == "GLOBAL_REQUEST":
        status = "HOLD_GLOBAL_REVIEW"
    elif envelope["signal_type"] in {"SUPERSESSION", "RETRACTION", "CORROBORATION"}:
        known_ids = {e.get("signal_id") for e in events}
        if not target_ids or any(target not in known_ids for target in target_ids):
            status = "HOLD_UNKNOWN_TARGET"
        elif envelope["signal_type"] == "CORROBORATION":
            target = target_ids[0]
            original = next(e for e in events if e.get("signal_id") == target)
            origins = {
                source_origin(ref)
                for ref in list(original.get("source_refs", [])) + envelope["source_refs"]
            }
            origins.discard("")
            status = "CORROBORATED" if len(origins) >= 2 else "HOLD_INSUFFICIENT_INDEPENDENT_SOURCES"
        else:
            status = "RELATION_RECORDED"

    event = {
        "record_type": "NPC_ENGINE_EVENT",
        "policy": NO_VERSION,
        "signal_id": signal_id,
        "status": status,
        "signal_type": envelope["signal_type"],
        "project_root": ROOT,
        "project_id": PROJECT,
        "module_id": MODULE,
        "room_id": envelope["room_id"],
        "producer_id": envelope["producer_id"],
        "target_signal_ids": target_ids,
        "source_refs": envelope["source_refs"],
        "evidence_status": envelope["evidence_status"],
        "permission_status": envelope["permission_status"],
        "time": timing,
        "recorded_at": received_at,
        "payload": envelope["payload"],
        "execution_authorized": False,
        "network_transmission": False,
        "credentials_accessed": False,
        "source_records_mutated": False,
    }
    append_event(ledger, event)
    return {"status": status, "signal_id": signal_id, "time_state": timing["time_state"]}


def fixture(signal_id: str, source: str, now: datetime) -> dict[str, Any]:
    stamp = now.isoformat()
    return {
        "signal_id": signal_id, "created_at": stamp, "discovered_at": stamp,
        "producer_id": "NPC_ENGINE_TEST_FIXTURE", "project_root": ROOT,
        "project_id": PROJECT, "module_id": MODULE, "room_id": "NPC-LOCAL-LAB",
        "signal_type": "DISCOVERY", "scope": "LOCAL",
        "payload": {"note": "synthetic test fixture"},
        "source_refs": [source], "evidence_status": "SIMULATION_ONLY",
        "permission_status": "ALLOWED_WITHIN_SCOPE",
        "action_mode": "NEVER_EXECUTE_BY_DEFAULT", "ttl_seconds": 3600,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo", action="store_true")
    parser.add_argument("--ledger", type=Path, default=Path("reports/npc/versionless-engine.jsonl"))
    parser.add_argument("--output", type=Path, default=Path("reports/npc/versionless-engine-report.json"))
    args = parser.parse_args()
    if not args.demo:
        parser.error("offline synthetic --demo only; no live transport exists")
    now = datetime(2026, 12, 7, 11, 34, 24, tzinfo=timezone.utc)
    results = [
        process(fixture("NPC-ENGINE-DEMO-A", "https://alpha.example.org/a", now), args.ledger, now),
        process(fixture("NPC-ENGINE-DEMO-B", "https://beta.example.net/b", now), args.ledger, now),
    ]
    report = {
        "policy": NO_VERSION, "module_id": MODULE, "mode": "SIMULATION_ONLY",
        "timestamp_basis": "ISO-8601 UTC; source, discovery and receipt times distinct",
        "results": results, "execution_authorized": False,
        "network_transmission": False, "credentials_accessed": False,
        "source_records_mutated": False,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
