#!/usr/bin/env python3
"""Validate the N001 Planck-frequency-energy reference using Decimal only."""
from decimal import Decimal, getcontext
import json
from pathlib import Path

getcontext().prec = 50

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "research/physics/N001_PLANCK_FREQUENCY_ENERGY_001.json"


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    h = Decimal(data["constants"]["h_J_s"])
    h_ev = Decimal(data["constants"]["h_eV_s_user_supplied"])
    e = Decimal(data["constants"]["elementary_charge_C"])
    rows = {row["id"]: row for row in data["results"]}
    hz = {"F1": Decimal("787"), "F2": Decimal("787e12")}
    assert set(rows) == {"F1", "F2"}
    for key, frequency in hz.items():
        energy_j = h * frequency
        energy_ev_user = h_ev * frequency
        energy_ev_si = energy_j / e
        assert energy_j == Decimal(rows[key]["energy_J"])
        assert energy_ev_user == Decimal(rows[key]["energy_eV_using_supplied_h_eV_s"])
        assert energy_ev_si == Decimal(rows[key]["energy_eV_from_exact_J_per_eV"])
    assert hz["F2"] / hz["F1"] == Decimal("1e12")
    assert data["validation"]["synthetic_fixture"] is True
    assert data["validation"]["measured_data"] is False
    unknown = data["unclassified_numeric_series"]
    assert unknown["raw_values"] == ["11.61", "11.67", "11.71", "11.76"]
    assert unknown["unit"] is None
    assert unknown["variable"] is None
    assert unknown["status"] == "UNKNOWN_SOURCE_HOLD"
    assert unknown["energy_calculation_permitted"] is False
    assert data["room_route_policy"] == "CONCEPTUAL_METADATA_ONLY_NO_AUTOMATIC_FANOUT"
    routes = data["room_routes"]
    assert {item["room"] for item in routes} == {"M01", "M02", "M03", "M04", "M05", "M06"}
    assert all(item["automatic_write"] is False for item in routes)
    assert data["discussion_routes"][0]["message_state"] == "DRAFT_PENDING_USER_REVIEW"
    assert data["discussion_routes"][0]["automatic_post"] is False
    print("PASS: Planck constant, Hz/THz conversion, dual eV method, and synthetic-data boundary")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
