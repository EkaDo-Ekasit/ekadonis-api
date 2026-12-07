"""Metadata-only TRP room helper; no network side effects."""
ROOM_CODE="TRP"
ROOM_NAME="Tryptophan"
STATUS="SIMULATION_ONLY"
def room_manifest():
    return {"code": ROOM_CODE, "name": ROOM_NAME, "status": STATUS, "payloads": [], "integrity": "NOT_COMPUTED", "external_sync": "NOT_CONNECTED"}
if __name__ == "__main__": print(room_manifest())
