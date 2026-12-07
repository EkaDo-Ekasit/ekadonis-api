"""Read-only metadata for one NEBULA folder layer; no I/O or network on import."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.569373+07:00; TIMEZONE=Asia/Bangkok
ROOT = "1co-TGPSC-Hold"
PROJECT = "NEBULA N-001"
NODE = "docs/portable"
DEPTH = 2
CHILD_ROOMS = []
DIRECT_FILES = ["docs/portable/NEBULA_MULTI_PLATFORM_KNOWLEDGE_NETWORK.md","docs/portable/ROOM-SYMPHONY-REFLECTION.html","docs/portable/ROOM-SYMPHONY-REFLECTION.md","docs/portable/ROOM-SYMPHONY-REFLECTION.py","docs/portable/ROOM-SYMPHONY-REFLECTION.txt","docs/portable/ROOM-SYMPHONY-REFLECTION.tzm","docs/portable/nebula_multi_platform_manifest.json"]
VERSION = "NO_VERSION"
MODE = "SIMULATION_ONLY"
LIVE_SYNC_ENABLED = False
CONNECTOR_STATUS = {"github":"CONNECTED_BRANCH_SCOPED","outlook":"TOOLS_AVAILABLE_SCOPE_NOT_AUDITED","spotify":"NOT_CONNECTED_IN_CURRENT_SESSION","binance":"PUBLIC_MARKET_DATA_READ_ONLY","openai_platform":"TOOLS_AVAILABLE_SETUP_PENDING","supabase":"NO_LINKED_PROJECT","apple_music":"SEPARATE_CONNECTOR"}
PIPELINE = ("DISCOVER","PERMISSION","CAPTURE","PRESERVE","NORMALIZE","VALIDATE","ANALYZE","EXPORT","AUDIT")

def missing_provenance(record):
    required = ("record_id", "source_platform", "source_title", "verification", "lineage")
    return tuple(key for key in required if not record.get(key))
