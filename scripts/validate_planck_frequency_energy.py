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

    periods = {row["id"]: row for row in data["period_results"]}
    assert set(periods) == {"F1", "F2"}
    for key, frequency in hz.items():
        assert Decimal(periods[key]["period_s"]) == Decimal(1) / frequency
    assert Decimal(periods["F1"]["period_ms"]) == Decimal(periods["F1"]["period_s"]) * Decimal(1000)
    assert Decimal(periods["F2"]["period_fs"]) == Decimal(periods["F2"]["period_s"]) * Decimal("1e15")
    assert data["validation"]["period_is_reciprocal_frequency"] is True
    assert data["validation"]["period_is_separate_from_photon_energy"] is True

    time_parameter = data["time_parameter"]
    assert time_parameter["symbol"] == "t"
    assert time_parameter["raw_value"] == "11.67"
    assert time_parameter["unit"] is None
    assert time_parameter["status"] == "UNIT_UNKNOWN_HOLD"
    assert data["validation"]["time_parameter_requires_unit_and_semantic_definition"] is True

    probe = data["application_gate_probe"]
    assert probe["application_interval"] == {"lower": "11.60", "upper": "11.70", "inclusive": True}
    probe_rows = {row["t"]: row for row in probe["evaluations"]}
    assert probe_rows["11.61"]["in_window"] is True
    assert probe_rows["11.67"]["in_window"] is True
    assert probe_rows["11.71"]["in_window"] is False
    assert probe["unit"] is None
    assert probe["physical_time_confirmed"] is False

    coordinate = data["coordinate_crosscheck_11_61"]
    wavelength_m = Decimal(coordinate["independent_calculation"]["wavelength_m"])
    c = Decimal(coordinate["source_constant_C_LIGHT_m_s"])
    frequency_thz = c / wavelength_m / Decimal("1e12")
    assert frequency_thz.quantize(Decimal("0.0001")) == Decimal("25.8219")
    assert coordinate["source_fields"]["wavelength_um"] == "11.61"
    assert coordinate["user_intent_confirmed"] is False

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
    assert data["discussion_routes"][0]["message_state"] == "DRAFT_CREATED_PENDING_USER_REVIEW"
    assert data["discussion_routes"][0]["automatic_post"] is False
    print("PASS: Planck energy, Hz/THz conversion, reciprocal period, unknown-series hold, and routing boundaries")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
