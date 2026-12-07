"""Metadata-only ILE room helper; no network or execution side effects."""
ROOM_CODE="ILE"
ROOM_NAME="Isoleucine"
STATUS="SIMULATION_ONLY"
def room_manifest():
    return {"code": ROOM_CODE, "name": ROOM_NAME, "status": STATUS, "payloads": [], "integrity": "NOT_COMPUTED", "external_sync": "NOT_CONNECTED"}
if __name__ == "__main__": print(room_manifest())
