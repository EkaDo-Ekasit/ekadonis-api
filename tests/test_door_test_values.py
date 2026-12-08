import unittest

from scripts.door_test_values import validate_door_test_register


class DoorTestRegisterTests(unittest.TestCase):
    def setUp(self):
        self.register = {
            "sites": [
                {"site_id": "NBI", "province": "Nonthaburi"},
                {"site_id": "BKK", "province": "Bangkok"},
                {"site_id": "NPT", "province": "Nakhon Pathom"},
            ],
            "test_catalog": [{"test_code": "OPERATING_FORCE_MANUAL"}],
            "site_test_records": [
                {"site_id": site, "test_code": "OPERATING_FORCE_MANUAL",
                 "measured_values": None, "acceptance_criteria": None,
                 "source_file": None, "result": "HOLD_NO_TEST_DATA"}
                for site in ("NBI", "BKK", "NPT")
            ],
        }

    def test_three_province_empty_register_is_valid_but_not_compliant(self):
        result = validate_door_test_register(self.register)
        self.assertEqual(result["state"], "REGISTER_VALIDATION_ONLY")
        self.assertEqual(result["rows"], 3)
        self.assertEqual(result["site_count"], 3)
        self.assertEqual(result["compliance_decision"], "NOT_EVALUATED")
        self.assertFalse(result["certification"])

    def test_unknown_province_holds(self):
        self.register["sites"][0]["province"] = "Unknown"
        result = validate_door_test_register(self.register)
        self.assertEqual(result["state"], "HOLD_DATA_QUALITY")
        self.assertIn("UNSUPPORTED_PROVINCE", result["errors"])

    def test_hold_row_cannot_claim_measurements(self):
        self.register["site_test_records"][0]["measured_values"] = {"opening_force_N": 20}
        result = validate_door_test_register(self.register)
        self.assertEqual(result["state"], "HOLD_DATA_QUALITY")

    def test_measured_row_requires_provenance(self):
        row = self.register["site_test_records"][0]
        row.update(result="MEASURED_PENDING_REVIEW",
                   measured_values={"opening_force_N": 20},
                   acceptance_criteria="specification-defined")
        result = validate_door_test_register(self.register)
        self.assertEqual(result["state"], "HOLD_DATA_QUALITY")
        self.assertIn("MEASUREMENT_PROVENANCE_INCOMPLETE", result["errors"])

    def test_unknown_test_code_holds(self):
        self.register["site_test_records"][0]["test_code"] = "MADE_UP_TEST"
        result = validate_door_test_register(self.register)
        self.assertEqual(result["state"], "HOLD_DATA_QUALITY")
        self.assertIn("UNKNOWN_TEST_CODE", result["errors"])


if __name__ == "__main__":
    unittest.main()
