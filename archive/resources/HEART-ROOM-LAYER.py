"""Read-only metadata for one NEBULA folder layer; no I/O or network on import."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.551169+07:00; TIMEZONE=Asia/Bangkok
ROOT = "1co-TGPSC-Hold"
PROJECT = "NEBULA N-001"
NODE = "archive/resources"
DEPTH = 2
CHILD_ROOMS = []
DIRECT_FILES = ["archive/resources/NEBULA-N001-TGPSC-ROOT-PREPARATION-1917-2026-12-06.txt","archive/resources/NS-TC-000001-OMNI-MAX-UNIFIED-ASSEMBLED.privacy-safe.txt","archive/resources/NS-TC-000001-SEQ112.privacy-safe.txt","archive/resources/NS-TC-ASSEMBLED-001.txt","archive/resources/ROOM-SYMPHONY-REFLECTION.html","archive/resources/ROOM-SYMPHONY-REFLECTION.md","archive/resources/ROOM-SYMPHONY-REFLECTION.py","archive/resources/ROOM-SYMPHONY-REFLECTION.txt","archive/resources/ROOM-SYMPHONY-REFLECTION.tzm","archive/resources/TGPSC-PRE_MASS_CELL-BOOT_SEQUENCE-2026-12-06.txt","archive/resources/TGPSC-PRE_MASS_CELL-START-1915-2026-12-06.txt","archive/resources/TGPSC-PRE_MASS_CELL-T0-2026-12-06.txt","archive/resources/TGPSC-TC-PREMASS-OMNI-001.privacy-safe.txt","archive/resources/TIME_ECHO-PRE_MASS_CELL-ROOT-1920-2026-12-06.txt","archive/resources/TIME_ECHO-PRE_MASS_START_REQUEST-2026-12-06.txt"]
VERSION = "NO_VERSION"
MODE = "SIMULATION_ONLY"
LIVE_SYNC_ENABLED = False
CONNECTOR_STATUS = {"github":"CONNECTED_BRANCH_SCOPED","outlook":"TOOLS_AVAILABLE_SCOPE_NOT_AUDITED","spotify":"NOT_CONNECTED_IN_CURRENT_SESSION","binance":"PUBLIC_MARKET_DATA_READ_ONLY","openai_platform":"TOOLS_AVAILABLE_SETUP_PENDING","supabase":"NO_LINKED_PROJECT","apple_music":"SEPARATE_CONNECTOR"}
PIPELINE = ("DISCOVER","PERMISSION","CAPTURE","PRESERVE","NORMALIZE","VALIDATE","ANALYZE","EXPORT","AUDIT")

def missing_provenance(record):
    required = ("record_id", "source_platform", "source_title", "verification", "lineage")
    return tuple(key for key in required if not record.get(key))
