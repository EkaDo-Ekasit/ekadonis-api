"""Read-only metadata for one NEBULA folder layer; no I/O or network on import."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.631281+07:00; TIMEZONE=Asia/Bangkok
ROOT = "1co-TGPSC-Hold"
PROJECT = "NEBULA N-001"
NODE = "firmware/esp32_echo_receiver"
DEPTH = 2
CHILD_ROOMS = ["firmware/esp32_echo_receiver/include","firmware/esp32_echo_receiver/src"]
DIRECT_FILES = ["firmware/esp32_echo_receiver/README.md","firmware/esp32_echo_receiver/ROOM-SYMPHONY-REFLECTION.html","firmware/esp32_echo_receiver/ROOM-SYMPHONY-REFLECTION.md","firmware/esp32_echo_receiver/ROOM-SYMPHONY-REFLECTION.py","firmware/esp32_echo_receiver/ROOM-SYMPHONY-REFLECTION.txt","firmware/esp32_echo_receiver/ROOM-SYMPHONY-REFLECTION.tzm","firmware/esp32_echo_receiver/esp32_echo_receiver.ino","firmware/esp32_echo_receiver/platformio.ini","firmware/esp32_echo_receiver/secrets.example.h"]
VERSION = "NO_VERSION"
MODE = "SIMULATION_ONLY"
LIVE_SYNC_ENABLED = False
CONNECTOR_STATUS = {"github":"CONNECTED_BRANCH_SCOPED","outlook":"TOOLS_AVAILABLE_SCOPE_NOT_AUDITED","spotify":"NOT_CONNECTED_IN_CURRENT_SESSION","binance":"PUBLIC_MARKET_DATA_READ_ONLY","openai_platform":"TOOLS_AVAILABLE_SETUP_PENDING","supabase":"NO_LINKED_PROJECT","apple_music":"SEPARATE_CONNECTOR"}
PIPELINE = ("DISCOVER","PERMISSION","CAPTURE","PRESERVE","NORMALIZE","VALIDATE","ANALYZE","EXPORT","AUDIT")

def missing_provenance(record):
    required = ("record_id", "source_platform", "source_title", "verification", "lineage")
    return tuple(key for key in required if not record.get(key))
