#!/usr/bin/env python3
"""Generate EKG-inspired, data-only Echo cycles for fake nodes and rooms.

SIMULATION ONLY. No network, device access, medical measurements, or commands.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.682771+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations

import argparse
import json
import uuid
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Iterable

PROTOCOL = "ARAYA-EKG-ECHO-A"
PHASES = ("P", "Q", "R", "S", "T")
ALLOWED_STATUS = {"simulated", "held", "unknown", "missed"}


def utc_stamp(value: datetime) -> str:
    return value.astimezone(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")


def build_cycles(
    node_ids: Iterable[str],
    room_ids: Iterable[str],
    cycles: int = 1,
    start_time: datetime | None = None,
    phase_interval_ms: int = 80,
) -> list[dict]:
    """Create independent P-Q-R-S-T records for every node-room pair."""
    nodes, rooms = list(node_ids), list(room_ids)
    if not nodes or not rooms:
        raise ValueError("NODES_AND_ROOMS_REQUIRED")
    if len(set(nodes)) != len(nodes) or len(set(rooms)) != len(rooms):
        raise ValueError("DUPLICATE_NODE_OR_ROOM_ID")
    if any(not isinstance(x, str) or not x.strip() for x in nodes + rooms):
        raise ValueError("EMPTY_NODE_OR_ROOM_ID")
    if not isinstance(cycles, int) or cycles < 1 or cycles > 1000:
        raise ValueError("INVALID_CYCLE_COUNT")
    if not isinstance(phase_interval_ms, int) or phase_interval_ms < 0 or phase_interval_ms > 60000:
        raise ValueError("INVALID_PHASE_INTERVAL")
    base = start_time or datetime.now(timezone.utc)
    if base.tzinfo is None:
        raise ValueError("START_TIME_MUST_BE_TIMEZONE_AWARE")

    events: list[dict] = []
    for node in nodes:
        for room in rooms:
            for cycle_number in range(1, cycles + 1):
                cycle_id = f"{node}:{room}:C{cycle_number:06d}"
                for phase_index, phase in enumerate(PHASES):
                    timestamp = base + timedelta(
                        milliseconds=((cycle_number - 1) * len(PHASES) + phase_index) * phase_interval_ms
                    )
                    events.append({
                        "protocol": PROTOCOL,
                        "event_id": str(uuid.uuid5(uuid.NAMESPACE_URL, f"{cycle_id}:{phase}")),
                        "node_id": node,
                        "room_id": room,
                        "cycle_id": cycle_id,
                        "sequence": (cycle_number - 1) * len(PHASES) + phase_index + 1,
                        "event_time_utc": utc_stamp(timestamp),
                        "phase": phase,
                        "status": "simulated",
                        "source": "ARAYA_EKG_ECHO_SIMULATOR",
                        "evidence_ref": "SIMULATED_FIXTURE_ONLY",
                        "permission_ref": "NO_REAL_DESTINATION_PERMISSION",
                        "execution_authorized": False,
                        "note": "Synthetic software lifecycle marker; not a clinical ECG or live node pulse."
                    })
    return events


def validate_stream(events: list[dict]) -> None:
    """Validate phase order and per-node-room monotonic sequences."""
    last_sequence: dict[tuple[str, str], int] = {}
    expected_phase: dict[tuple[str, str], int] = {}
    seen_ids: set[str] = set()
    for event in events:
        required = ("protocol", "event_id", "node_id", "room_id", "cycle_id",
                    "sequence", "event_time_utc", "phase", "status", "execution_authorized")
        if not isinstance(event, dict) or any(k not in event for k in required):
            raise ValueError("MISSING_REQUIRED_FIELD")
        if event["protocol"] != PROTOCOL:
            raise ValueError("UNSUPPORTED_PROTOCOL")
        if event["execution_authorized"] is not False:
            raise ValueError("EXECUTION_MUST_REMAIN_DISABLED")
        if event["status"] not in ALLOWED_STATUS:
            raise ValueError("INVALID_STATUS")
        if event["phase"] not in PHASES:
            raise ValueError("INVALID_PHASE")
        if event["event_id"] in seen_ids:
            raise ValueError("DUPLICATE_EVENT_ID")
        seen_ids.add(event["event_id"])
        key = (event["node_id"], event["room_id"])
        sequence = event["sequence"]
        if not isinstance(sequence, int) or sequence != last_sequence.get(key, 0) + 1:
            raise ValueError("SEQUENCE_GAP_OR_REORDER")
        phase_index = expected_phase.get(key, 0)
        if event["phase"] != PHASES[phase_index]:
            raise ValueError("PHASE_ORDER_INVALID")
        expected_phase[key] = (phase_index + 1) % len(PHASES)
        last_sequence[key] = sequence
    for key, phase_index in expected_phase.items():
        if phase_index != 0:
            raise ValueError(f"INCOMPLETE_CYCLE:{key[0]}:{key[1]}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nodes", default="NODE-A,NODE-B", help="comma-separated simulated node IDs")
    parser.add_argument("--rooms", default="ROOM-ALPHA,ROOM-BETA", help="comma-separated simulated room IDs")
    parser.add_argument("--cycles", type=int, default=2)
    parser.add_argument("--phase-interval-ms", type=int, default=80)
    parser.add_argument("--output", help="optional JSONL output path; otherwise print to stdout")
    args = parser.parse_args()

    events = build_cycles(
        [x.strip() for x in args.nodes.split(",") if x.strip()],
        [x.strip() for x in args.rooms.split(",") if x.strip()],
        cycles=args.cycles,
        phase_interval_ms=args.phase_interval_ms,
    )
    validate_stream(events)
    lines = [json.dumps(item, ensure_ascii=False, sort_keys=True) for item in events]
    if args.output:
        target = Path(args.output)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text("\n".join(lines) + "\n", encoding="utf-8")
        print(json.dumps({"status": "SIMULATION_COMPLETE", "events": len(events),
                          "output": str(target), "execution_authorized": False}))
    else:
        print("\n".join(lines))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
