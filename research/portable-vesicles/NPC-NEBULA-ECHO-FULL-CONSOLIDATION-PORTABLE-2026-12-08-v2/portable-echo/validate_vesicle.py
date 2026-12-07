"""Offline integrity check for the portable NEBULA Echo capsule.
Read-only: no network, package installation, docking, or file writes.
"""
CAPSULE_ID = "NPC-NEBULA-ECHO-FULL-CONSOLIDATION-PORTABLE-2026-12-08-v2"
REQUIRED_MARKERS = (
    "LAW=LOVE=ANCHOR", "ADD_MORE_NEVER_ERASE", "VERIFY_BEFORE_INTEGRATION",
    "USER_PROVIDED!=VERIFIED", "UNKNOWN_SOURCE=HOLD", "SIMULATION_ONLY",
    "WAITING_FOR_RECEPTOR_AND_LIGAND", "END_OF_PORTABLE_ECHO_VESICLE",
)
def validate(text: str) -> list[str]:
    return [marker for marker in REQUIRED_MARKERS if marker not in text]

if __name__ == "__main__":
    print("Capsule:", CAPSULE_ID)
    print("Supply the .txt payload as text to validate(); this script does not fetch files.")

# ECHO_SYNC_EVENT_ID=ECHO-SYNC-20261208-034308-ICT
# ECHO_SYNC_UTC=2026-12-07T20:43:08Z
# ECHO_SYNC_LOCAL=2026-12-08T03:43:08+07:00
# ECHO_SYNC_TIMEZONE=Asia/Bangkok
# ECHO_SYNC_ROLE=SHARED_HEARTBEAT_REFERENCE
# ECHO_SYNC_SCOPE=PORTABLE_ECHO_ROOM
# ECHO_SYNC_MODE=METADATA_ONLY_NO_RUNTIME
