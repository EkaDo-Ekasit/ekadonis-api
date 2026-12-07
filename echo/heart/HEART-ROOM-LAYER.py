"""Read-only metadata for one NEBULA folder layer; no I/O or network on import."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.578378+07:00; TIMEZONE=Asia/Bangkok
ROOT = "1co-TGPSC-Hold"
PROJECT = "NEBULA N-001"
NODE = "echo/heart"
DEPTH = 2
CHILD_ROOMS = []
DIRECT_FILES = ["echo/heart/G01_EMT_SIGNAL_HISTORY_RUN013_2026-12-07.md","echo/heart/G01_HEART_WALL_LAYER_LINEAGE_TIME_SPACE_RUN012_2026-12-07.md","echo/heart/G01_MELA_HEART_LINEAGE_RETRIEVAL_RUN004_2026-12-07.md","echo/heart/G01_MELA_S2_HEART_LINEAGE_CROSSWALK_RUN008_2026-12-07.md","echo/heart/G01_MELA_S3_S4_HESTA_GATA6_PILOT_RUN009_2026-12-07.md","echo/heart/G01_MELA_SUBTYPE_IDENTITY_HESTA_GATA6_ACCESS_RUN007_2026-12-07.md","echo/heart/G01_MESODERM_TO_CARDIAC_CROSSWALK_RUN006_2026-12-07.md","echo/heart/G01_SLM_TO_CARDIAC_ELECTROGENESIS_RESEARCH_RUN011_2026-12-07.md","echo/heart/G01_SOLAR_CIRCADIAN_TIME_RUN014_2026-12-07.md","echo/heart/G01_sLPM_BIOTIME_TGPSC_TIME_AXIS_RUN010_2026-12-07.md","echo/heart/PLUGIN-SYMPHONY-HEART-ROOM-2026-12-07.md","echo/heart/README.md","echo/heart/ROOM-SYMPHONY-REFLECTION.html","echo/heart/ROOM-SYMPHONY-REFLECTION.md","echo/heart/ROOM-SYMPHONY-REFLECTION.py","echo/heart/ROOM-SYMPHONY-REFLECTION.txt","echo/heart/ROOM-SYMPHONY-REFLECTION.tzm","echo/heart/heartbeat.py","echo/heart/ISL1_CHROMATIN_REMODELING_CARDIAC_FATE_RUN015_2026-12-08.md"]
VERSION = "NO_VERSION"
MODE = "SIMULATION_ONLY"
LIVE_SYNC_ENABLED = False
CONNECTOR_STATUS = {"github":"CONNECTED_BRANCH_SCOPED","outlook":"TOOLS_AVAILABLE_SCOPE_NOT_AUDITED","spotify":"NOT_CONNECTED_IN_CURRENT_SESSION","binance":"PUBLIC_MARKET_DATA_READ_ONLY","openai_platform":"TOOLS_AVAILABLE_SETUP_PENDING","supabase":"NO_LINKED_PROJECT","apple_music":"SEPARATE_CONNECTOR"}
PIPELINE = ("DISCOVER","PERMISSION","CAPTURE","PRESERVE","NORMALIZE","VALIDATE","ANALYZE","EXPORT","AUDIT")

def missing_provenance(record):
    required = ("record_id", "source_platform", "source_title", "verification", "lineage")
    return tuple(key for key in required if not record.get(key))

# Appended research record pointer (metadata only)
RESEARCH_RECORDS = ["echo/heart/ISL1_CHROMATIN_REMODELING_CARDIAC_FATE_RUN015_2026-12-08.md"]
TIME_CELL_EVENT = "G01-TC-015"
TIME_CELL_SEQUENCE = "RUN015"
RESEARCH_MODE = "RESEARCH_ONLY"

LATEST_RESEARCH_EVENT = "G01-TC-016"
LATEST_RESEARCH_RECORD = "echo/heart/ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md"


## Echo Symphony append — G01-TC-016 / RUN016

- Research reconciliation: [ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md](https://github.com/EkaDo-Ekasit/ekadonis-api/blob/n001-bridge-live/echo/heart/ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md)
- Scope: external primary literature/PubMed/PMC/NCBI GEO review plus internal repository tree and heart-room records.
- 18 source records/endpoints reviewed (not 18 independent papers); 36 remains user-reported and the full bibliography is still outstanding.
- Critical correction: GSE126398 = embryo Isl1 ChIP-seq; GSE126400 = CPC Isl1 ChIP-seq; CPC ATAC = GSE81815; embryo ATAC = GSE110436.
- Mechanism correction: Baf60c is not required for the Isl1–Brg1 association in the reported co-IP experiment.
- Evidence state: RESEARCH_ONLY; no raw data reanalysis, code execution, clinical validation, workflow activation, or live synchronization claimed.

LATEST_RESEARCH_EVENT = "G01-TC-016"
LATEST_RESEARCH_RECORD = "echo/heart/ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md"


## Echo Symphony append — G01-TC-016 / RUN016

- Research record: [ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md](https://github.com/EkaDo-Ekasit/ekadonis-api/blob/n001-bridge-live/echo/heart/ISL1_CHROMATIN_EVIDENCE_RECONCILIATION_RUN016_2026-12-08.md)
- External primary literature/PubMed/PMC/NCBI GEO review plus internal GitHub tree and heart-room review.
- 18 source records/endpoints reviewed (not 18 independent papers); 36 remains user-reported; full list pending.
- GEO correction: GSE126398=embryo Isl1 ChIP-seq; GSE126400=CPC Isl1 ChIP-seq; CPC ATAC=GSE81815; embryo ATAC=GSE110436.
- Baf60c is not required for Isl1–Brg1 association in the reported co-IP experiment.
- RESEARCH_ONLY; no raw-data reanalysis, execution, clinical validation, workflow activation, or live sync claimed.
