"""Read-only room metadata; import performs no I/O or network actions."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.538938+07:00; TIMEZONE=Asia/Bangkok
ROOT = "1co-TGPSC-Hold"
PROJECT = "NEBULA N-001"
ROOM = "apps/nebula-model-lab/server"
VERSION = "NO_VERSION"
MODE = "SIMULATION_ONLY"
CONNECTORS = {"github":"CONNECTED_BRANCH_SCOPED","outlook":"TOOLS_AVAILABLE_SCOPE_NOT_AUDITED","spotify":"NOT_CONNECTED","binance":"PUBLIC_MARKET_DATA_READ_ONLY","openai_platform":"CONNECTION_PENDING_USER_ACTION","supabase":"NOT_CONFIGURED_NO_LINKED_PROJECT","apple_music":"SEPARATE_SERVICE"}
PIPELINE = ("DISCOVER","PERMISSION","CAPTURE","PRESERVE","NORMALIZE","VALIDATE","ANALYZE","EXPORT","AUDIT")
LIVE_SYNC_ENABLED = False

def missing_provenance(record):
    required = ("record_id","source_platform","source_title","verification","lineage")
    return tuple(k for k in required if not record.get(k))
