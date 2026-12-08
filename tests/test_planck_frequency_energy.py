import json
import subprocess
import sys
import unittest
from decimal import Decimal, getcontext
from pathlib import Path

getcontext().prec = 50

ROOT = Path(__file__).resolve().parents[1]


class PlanckFrequencyEnergyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(
            (ROOT / "research/physics/N001_PLANCK_FREQUENCY_ENERGY_001.json").read_text(encoding="utf-8")
        )

    def test_expected_joule_values(self):
        rows = {row["id"]: row for row in self.data["results"]}
        self.assertEqual(rows["F1"]["energy_J"], "5.21471720805e-31")
        self.assertEqual(rows["F2"]["energy_J"], "5.21471720805e-19")

    def test_supplied_ev_constant_results(self):
        rows = {row["id"]: row for row in self.data["results"]}
        self.assertEqual(rows["F1"]["energy_eV_using_supplied_h_eV_s"], "3.254770476752e-12")
        self.assertEqual(rows["F2"]["energy_eV_using_supplied_h_eV_s"], "3.254770476752")

    def test_thz_conversion_is_one_trillion(self):
        inputs = {row["id"]: row for row in self.data["inputs"]}
        self.assertEqual(
            int(inputs["F2"]["frequency_Hz"]) // int(inputs["F1"]["frequency_Hz"]),
            10**12,
        )

    def test_period_is_reciprocal_frequency(self):
        periods = {row["id"]: row for row in self.data["period_results"]}
        self.assertEqual(Decimal(periods["F1"]["period_s"]), Decimal(1) / Decimal(787))
        self.assertEqual(Decimal(periods["F2"]["period_s"]), Decimal(1) / Decimal("787e12"))
        self.assertEqual(Decimal(periods["F1"]["period_ms"]), Decimal(periods["F1"]["period_s"]) * 1000)
        self.assertEqual(Decimal(periods["F2"]["period_fs"]), Decimal(periods["F2"]["period_s"]) * Decimal("1e15"))

    def test_explicit_time_parameter_is_held_without_unit(self):
        parameter = self.data["time_parameter"]
        self.assertEqual(parameter["symbol"], "t")
        self.assertEqual(parameter["raw_value"], "11.67")
        self.assertIsNone(parameter["unit"])
        self.assertEqual(parameter["status"], "UNIT_UNKNOWN_HOLD")
        self.assertTrue(self.data["validation"]["time_parameter_requires_unit_and_semantic_definition"])

    def test_application_gate_probe(self):
        probe = self.data["application_gate_probe"]
        self.assertEqual(probe["application_interval"], {"lower": "11.60", "upper": "11.70", "inclusive": True})
        rows = {row["t"]: row for row in probe["evaluations"]}
        self.assertTrue(rows["11.61"]["in_window"])
        self.assertTrue(rows["11.67"]["in_window"])
        self.assertFalse(rows["11.71"]["in_window"])
        self.assertTrue(rows["11.67"]["role"] == "KNOWN_APPLICATION_DEFAULT_INTERIOR_POINT")
        self.assertIsNone(probe["unit"])
        self.assertFalse(probe["physical_time_confirmed"])

    def test_wavelength_coordinate_matches_frequency(self):
        coordinate = self.data["coordinate_crosscheck_11_61"]
        wavelength_m = Decimal(coordinate["independent_calculation"]["wavelength_m"])
        c = Decimal(coordinate["source_constant_C_LIGHT_m_s"])
        frequency_thz = c / wavelength_m / Decimal("1e12")
        self.assertEqual(frequency_thz.quantize(Decimal("0.0001")), Decimal("25.8219"))
        self.assertEqual(coordinate["source_fields"]["wavelength_um"], "11.61")
        self.assertFalse(coordinate["user_intent_confirmed"])

    def test_synthetic_firewall(self):
        self.assertTrue(self.data["validation"]["synthetic_fixture"])
        self.assertFalse(self.data["validation"]["measured_data"])

    def test_unclassified_numeric_series_is_preserved_under_hold(self):
        series = self.data["unclassified_numeric_series"]
        self.assertEqual(series["raw_values"], ["11.61", "11.67", "11.71", "11.76"])
        self.assertIsNone(series["unit"])
        self.assertIsNone(series["variable"])
        self.assertEqual(series["status"], "UNKNOWN_SOURCE_HOLD")
        self.assertFalse(series["energy_calculation_permitted"])

    def test_room_routes_are_complete_and_metadata_only(self):
        self.assertEqual(self.data["room_route_policy"], "CONCEPTUAL_METADATA_ONLY_NO_AUTOMATIC_FANOUT")
        routes = self.data["room_routes"]
        self.assertEqual({item["room"] for item in routes}, {"M01", "M02", "M03", "M04", "M05", "M06"})
        self.assertTrue(all(item["automatic_write"] is False for item in routes))

    def test_discussion_route_requires_review(self):
        route = self.data["discussion_routes"][0]
        self.assertEqual(route["channel"], "#n001-anomaly-validation")
        self.assertEqual(route["message_state"], "DRAFT_CREATED_PENDING_USER_REVIEW")
        self.assertFalse(route["automatic_post"])

    def test_validator(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/validate_planck_frequency_energy.py")],
            cwd=ROOT,
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
