"""Read-only metadata for one NEBULA folder layer; no I/O or network on import."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.547059+07:00; TIMEZONE=Asia/Bangkok
ROOT = "1co-TGPSC-Hold"
PROJECT = "NEBULA N-001"
NODE = "archive/account-echo"
DEPTH = 2
CHILD_ROOMS = []
DIRECT_FILES = ["archive/account-echo/ACCOUNT-WIDE-ECHO-CONSOLIDATION-2026-12-06.md","archive/account-echo/ACCOUNT-WIDE-ECHO-UPDATE-2026-12-06-REV2.md","archive/account-echo/ACCOUNT-WIDE-PLUGIN-SYMPHONY-ECHO-2026-12-07.md","archive/account-echo/ACCOUNT-WIDE-SYSTEM-UPDATE-2026-12-06.md","archive/account-echo/ROOM-SYMPHONY-REFLECTION.html","archive/account-echo/ROOM-SYMPHONY-REFLECTION.md","archive/account-echo/ROOM-SYMPHONY-REFLECTION.py","archive/account-echo/ROOM-SYMPHONY-REFLECTION.txt","archive/account-echo/ROOM-SYMPHONY-REFLECTION.tzm"]
VERSION = "NO_VERSION"
MODE = "SIMULATION_ONLY"
LIVE_SYNC_ENABLED = False
CONNECTOR_STATUS = {"github":"CONNECTED_BRANCH_SCOPED","outlook":"TOOLS_AVAILABLE_SCOPE_NOT_AUDITED","spotify":"NOT_CONNECTED_IN_CURRENT_SESSION","binance":"PUBLIC_MARKET_DATA_READ_ONLY","openai_platform":"TOOLS_AVAILABLE_SETUP_PENDING","supabase":"NO_LINKED_PROJECT","apple_music":"SEPARATE_CONNECTOR"}
PIPELINE = ("DISCOVER","PERMISSION","CAPTURE","PRESERVE","NORMALIZE","VALIDATE","ANALYZE","EXPORT","AUDIT")

def missing_provenance(record):
    required = ("record_id", "source_platform", "source_title", "verification", "lineage")
    return tuple(key for key in required if not record.get(key))
