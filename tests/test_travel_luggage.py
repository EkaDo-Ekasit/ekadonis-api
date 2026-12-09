import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "research" / "travel-luggage"))
from validate_travel_luggage import validate, load

class TestTravelLuggage(unittest.TestCase):
    def test_metadata_contract(self):
        self.assertEqual(validate(), [])

    def test_no_live_execution_or_fanout(self):
        manifest = load("NEBULA_TRAVEL_LUGGAGE_001.json")
        self.assertEqual(manifest["mode"], "SIMULATION_ONLY")
        self.assertFalse(manifest["runtime_activation"])
        self.assertFalse(manifest["account_wide_fanout"])

    def test_thailand_battery_rules_are_present(self):
        rules = load("AIR_TRAVEL_RULES_TH_2026.json")
        ids = {item["rule_id"] for item in rules["rules"]}
        self.assertTrue({"TH-POWERBANK-001", "TH-SPARE-LI-001", "TH-SMART-BAG-001"}.issubset(ids))

    def test_synthetic_data_is_not_measurement(self):
        fixtures = load("SYNTHETIC_FIXTURES.json")
        self.assertTrue(fixtures["synthetic"])
        self.assertTrue(fixtures["not_physical_measurements"])
        self.assertTrue(fixtures["not_airline_clearance"])

    def test_all_project_room_routes_are_metadata_only(self):
        routing = load("ROOM_ROUTING.json")
        self.assertEqual(len(routing["project_rooms"]), 6)
        self.assertEqual(routing["routing_type"], "METADATA_ONLY")
        self.assertFalse(routing["human_cell_time_organ_atlas"]["direct_population"])

if __name__ == "__main__":
    unittest.main()
