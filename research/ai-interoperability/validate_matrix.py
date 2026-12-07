"""Offline structural validator for the NEBULA AI interoperability matrix.

This script performs local JSON/schema sanity checks only. It does not connect
to agents, call APIs, read credentials, or execute remote actions.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.664250+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations

import json
from pathlib import Path

MATRIX = Path(__file__).with_name("protocol_matrix.json")

REQUIRED_PROTOCOLS = {"MCP", "A2A", "REST_OPENAPI"}
REQUIRED_STATUSES = {
    "VERIFIED", "DISPUTED", "UNKNOWN", "HOLD", "SIMULATED", "CONNECTED"
}


def main() -> int:
    data = json.loads(MATRIX.read_text(encoding="utf-8"))
    assert data["root"] == "1co-TGPSC-Hold"
    assert data["project"] == "NEBULA_N-001"
    assert data["record_policy"] == "NO_VERSION"
    assert data["mode"] == "SIMULATION_ONLY"

    protocols = {item["id"] for item in data["protocols"]}
    assert REQUIRED_PROTOCOLS.issubset(protocols), protocols
    assert set(data["status_legend"]) == REQUIRED_STATUSES

    execution = data["execution"]
    assert execution["external_endpoint_contacted"] is False
    assert execution["credentials_used"] is False
    assert execution["network_write"] is False
    assert execution["installation_claimed"] is False
    assert execution["connected"] is False

    controls = data["controls"]
    assert controls["explicit_user_consent"] is True
    assert controls["least_privilege"] is True
    assert controls["secrets_in_repository"] is False
    assert controls["writes_require_human_approval"] is True
    assert controls["global_broadcast"] is False

    print("PASS: protocol matrix is structurally valid")
    print(f"protocol_count={len(data['protocols'])}")
    print("execution=LOCAL_VALIDATION_ONLY")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
