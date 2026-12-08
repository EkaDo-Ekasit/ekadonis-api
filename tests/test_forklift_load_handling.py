import unittest
from scripts.forklift_load_handling import validate_forklift_job


class ForkliftLoadHandlingTests(unittest.TestCase):
    def setUp(self):
        self.job = {
            "job_id": "SYN-FORK-001",
            "equipment_type": "COUNTERBALANCE_FORKLIFT",
            "stage": "REQUEST",
            "synthetic": True,
            "evidence_label": "SYNTHETIC_ONLY_NOT_MEASURED_DATA",
            "safety_hold_conditions": [],
            "lift_started": False,
        }

    def test_synthetic_intake_is_record_only(self):
        result = validate_forklift_job(self.job)
        self.assertEqual(result["state"], "RECORD_VALIDATION_ONLY")
        self.assertFalse(result["lift_authorized"])

    def test_synthetic_fixture_requires_label(self):
        self.job["evidence_label"] = "REAL"
        self.assertIn("SYNTHETIC_DATA_MUST_BE_LABELLED",
                      validate_forklift_job(self.job)["errors"])

    def test_unknown_equipment_type_is_held(self):
        self.job["equipment_type"] = "MAGIC_LIFTER"
        self.assertIn("UNKNOWN_EQUIPMENT_TYPE",
                      validate_forklift_job(self.job)["errors"])

    def test_safety_hold_blocks_lift(self):
        self.job["safety_hold_conditions"] = ["unapproved_attachment"]
        self.job["lift_started"] = True
        self.assertIn("LIFT_BLOCKED_BY_SAFETY_HOLD",
                      validate_forklift_job(self.job)["errors"])

    def test_ready_to_lift_requires_evidence(self):
        self.job["stage"] = "READY_TO_LIFT"
        self.assertTrue(any(x.startswith("LIFT_EVIDENCE_MISSING:")
                            for x in validate_forklift_job(self.job)["errors"]))

    def test_completed_requires_post_lift_check(self):
        self.job.update({
            "stage": "COMPLETED",
            "evidence": {
                "oem_capacity_chart_reference": "oem",
                "actual_load_mass_kg": 100,
                "mass_source": "scale",
                "load_centre_mm": 500,
                "centre_of_gravity_source": "drawing",
                "floor_capacity_evidence": "site",
                "operator_training_evidence": "training",
                "pre_use_inspection_reference": "inspection",
                "lift_plan_reference": "plan",
            },
            "post_lift_stability_check": False,
        })
        self.assertIn("POST_LIFT_STABILITY_CHECK_REQUIRED",
                      validate_forklift_job(self.job)["errors"])


if __name__ == "__main__":
    unittest.main()
