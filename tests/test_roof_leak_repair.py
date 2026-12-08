import unittest
from scripts.roof_leak_repair import validate_roof_job


class RoofLeakRepairTests(unittest.TestCase):
    def setUp(self):
        self.job = {
            "job_id": "SYN-ROOF-001",
            "stage": "NEW_REQUEST",
            "synthetic": True,
            "evidence_label": "SYNTHETIC_ONLY_NOT_CUSTOMER_DATA",
            "safety_stop_conditions": [],
            "roof_access_started": False,
        }

    def test_synthetic_intake_record_is_valid_but_not_live(self):
        result = validate_roof_job(self.job)
        self.assertEqual(result["state"], "WORKFLOW_RECORD_VALIDATION_ONLY")
        self.assertFalse(result["booking_live"])
        self.assertFalse(result["repair_authorized"])

    def test_synthetic_record_requires_label(self):
        self.job["evidence_label"] = "REAL_CUSTOMER"
        result = validate_roof_job(self.job)
        self.assertIn("SYNTHETIC_DATA_MUST_BE_LABELLED", result["errors"])

    def test_safety_stop_blocks_roof_access(self):
        self.job["safety_stop_conditions"] = ["lightning_or_thunderstorm"]
        self.job["roof_access_started"] = True
        result = validate_roof_job(self.job)
        self.assertIn("ROOF_ACCESS_BLOCKED_BY_SAFETY_HOLD", result["errors"])

    def test_unknown_stage_is_held(self):
        self.job["stage"] = "LEAK_FIXED_TRUST_ME"
        result = validate_roof_job(self.job)
        self.assertIn("UNKNOWN_JOB_STAGE", result["errors"])

    def test_job_cannot_close_without_full_evidence(self):
        self.job["stage"] = "CLOSED_WITH_WARRANTY_RECORD"
        self.job["water_test_result"] = "FAIL"
        result = validate_roof_job(self.job)
        self.assertIn("WATER_TEST_NOT_RESOLVED", result["errors"])
        self.assertTrue(any(x.startswith("CLOSURE_EVIDENCE_MISSING:") for x in result["errors"]))

    def test_closure_with_complete_evidence_is_record_valid_only(self):
        self.job.update({
            "stage": "CLOSED_WITH_WARRANTY_RECORD",
            "water_test_result": "PASS",
            "closure_evidence": {
                "verified_cause": "documented",
                "approved_scope": "documented",
                "customer_approval_reference": "approval-ref",
                "repair_record": "repair-ref",
                "completion_photos": "photo-ref",
                "water_test_result": "PASS",
                "handover_reference": "handover-ref",
                "warranty_terms_reference": "warranty-ref",
            },
        })
        result = validate_roof_job(self.job)
        self.assertEqual(result["state"], "WORKFLOW_RECORD_VALIDATION_ONLY")
        self.assertFalse(result["warranty_activated"])


if __name__ == "__main__":
    unittest.main()
