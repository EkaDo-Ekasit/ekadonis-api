# ECHO_TIMESTAMP: 2026-12-08 | ROOM: 03_RECEPTOR_PREPARATION
"""RECEPTOR PREPARATION: safe scaffold; no work is performed on import."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.620430+07:00; TIMEZONE=Asia/Bangkok
from dataclasses import dataclass
from pathlib import Path
from typing import Optional

ROOM_ID = "03_RECEPTOR_PREPARATION"
MODE = "SIMULATION_ONLY"
EXECUTION_STATUS = "NOT_RUN"

@dataclass(frozen=True)
class RoomRecord:
    source_path: str
    source_status: str = "USER_PROVIDED_UNVERIFIED"
    parent_event_id: Optional[str] = None


def validate_source_path(record: RoomRecord) -> bool:
    """Check only that a local file exists; do not parse or modify it."""
    return Path(record.source_path).is_file()


def hold_reason(record: RoomRecord) -> str:
    if record.source_status != "VERIFIED":
        return "SOURCE_NOT_VERIFIED"
    if not validate_source_path(record):
        return "SOURCE_FILE_MISSING"
    return "READY_FOR_EXPLICIT_NEXT_STEP"


if __name__ == "__main__":
    print({"room": ROOM_ID, "mode": MODE, "execution": EXECUTION_STATUS,
           "notice": "Scaffold only; no docking or external access performed."})
