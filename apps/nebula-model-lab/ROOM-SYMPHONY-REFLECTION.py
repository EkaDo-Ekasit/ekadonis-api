"""Read-only metadata for the NEBULA N-001 room reflection pack.
No network, filesystem, credential, or external-service actions occur on import.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.536878+07:00; TIMEZONE=Asia/Bangkok
ROOT = "1co-TGPSC-Hold"
PROJECT = "NEBULA N-001"
ROOM = "apps/nebula-model-lab"
VERSION = "NO_VERSION"
MODE = "SIMULATION_ONLY"
CONNECTORS = {
    "github": "CONNECTED_BRANCH_SCOPED",
    "outlook_email": "TOOLS_AVAILABLE_SCOPE_NOT_AUDITED",
    "spotify": "NOT_CONNECTED",
    "binance": "PUBLIC_MARKET_DATA_READ_ONLY",
    "openai_platform": "CONNECTION_PENDING_USER_ACTION",
    "supabase": "NOT_CONFIGURED_NO_LINKED_PROJECT",
    "apple_music": "SEPARATE_ADJACENT_CONNECTOR",
}
PIPELINE = ("DISCOVER", "PERMISSION", "CAPTURE", "PRESERVE", "NORMALIZE",
            "VALIDATE", "ANALYZE", "EXPORT", "AUDIT")
POLICY = ("ADD_MORE_NEVER_ERASE", "VERIFY_BEFORE_INTEGRATION",
          "USER_PROVIDED_NOT_VERIFIED", "UNKNOWN_SOURCE_HOLD")
LIVE_SYNC_ENABLED = False

def validate_record(record):
    """Return missing required provenance keys; does not mutate input."""
    required = ("record_id", "source_platform", "source_title",
                "verification", "lineage")
    return tuple(key for key in required if not record.get(key))
