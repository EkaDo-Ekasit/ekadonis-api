"""Read-only metadata for one NEBULA folder layer; no I/O or network on import."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.673859+07:00; TIMEZONE=Asia/Bangkok
ROOT = "1co-TGPSC-Hold"
PROJECT = "NEBULA N-001"
NODE = "simulator"
DEPTH = 1
CHILD_ROOMS = []
DIRECT_FILES = ["simulator/ROOM-SYMPHONY-REFLECTION.html","simulator/ROOM-SYMPHONY-REFLECTION.md","simulator/ROOM-SYMPHONY-REFLECTION.py","simulator/ROOM-SYMPHONY-REFLECTION.txt","simulator/ROOM-SYMPHONY-REFLECTION.tzm","simulator/araya_btc_hagfish.py","simulator/araya_cardiac_cycle_echo.py","simulator/araya_cellular_life_sim.py","simulator/araya_continuous_echo_field.py","simulator/araya_echo_receiver.py","simulator/araya_ekg_echo_simulator.py","simulator/araya_hippocampus.py","simulator/araya_klotho.py","simulator/araya_neural_junctions.py","simulator/araya_respiratory_bridge.py","simulator/npc_pheromone_simulator.py","simulator/npc_versionless_engine.py"]
VERSION = "NO_VERSION"
MODE = "SIMULATION_ONLY"
LIVE_SYNC_ENABLED = False
CONNECTOR_STATUS = {"github":"CONNECTED_BRANCH_SCOPED","outlook":"TOOLS_AVAILABLE_SCOPE_NOT_AUDITED","spotify":"NOT_CONNECTED_IN_CURRENT_SESSION","binance":"PUBLIC_MARKET_DATA_READ_ONLY","openai_platform":"TOOLS_AVAILABLE_SETUP_PENDING","supabase":"NO_LINKED_PROJECT","apple_music":"SEPARATE_CONNECTOR"}
PIPELINE = ("DISCOVER","PERMISSION","CAPTURE","PRESERVE","NORMALIZE","VALIDATE","ANALYZE","EXPORT","AUDIT")

def missing_provenance(record):
    required = ("record_id", "source_platform", "source_title", "verification", "lineage")
    return tuple(key for key in required if not record.get(key))
