import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "integrations/UNIVERSAL_PLUGIN_ROOM_BUS_20261209.json"

def validate():
    data = json.loads(REGISTRY.read_text(encoding="utf-8"))
    assert data["record_id"] == "N001-UNIVERSAL-PLUGIN-ROOM-BUS-001"
    assert data["mode"] == "SIMULATION_ONLY"
    assert data["version"] == "NO_VERSION"
    assert data["rule"] == "ADD_MORE_NEVER_ERASE"
    providers = data["providers"]
    rooms = data["rooms"]
    assert len(providers) == 17
    assert len({p["id"] for p in providers}) == len(providers)
    assert len(rooms) == 6
    assert len({r["id"] for r in rooms}) == len(rooms)
    known = {p["id"] for p in providers}
    for room in rooms:
        assert room["id"] in {"01", "02", "03", "04", "05", "06"}
        assert set(room["domains"])
    for provider in providers:
        assert provider["gate"]
        assert provider["risk"] in {"low", "medium", "high", "critical"}
        assert isinstance(provider["scopes"], list)
    assert data["coverage"]["provider_count"] == 17
    assert data["coverage"]["room_count"] == 6
    assert data["coverage"]["provider_oauth_changes"] == "NONE"
    assert data["coverage"]["external_messages_sent"] == 0
    assert data["coverage"]["financial_transactions"] == 0
    assert data["coverage"]["deployments"] == 0
    forbidden_keys = {"client_secret", "access_token", "refresh_token", "private_key", "password", "api_key", "token"}
    def inspect_keys(value):
        if isinstance(value, dict):
            for key, child in value.items():
                assert key.lower() not in forbidden_keys, f"credential-like field key is forbidden: {key}"
                inspect_keys(child)
        elif isinstance(value, list):
            for child in value:
                inspect_keys(child)
    inspect_keys(data)
    return True

if __name__ == "__main__":
    print("Universal plugin-room bus validation:", "PASS" if validate() else "FAIL")
