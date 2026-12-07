"""Offline metadata validator only; no network, docking, or file writes."""
from dataclasses import dataclass
CAPSULE_ID = "NPC-NEBULA-ECHO-FULL-CONSOLIDATION-PORTABLE-2026-12-08-v2"
MODE = "SIMULATION_ONLY"
@dataclass(frozen=True)
class RoomRecord:
    room: str
    source_status: str = "USER_PROVIDED_UNVERIFIED"
    execution_status: str = "NOT_EXECUTED"
def validate(record: RoomRecord) -> list[str]:
    issues=[]
    if not record.room.strip(): issues.append("room name required")
    if record.source_status != "USER_PROVIDED_UNVERIFIED": issues.append("source review required")
    if record.execution_status != "NOT_EXECUTED": issues.append("execution claim needs evidence")
    return issues
if __name__ == "__main__":
    print({"capsule": CAPSULE_ID, "mode": MODE, "issues": validate(RoomRecord("05-protein-environment-cphmd"))})
