import unittest
from scripts.onwr_water_record import validate_water_record

class ONWRWaterRecordTests(unittest.TestCase):
    def setUp(self):
        self.record = {"record_id":"SYN-WATER-001","publisher":"Synthetic fixture","source_url":"https://example.org/water","retrieved_at":"2026-12-09T12:00:00+07:00","evidence_state":"SOURCE_VERIFIED","unit":"m"}

    def test_valid_reference_record(self):
        self.assertEqual(validate_water_record(self.record)["state"], "PUBLIC_REFERENCE_RECORD_VALIDATION_ONLY")

    def test_missing_unit_holds(self):
        self.record.pop("unit")
        self.assertEqual(validate_water_record(self.record)["state"], "HOLD_REVIEW_REQUIRED")

    def test_unknown_state_holds(self):
        self.record["evidence_state"] = "LIVE_CERTAIN"
        self.assertIn("UNKNOWN_EVIDENCE_STATE", validate_water_record(self.record)["errors"])

    def test_autonomous_warning_rejected(self):
        self.record["requested_action"] = "AUTONOMOUS_WARNING"
        self.assertIn("PROHIBITED_OPERATIONAL_ACTION", validate_water_record(self.record)["errors"])

    def test_synthetic_must_be_labeled(self):
        self.record.update({"synthetic":True,"dataset_class":"OBSERVED"})
        self.assertIn("SYNTHETIC_DATA_MUST_BE_LABELED", validate_water_record(self.record)["errors"])

    def test_model_output_requires_metadata(self):
        self.record["evidence_state"] = "MODEL_OUTPUT"
        self.assertIn("MODEL_METADATA_MISSING:model_name", validate_water_record(self.record)["errors"])

    def test_forecast_and_observation_conflict(self):
        self.record.update({"observed_at":"2026-12-09T11:00:00+07:00","forecast_horizon":"24h"})
        self.assertIn("OBSERVATION_FORECAST_TYPE_CONFLICT", validate_water_record(self.record)["errors"])

if __name__ == "__main__":
    unittest.main()
