"""Metadata-only helper for GLU; no network or execution side effects."""
ROOM_CODE="GLU"
ROOM_NAME="Glutamic acid"
STATUS="SIMULATION_ONLY"
def room_manifest():
    return {"code": ROOM_CODE, "name": ROOM_NAME, "status": STATUS,
            "preservation": "ADD_MORE_NEVER_ERASE", "payloads": [],
            "integrity": "NOT_COMPUTED", "external_sync": "NOT_CONNECTED"}
if __name__ == "__main__":
    print(room_manifest())
