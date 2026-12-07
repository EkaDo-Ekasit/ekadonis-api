"""ARG room helper; safe metadata-only scaffold, no network or execution side effects."""
ROOM_CODE = "ARG"
ROOM_NAME = "Arginine"
STATUS = "SIMULATION_ONLY"
PRESERVATION_RULE = "ADD_MORE_NEVER_ERASE"

def room_manifest():
    return {"code": ROOM_CODE, "name": ROOM_NAME, "status": STATUS,
            "preservation_rule": PRESERVATION_RULE, "payloads": [],
            "integrity": "NOT_COMPUTED", "external_sync": "NOT_CONNECTED"}

if __name__ == "__main__":
    print(room_manifest())
