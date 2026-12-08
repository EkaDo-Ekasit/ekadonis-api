import unittest
from scripts.cabinet_secretariat_record import validate_public_record


class CabinetSecretariatRecordTests(unittest.TestCase):
    def setUp(self):
        self.record = {"record_id": "SYN-CAB-001", "title": "Synthetic public record", "publisher": "Synthetic fixture", "source_url": "https://example.org/public", "retrieved_at": "2026-12-09T00:00:00+07:00", "evidence_state": "SOURCE_VERIFIED", "restricted_or_personal_data": False}

    def test_valid_public_record(self):
        self.assertEqual(validate_public_record(self.record)["state"], "PUBLIC_REFERENCE_RECORD_VALIDATION_ONLY")

    def test_missing_provenance_holds(self):
        del self.record["source_url"]
        self.assertEqual(validate_public_record(self.record)["state"], "HOLD_REVIEW_REQUIRED")

    def test_unknown_evidence_state_holds(self):
        self.record["evidence_state"] = "CERTAIN"
        self.assertIn("UNKNOWN_EVIDENCE_STATE", validate_public_record(self.record)["errors"])

    def test_restricted_data_rejected(self):
        self.record["restricted_or_personal_data"] = True
        self.assertIn("RESTRICTED_OR_PERSONAL_DATA_NOT_ALLOWED", validate_public_record(self.record)["errors"])

    def test_political_targeting_rejected(self):
        self.record["requested_action"] = "VOTER_TARGETING"
        self.assertIn("PROHIBITED_POLITICAL_OR_EXTERNAL_ACTION", validate_public_record(self.record)["errors"])

    def test_siri_identity_unverified_stays_hold(self):
        self.record.update({"person_name": "Siri Wannari", "identity_verified": False, "evidence_state": "SOURCE_VERIFIED"})
        self.assertIn("UNVERIFIED_PERSON_IDENTITY_MUST_REMAIN_HOLD", validate_public_record(self.record)["errors"])

    def test_siri_identity_unknown_hold_allowed(self):
        self.record.update({"person_name": "Siri Wannari", "identity_verified": False, "evidence_state": "HOLD"})
        self.assertEqual(validate_public_record(self.record)["state"], "PUBLIC_REFERENCE_RECORD_VALIDATION_ONLY")


if __name__ == "__main__":
    unittest.main()
