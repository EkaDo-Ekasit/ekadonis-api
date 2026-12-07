"""ARAYA neural-junction simulator: DENDRITE -> SYNAPSE -> AXON.

SIMULATION ONLY. No hardware, network, biological tissue, or real commands.
Every route is explicit, permission-gated, traceable, and data-only.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.687158+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations
import argparse
import json
import uuid
from datetime import datetime, timezone
from typing import Iterable

PROTOCOL = "ARAYA-NEURAL-JUNCTION-A"
NAMESPACE = uuid.UUID("b7f5a1d2-4d4c-4f0b-a1c8-3b9e8d1f620a")
STAGES = ("DENDRITE", "SYNAPSE", "AXON")

def build_junctions(connections: Iterable[dict], timestamp: datetime | None = None) -> list[dict]:
    """Build three linked records for each explicitly declared connection."""
    origin = timestamp or datetime.now(timezone.utc)
    if origin.tzinfo is None:
        raise ValueError("timestamp must be timezone-aware")
    events, seen = [], set()
    for index, link in enumerate(connections):
        required = ("connection_id", "source", "destination", "channel")
        if any(not str(link.get(k, "")).strip() for k in required):
            raise ValueError(f"connection[{index}] missing connection identity/source/destination/channel")
        cid = str(link["connection_id"])
        if cid in seen:
            raise ValueError(f"duplicate connection_id: {cid}")
        seen.add(cid)
        source, destination, channel = (str(link[k]) for k in ("source", "destination", "channel"))
        for sequence, stage in enumerate(STAGES, 1):
            identity = f"{PROTOCOL}|{cid}|{stage}"
            events.append({
                "protocol": PROTOCOL,
                "event_id": str(uuid.uuid5(NAMESPACE, identity)),
                "connection_id": cid,
                "sequence": sequence,
                "stage": stage,
                "source": source,
                "destination": destination,
                "channel": channel,
                "input_ref": f"{cid}:DENDRITE" if stage != "DENDRITE" else None,
                "validation": {
                    "DENDRITE": "CAPTURED_AS_UNTRUSTED",
                    "SYNAPSE": "SOURCE_PERMISSION_SCHEMA_AND_SEQUENCE_CHECK",
                    "AXON": "FORWARDED_DATA_ONLY_AFTER_GATE",
                }[stage],
                "status": "simulated",
                "evidence_label": "USER_PROVIDED",
                "permission_granted": False,
                "execution_authorized": False,
                "timestamp": origin.astimezone(timezone.utc).isoformat(),
            })
    return events

def validate_junctions(events: list[dict]) -> list[str]:
    errors, ids, groups = [], set(), {}
    for i, event in enumerate(events):
        for key in ("event_id", "connection_id", "sequence", "stage", "source",
                    "destination", "channel", "execution_authorized", "permission_granted"):
            if key not in event:
                errors.append(f"event[{i}] missing {key}")
        if event.get("protocol") != PROTOCOL:
            errors.append(f"event[{i}] invalid protocol")
        if event.get("stage") not in STAGES:
            errors.append(f"event[{i}] invalid stage")
        if event.get("execution_authorized") is not False or event.get("permission_granted") is not False:
            errors.append(f"event[{i}] permission/execution gate must remain false")
        if event.get("event_id") in ids:
            errors.append(f"event[{i}] duplicate event_id")
        ids.add(event.get("event_id"))
        groups.setdefault(event.get("connection_id"), []).append(event)
    for cid, stream in groups.items():
        stream = sorted(stream, key=lambda x: x.get("sequence", -1))
        if [x.get("sequence") for x in stream] != [1, 2, 3]:
            errors.append(f"{cid} sequence incomplete or duplicated")
        if [x.get("stage") for x in stream] != list(STAGES):
            errors.append(f"{cid} stage order invalid")
        if len({(x.get("source"), x.get("destination"), x.get("channel")) for x in stream}) != 1:
            errors.append(f"{cid} route identity changed midstream")
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--connections", default="NODE-01>ARAYA-ECHO:INTERNAL,NODE-02>GITHUB-ECHO:HTTPS")
    parser.add_argument("--output")
    args = parser.parse_args()
    connections = []
    for item in args.connections.split(","):
        route, channel = item.split(":", 1)
        source, destination = route.split(">", 1)
        connections.append({"connection_id": f"LINK-{len(connections)+1:03d}",
                            "source": source, "destination": destination, "channel": channel})
    events = build_junctions(connections)
    errors = validate_junctions(events)
    if errors:
        raise SystemExit("\n".join(errors))
    output = "\n".join(json.dumps(e, ensure_ascii=False) for e in events) + "\n"
    if args.output:
        with open(args.output, "w", encoding="utf-8") as f:
            f.write(output)
    else:
        print(output, end="")

if __name__ == "__main__":
    main()
