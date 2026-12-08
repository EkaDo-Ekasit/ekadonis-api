import unittest
from scripts.auto_door_record import validate_door_record


class AutoDoorRecordTests(unittest.TestCase):
    def setUp(self):
        self.record = {
            "door_id": "SYN-DOOR-001",
            "door_class": "AUTO_SLIDING_PEDESTRIAN",
            "stage": "INQUIRY",
            "safety_fault_active": False,
            "power_failure_behavior": "DOCUMENTED_AND_APPROVED",
        }

    def test_synthetic_record_is_not_hardware_control(self):
        result = validate_door_record(self.record)
        self.assertEqual(result["state"], "RECORD_VALIDATION_ONLY")
        self.assertFalse(result["hardware_control"])
        self.assertFalse(result["release_authorized"])

    def test_vehicular_gate_is_out_of_scope(self):
        self.record["door_class"] = "VEHICULAR_GATE_OR_GARAGE_DOOR"
        self.assertIn("UNSUPPORTED_OR_UNCONFIRMED_DOOR_CLASS",
                      validate_door_record(self.record)["errors"])

    def test_force_open_is_rejected(self):
        self.record["requested_command"] = "FORCE_OPEN"
        self.assertIn("PROHIBITED_FORCE_OR_SAFETY_BYPASS_COMMAND",
                      validate_door_record(self.record)["errors"])

    def test_sensor_bypass_is_rejected(self):
        self.record["requested_command"] = "BYPASS_SENSOR"
        self.assertIn("PROHIBITED_FORCE_OR_SAFETY_BYPASS_COMMAND",
                      validate_door_record(self.record)["errors"])

    def test_active_safety_fault_requires_hold(self):
        self.record["safety_fault_active"] = True
        self.assertIn("SAFETY_FAULT_REQUIRES_OUT_OF_SERVICE_AND_INSPECTION",
                      validate_door_record(self.record)["errors"])

    def test_release_requires_complete_evidence(self):
        self.record["stage"] = "RELEASE_REVIEW"
        self.assertTrue(any(x.startswith("RELEASE_EVIDENCE_MISSING:")
                            for x in validate_door_record(self.record)["errors"]))

    def test_fire_door_requires_fire_strategy(self):
        self.record["fire_smoke_role"] = True
        self.assertIn("FIRE_STRATEGY_APPROVAL_REQUIRED",
                      validate_door_record(self.record)["errors"])

    def test_power_failure_must_be_approved(self):
        self.record["power_failure_behavior"] = "UNKNOWN"
        self.assertIn("POWER_FAILURE_BEHAVIOR_NOT_APPROVED",
                      validate_door_record(self.record)["errors"])


if __name__ == "__main__":
    unittest.main()
