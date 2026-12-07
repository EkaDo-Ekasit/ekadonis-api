"""Read-only metadata for one NEBULA folder layer; no I/O or network on import."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.700513+07:00; TIMEZONE=Asia/Bangkok
ROOT = "1co-TGPSC-Hold"
PROJECT = "NEBULA N-001"
NODE = "tests"
DEPTH = 1
CHILD_ROOMS = []
DIRECT_FILES = ["tests/ROOM-SYMPHONY-REFLECTION.html","tests/ROOM-SYMPHONY-REFLECTION.md","tests/ROOM-SYMPHONY-REFLECTION.py","tests/ROOM-SYMPHONY-REFLECTION.txt","tests/ROOM-SYMPHONY-REFLECTION.tzm","tests/device_bridge.test.mjs","tests/test_araya_btc_hagfish.py","tests/test_araya_cardiac_cycle_echo.py","tests/test_araya_cellular_life_sim.py","tests/test_araya_continuous_echo_field.py","tests/test_araya_ekg_echo_simulator.py","tests/test_araya_hippocampus.py","tests/test_araya_klotho.py","tests/test_araya_neural_junctions.py","tests/test_araya_respiratory_bridge.py","tests/test_araya_sim.py","tests/test_capability_audit.py","tests/test_echo_receiver.py","tests/test_npc_pheromone_simulator.py","tests/test_npc_versionless_engine.py","tests/test_tgpsc_cell_time_echo.py"]
VERSION = "NO_VERSION"
MODE = "SIMULATION_ONLY"
LIVE_SYNC_ENABLED = False
CONNECTOR_STATUS = {"github":"CONNECTED_BRANCH_SCOPED","outlook":"TOOLS_AVAILABLE_SCOPE_NOT_AUDITED","spotify":"NOT_CONNECTED_IN_CURRENT_SESSION","binance":"PUBLIC_MARKET_DATA_READ_ONLY","openai_platform":"TOOLS_AVAILABLE_SETUP_PENDING","supabase":"NO_LINKED_PROJECT","apple_music":"SEPARATE_CONNECTOR"}
PIPELINE = ("DISCOVER","PERMISSION","CAPTURE","PRESERVE","NORMALIZE","VALIDATE","ANALYZE","EXPORT","AUDIT")

def missing_provenance(record):
    required = ("record_id", "source_platform", "source_title", "verification", "lineage")
    return tuple(key for key in required if not record.get(key))
