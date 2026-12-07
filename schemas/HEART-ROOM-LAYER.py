"""Read-only metadata for one NEBULA folder layer; no I/O or network on import."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.672195+07:00; TIMEZONE=Asia/Bangkok
ROOT = "1co-TGPSC-Hold"
PROJECT = "NEBULA N-001"
NODE = "schemas"
DEPTH = 1
CHILD_ROOMS = []
DIRECT_FILES = ["schemas/ROOM-SYMPHONY-REFLECTION.html","schemas/ROOM-SYMPHONY-REFLECTION.md","schemas/ROOM-SYMPHONY-REFLECTION.py","schemas/ROOM-SYMPHONY-REFLECTION.txt","schemas/ROOM-SYMPHONY-REFLECTION.tzm","schemas/araya-ekg-echo-heartbeat.schema.json","schemas/araya_btc_hagfish_event.schema.json","schemas/araya_continuous_echo_event.schema.json","schemas/araya_respiratory_bridge.schema.json","schemas/echo-event.schema.json","schemas/g01-monitoring-event.schema.json","schemas/mf_plus_mo_product_reference_register.json","schemas/mo_memory_knowledge_record.schema.json","schemas/n001_mfplus_exosomes_quinn_reference.json","schemas/tgpsc-cell-time-echo.schema.json"]
VERSION = "NO_VERSION"
MODE = "SIMULATION_ONLY"
LIVE_SYNC_ENABLED = False
CONNECTOR_STATUS = {"github":"CONNECTED_BRANCH_SCOPED","outlook":"TOOLS_AVAILABLE_SCOPE_NOT_AUDITED","spotify":"NOT_CONNECTED_IN_CURRENT_SESSION","binance":"PUBLIC_MARKET_DATA_READ_ONLY","openai_platform":"TOOLS_AVAILABLE_SETUP_PENDING","supabase":"NO_LINKED_PROJECT","apple_music":"SEPARATE_CONNECTOR"}
PIPELINE = ("DISCOVER","PERMISSION","CAPTURE","PRESERVE","NORMALIZE","VALIDATE","ANALYZE","EXPORT","AUDIT")

def missing_provenance(record):
    required = ("record_id", "source_platform", "source_title", "verification", "lineage")
    return tuple(key for key in required if not record.get(key))
