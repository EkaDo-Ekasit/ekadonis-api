"""Offline SPECTOR ERA observer for NPC event JSONL.

Reads an explicitly supplied event ledger and prints a summary.
No network access, GitHub API calls, credentials, scraping, or source mutation.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.694971+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations

import argparse
import json
from collections import Counter, defaultdict
from datetime import datetime
from pathlib import Path
from typing import Any

EVENT_TYPES = {
    "SIGNAL_PUBLISHED", "DISCOVERED", "CONTACTED", "RELAYED",
    "ACKNOWLEDGED", "CORROBORATED", "CONFLICT", "SUPERSEDED",
    "RETRACTED", "EXPIRED", "REJECTED", "HOLD",
}
TERMINAL_TYPES = {"RETRACTED", "EXPIRED", "REJECTED"}
REQUIRED = {
    "event_id", "event_type", "occurred_at", "observed_at",
    "signal_id", "trace_id", "span_id", "evidence_status",
    "permission_status", "integrity_status", "observer_mode",
}


def parse_dt(value: str) -> datetime:
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("timestamps must include a timezone")
    return parsed


def read_events(path: Path) -> list[dict[str, Any]]:
    events: list[dict[str, Any]] = []
    with path.open("r", encoding="utf-8") as stream:
        for line_no, line in enumerate(stream, 1):
            if not line.strip():
                continue
            try:
                event = json.loads(line)
            except json.JSONDecodeError as exc:
                raise ValueError(f"invalid JSON on line {line_no}") from exc
            missing = REQUIRED - event.keys()
            if missing:
                raise ValueError(f"line {line_no}: missing {sorted(missing)}")
            if event["event_type"] not in EVENT_TYPES:
                raise ValueError(f"line {line_no}: unsupported event_type")
            if event["observer_mode"] != "OBSERVER_ONLY":
                raise ValueError(f"line {line_no}: observer_mode must be OBSERVER_ONLY")
            parse_dt(event["occurred_at"])
            parse_dt(event["observed_at"])
            events.append(event)
    return events


def summarize(events: list[dict[str, Any]]) -> dict[str, Any]:
    counts = Counter(event["event_type"] for event in events)
    seen_ids: set[str] = set()
    duplicate_ids: list[str] = []
    per_signal: dict[str, list[dict[str, Any]]] = defaultdict(list)
    for event in events:
        event_id = event["event_id"]
        if event_id in seen_ids:
            duplicate_ids.append(event_id)
        seen_ids.add(event_id)
        per_signal[event["signal_id"]].append(event)

    contacted_actors = {
        event.get("actor_ref")
        for event in events
        if event["event_type"] == "CONTACTED" and event.get("actor_ref")
    }
    relays = [
        {
            "signal_id": event["signal_id"],
            "from": event.get("actor_ref"),
            "to": event.get("destination_ref"),
            "trace_id": event["trace_id"],
            "span_id": event["span_id"],
        }
        for event in events if event["event_type"] == "RELAYED"
    ]
    ack_latencies = []
    published_by_signal: dict[str, datetime] = {}
    for event in events:
        if event["event_type"] == "SIGNAL_PUBLISHED":
            published_by_signal.setdefault(event["signal_id"], parse_dt(event["occurred_at"]))
        elif event["event_type"] == "ACKNOWLEDGED" and event["signal_id"] in published_by_signal:
            seconds = (parse_dt(event["occurred_at"]) - published_by_signal[event["signal_id"]]).total_seconds()
            if seconds >= 0:
                ack_latencies.append(seconds)

    unresolved = 0
    for signal_events in per_signal.values():
        if not any(event["event_type"] in TERMINAL_TYPES for event in signal_events):
            unresolved += 1

    return {
        "module_id": "N001-SPECTOR-ERA-001",
        "mode": "OFFLINE_OBSERVER_ONLY",
        "event_count": len(events),
        "event_counts": dict(sorted(counts.items())),
        "distinct_contacted_actor_refs": len(contacted_actors),
        "relay_edges": relays,
        "ack_latency_seconds": ack_latencies,
        "unresolved_signal_count": unresolved,
        "duplicate_event_ids": sorted(set(duplicate_ids)),
        "network_transmission": False,
        "credentials_accessed": False,
        "source_records_mutated": False,
        "interpretation": (
            "Counts describe only the supplied ledger. Missing or incomplete feeds "
            "must be reported as UNKNOWN, not as zero."
        ),
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path, help="JSONL observer event ledger")
    args = parser.parse_args()
    events = read_events(args.ledger)
    print(json.dumps(summarize(events), ensure_ascii=False, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
