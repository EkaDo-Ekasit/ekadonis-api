"""Read-only metadata for one NEBULA folder layer; no I/O or network on import."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.665292+07:00; TIMEZONE=Asia/Bangkok
ROOT = "1co-TGPSC-Hold"
PROJECT = "NEBULA N-001"
NODE = "research/bdms"
DEPTH = 2
CHILD_ROOMS = []
DIRECT_FILES = ["research/bdms/BDMS_NETWORK_DATA_AUDIT_2026-12-07.md","research/bdms/README.md","research/bdms/ROOM-SYMPHONY-REFLECTION.html","research/bdms/ROOM-SYMPHONY-REFLECTION.md","research/bdms/ROOM-SYMPHONY-REFLECTION.py","research/bdms/ROOM-SYMPHONY-REFLECTION.txt","research/bdms/ROOM-SYMPHONY-REFLECTION.tzm","research/bdms/bdms_network_facilities_3q2026.json","research/bdms/change_log.csv","research/bdms/clinic_demand_aggregate.schema.json","research/bdms/clinic_demand_synthetic_fixture.jsonl","research/bdms/facility_geospatial_queue.json","research/bdms/heart_center_coverage_60.json","research/bdms/heart_centers.json","research/bdms/heart_changes.jsonl","research/bdms/heart_snapshot.schema.json","research/bdms/heart_snapshots.jsonl","research/bdms/observations.csv","research/bdms/pheromone_flow.schema.json","research/bdms/pheromone_flow_events.jsonl","research/bdms/satellite_geo_observations.schema.json","research/bdms/satellite_layer_catalog.json","research/bdms/satellite_sources.json","research/bdms/source_registry.json"]
VERSION = "NO_VERSION"
MODE = "SIMULATION_ONLY"
LIVE_SYNC_ENABLED = False
CONNECTOR_STATUS = {"github":"CONNECTED_BRANCH_SCOPED","outlook":"TOOLS_AVAILABLE_SCOPE_NOT_AUDITED","spotify":"NOT_CONNECTED_IN_CURRENT_SESSION","binance":"PUBLIC_MARKET_DATA_READ_ONLY","openai_platform":"TOOLS_AVAILABLE_SETUP_PENDING","supabase":"NO_LINKED_PROJECT","apple_music":"SEPARATE_CONNECTOR"}
PIPELINE = ("DISCOVER","PERMISSION","CAPTURE","PRESERVE","NORMALIZE","VALIDATE","ANALYZE","EXPORT","AUDIT")

def missing_provenance(record):
    required = ("record_id", "source_platform", "source_title", "verification", "lineage")
    return tuple(key for key in required if not record.get(key))
