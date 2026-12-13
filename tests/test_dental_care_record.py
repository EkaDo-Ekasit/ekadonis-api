import unittest
from scripts.dental_care_record import validate_dental_record


class DentalCareRecordTests(unittest.TestCase):
    def setUp(self):
        self.record = {
            "patient_ref": "SYN-PAT-0001",
            "service_domain": "PREVENTIVE_GENERAL",
            "stage": "INQUIRY",
            "public_repository_data": False,
        }

    def test_synthetic_record_only(self):
        result = validate_dental_record(self.record)
        self.assertEqual(result["state"], "SYNTHETIC_RECORD_VALIDATION_ONLY")
        self.assertFalse(result["clinical_decision"])
        self.assertFalse(result["patient_care_authorized"])

    def test_real_or_unprefixed_patient_reference_rejected(self):
        self.record["patient_ref"] = "PATIENT-123"
        self.assertIn("SYNTHETIC_PATIENT_REFERENCE_REQUIRED",
                      validate_dental_record(self.record)["errors"])

    def test_unknown_service_domain_rejected(self):
        self.record["service_domain"] = "UNVERIFIED_SERVICE"
        self.assertIn("UNKNOWN_SERVICE_DOMAIN",
                      validate_dental_record(self.record)["errors"])

    def test_consent_hold_blocks_record(self):
        self.record["hold_state"] = "CONSENT_HOLD"
        self.assertIn("HARD_HOLD_REQUIRES_AUTHORIZED_HUMAN_REVIEW",
                      validate_dental_record(self.record)["errors"])

    def test_prohibited_clinical_action_rejected(self):
        self.record["requested_action"] = "PRESCRIBE"
        self.assertIn("PROHIBITED_CLINICAL_OR_PRIVACY_ACTION",
                      validate_dental_record(self.record)["errors"])

    def test_public_patient_data_rejected(self):
        self.record["public_repository_data"] = True
        self.assertIn("PATIENT_DATA_MUST_NOT_BE_STORED_IN_PUBLIC_REPOSITORY",
                      validate_dental_record(self.record)["errors"])

    def test_procedure_requires_evidence(self):
        self.record["stage"] = "PROCEDURE_RECORD"
        self.assertTrue(any(x.startswith("PROCEDURE_EVIDENCE_MISSING:")
                            for x in validate_dental_record(self.record)["errors"]))

    def test_valid_synthetic_procedure_evidence(self):
        self.record.update({
            "stage": "PROCEDURE_RECORD",
            "clinician_signoff": "SYNTHETIC_SIGNOFF",
            "patient_identity_verified": True,
            "tooth_site_verified": True,
            "consent_verified": True,
            "allergy_medication_reviewed": True,
            "infection_control_release": True,
            "procedure_description": "SYNTHETIC_TEST_ONLY",
        })
        result = validate_dental_record(self.record)
        self.assertEqual(result["state"], "SYNTHETIC_RECORD_VALIDATION_ONLY")
        self.assertFalse(result["patient_care_authorized"])


if __name__ == "__main__":
    unittest.main()
