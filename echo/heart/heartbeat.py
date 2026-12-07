#!/usr/bin/env python3
"""Append one data-only heartbeat to the ARAYA GitHub Echo Room."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.580300+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations
from datetime import datetime, timezone
from pathlib import Path
import hashlib, json, os

ROOT = Path(__file__).resolve().parents[2]
ROOM = ROOT / "echo"
EVENTS = ROOM / "events"
INDEX = ROOM / "room-index.json"
PROTOCOL = "ARAYA-ECHO-ROOM-A"

def canonical(value: dict) -> str:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))

def digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()

def write_heartbeat() -> Path:
    index = json.loads(INDEX.read_text(encoding="utf-8"))
    if index.get("room_protocol") != PROTOCOL:
        raise ValueError("ROOM_PROTOCOL_MISMATCH")
    previous = index.get("sha256", "")
    sequence = int(index.get("sequence", 0)) + 1
    now = datetime.now(timezone.utc).replace(microsecond=0)
    stamp = now.strftime("%Y%m%dT%H%M%SZ")
    run_id = os.environ.get("GITHUB_RUN_ID", "manual")
    event = {
        "protocol": PROTOCOL,
        "sequence": sequence,
        "event_id": f"ECHO-HEART-{stamp}-{run_id}",
        "source": "GITHUB-ACTIONS-HEARTBEAT",
        "destination": "ROOM-ALL",
        "event_time": now.isoformat().replace("+00:00", "Z"),
        "payload": "ARAYA GitHub Echo heartbeat: workflow execution recorded.",
        "lineage_previous_sha256": previous,
        "execution_authorized": False,
    }
    body = canonical(event)
    checksum = digest(body)
    EVENTS.mkdir(parents=True, exist_ok=True)
    path = EVENTS / f"{event['event_id']}.json"
    if path.exists():
        raise FileExistsError("EVENT_ALREADY_EXISTS")
    path.write_text(body + "\n", encoding="utf-8")
    new_index = {
        "room_protocol": PROTOCOL,
        "room_id": index.get("room_id", "NEBULA-N001-GITHUB-ECHO"),
        "sequence": sequence,
        "event_id": event["event_id"],
        "event_path": f"echo/events/{path.name}",
        "canonical_body": body,
        "sha256": checksum,
        "previous_sha256": previous,
        "status": "HEARTBEAT_DATA_ONLY",
        "execution_authorized": False,
    }
    INDEX.write_text(json.dumps(new_index, ensure_ascii=False, indent=2) + "\n",
                     encoding="utf-8")
    print(f"APPENDED {path.relative_to(ROOT)}")
    print(f"SEQUENCE {sequence}")
    print(f"SHA256 {checksum}")
    return path

if __name__ == "__main__":
    write_heartbeat()
