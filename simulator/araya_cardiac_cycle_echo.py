"""ARAYA cardiac-cycle-inspired Echo simulator.

SIMULATION ONLY. P/QRS/T are educational ECG-inspired lifecycle markers;
EV is a software Event Verification marker, not a physiological ECG wave.
No sensors, network, devices, or real-world actions are accessed.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.676327+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations

import argparse
import json
import uuid
from datetime import datetime, timedelta, timezone
from typing import Iterable

PROTOCOL = "ARAYA-CARDIAC-CYCLE-ECHO-A"
PHASES = ("P", "QRS", "T", "EV")
NAMESPACE = uuid.UUID("a4c8ef10-0f77-4f3d-9d8d-7acb83d4f901")


def build_cycles(
    node_ids: Iterable[str],
    room_ids: Iterable[str],
    cycles: int = 1,
    start_time: datetime | None = None,
    phase_interval_ms: int = 80,
) -> list[dict]:
    nodes, rooms = list(node_ids), list(room_ids)
    if not nodes or not rooms or any(not x.strip() for x in nodes + rooms):
        raise ValueError("node_ids and room_ids must be non-empty")
    if len(set(nodes)) != len(nodes) or len(set(rooms)) != len(rooms):
        raise ValueError("node_ids and room_ids must be unique")
    if cycles < 1 or phase_interval_ms < 0:
        raise ValueError("cycles must be >= 1 and interval must be >= 0")

    origin = start_time or datetime.now(timezone.utc)
    if origin.tzinfo is None:
        raise ValueError("start_time must be timezone-aware")
    events = []
    for node in nodes:
        for room in rooms:
            sequence = 0
            for cycle_no in range(1, cycles + 1):
                cycle_id = f"{node}:{room}:C{cycle_no:06d}"
                for phase_index, phase in enumerate(PHASES):
                    sequence += 1
                    timestamp = origin + timedelta(
                        milliseconds=(sequence - 1) * phase_interval_ms
                    )
                    identity = f"{PROTOCOL}|{node}|{room}|{cycle_no}|{phase}"
                    events.append({
                        "protocol": PROTOCOL,
                        "event_id": str(uuid.uuid5(NAMESPACE, identity)),
                        "node_id": node,
                        "room_id": room,
                        "cycle_id": cycle_id,
                        "sequence": sequence,
                        "timestamp": timestamp.astimezone(timezone.utc).isoformat(),
                        "phase": phase,
                        "status": "simulated",
                        "evidence_label": "USER_PROVIDED",
                        "execution_authorized": False,
                        "source": "synthetic_simulator",
                        "note": {
                            "P": "Atrial activation marker (educational analogy)",
                            "QRS": "Ventricular activation marker (educational analogy)",
                            "T": "Ventricular recovery marker (educational analogy)",
                            "EV": "Software event verification and cycle record",
                        }[phase],
                    })
    return events


def validate_stream(events: list[dict]) -> list[str]:
    errors, seen = [], set()
    grouped: dict[tuple[str, str], list[dict]] = {}
    for index, event in enumerate(events):
        for field in ("event_id", "node_id", "room_id", "cycle_id", "sequence",
                      "timestamp", "phase", "execution_authorized"):
            if field not in event:
                errors.append(f"event[{index}] missing {field}")
        if event.get("protocol") != PROTOCOL:
            errors.append(f"event[{index}] invalid protocol")
        if event.get("phase") not in PHASES:
            errors.append(f"event[{index}] invalid phase")
        if event.get("execution_authorized") is not False:
            errors.append(f"event[{index}] execution must remain false")
        event_id = event.get("event_id")
        if event_id in seen:
            errors.append(f"event[{index}] duplicate event_id")
        seen.add(event_id)
        grouped.setdefault((event.get("node_id"), event.get("room_id")), []).append(event)

    for key, stream in grouped.items():
        ordered = sorted(stream, key=lambda item: item.get("sequence", -1))
        sequences = [item.get("sequence") for item in ordered]
        if sequences != list(range(1, len(ordered) + 1)):
            errors.append(f"{key} sequence is not contiguous")
        phases = [item.get("phase") for item in ordered]
        if len(phases) % len(PHASES) or any(
            phases[i:i + len(PHASES)] != list(PHASES)
            for i in range(0, len(phases), len(PHASES))
        ):
            errors.append(f"{key} has incomplete or out-of-order cycles")
    return errors


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--nodes", default="NODE-01,NODE-02")
    parser.add_argument("--rooms", default="ARAYA-ECHO,GITHUB-ECHO")
    parser.add_argument("--cycles", type=int, default=2)
    parser.add_argument("--interval-ms", type=int, default=80)
    parser.add_argument("--output", help="Optional JSONL output path")
    args = parser.parse_args()
    events = build_cycles(
        args.nodes.split(","), args.rooms.split(","), args.cycles,
        phase_interval_ms=args.interval_ms,
    )
    errors = validate_stream(events)
    if errors:
        raise SystemExit("\n".join(errors))
    lines = [json.dumps(event, ensure_ascii=False) for event in events]
    if args.output:
        with open(args.output, "w", encoding="utf-8") as handle:
            handle.write("\n".join(lines) + "\n")
    else:
        print("\n".join(lines))


if __name__ == "__main__":
    main()
