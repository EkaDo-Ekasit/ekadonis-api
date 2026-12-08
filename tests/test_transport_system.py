import json
import unittest
from pathlib import Path

from scripts.transport_system import validate_transport_manifest


class TransportSystemTests(unittest.TestCase):
    def setUp(self):
        self.manifest = {
            "assets": [
                {"asset_id": "TRUCK-SYN-01", "asset_type": "ROAD_VEHICLE",
                 "state": "HOLD_MISSING_DATA"},
                {"asset_id": "CAR-SYN-01", "asset_type": "VEHICLE_CARGO",
                 "state": "HOLD_MISSING_DATA"},
                {"asset_id": "BOX-SYN-01", "asset_type": "FREIGHT_CONTAINER",
                 "state": "HOLD_MISSING_DATA"},
                {"asset_id": "HOUSE-SYN-01", "asset_type": "HOUSE_MODULE",
                 "state": "HOLD_MISSING_DATA", "synthetic": True,
                 "evidence_label": "SYNTHETIC_ONLY_NOT_MEASURED_DATA"},
            ]
        }

    def test_three_asset_classes_validate_as_hold_only(self):
        result = validate_transport_manifest(self.manifest)
        self.assertEqual(result["state"], "MANIFEST_VALIDATION_ONLY")
        self.assertEqual(result["asset_count"], 4)
        self.assertFalse(result["dispatch_authorized"])
        self.assertFalse(result["engineering_approval"])

    def test_unknown_asset_type_holds(self):
        self.manifest["assets"][0]["asset_type"] = "AIRCRAFT"
        result = validate_transport_manifest(self.manifest)
        self.assertEqual(result["state"], "HOLD_DATA_QUALITY")
        self.assertIn("UNKNOWN_ASSET_TYPE", result["errors"])

    def test_duplicate_asset_id_holds(self):
        self.manifest["assets"][1]["asset_id"] = "TRUCK-SYN-01"
        result = validate_transport_manifest(self.manifest)
        self.assertIn("DUPLICATE_ASSET_ID", result["errors"])

    def test_synthetic_fixture_requires_explicit_label(self):
        self.manifest["assets"][2]["evidence_label"] = "MEASURED"
        result = validate_transport_manifest(self.manifest)
        self.assertIn("SYNTHETIC_DATA_MUST_BE_LABELLED", result["errors"])

    def test_review_state_requires_provenance(self):
        self.manifest["assets"][0]["state"] = "REVIEWED_NOT_AUTHORIZED"
        result = validate_transport_manifest(self.manifest)
        self.assertIn("EVIDENCE_PROVENANCE_INCOMPLETE", result["errors"])

    def test_real_asset_register_starts_empty_and_separates_routes_sites(self):
        path = Path("research/transport/N001_TRANSPORT_ASSET_REGISTER.json")
        register = json.loads(path.read_text(encoding="utf-8"))
        self.assertEqual(register["assets"], [])
        self.assertEqual(register["routes"], [])
        self.assertEqual(register["delivery_sites"], [])
        self.assertIn("VEHICLE_CARGO", register["asset_types"])
        self.assertIn("HOUSE_MODULE", register["asset_types"])


if __name__ == "__main__":
    unittest.main()
