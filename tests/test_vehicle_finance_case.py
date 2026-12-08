import unittest
from scripts.vehicle_finance_case import validate_case


class VehicleFinanceCaseTests(unittest.TestCase):
    def setUp(self):
        self.case = {
            "case_id": "SYN-CASE-001",
            "product_pathway": "BOT_TITLE_LOAN",
            "stage": "INQUIRY",
            "synthetic": True,
            "evidence_label": "SYNTHETIC_ONLY_NOT_REAL_CUSTOMER_OR_VEHICLE_DATA",
            "risk_flags": [],
        }

    def test_inquiry_is_record_only(self):
        r = validate_case(self.case)
        self.assertEqual(r["state"], "RECORD_VALIDATION_ONLY")
        self.assertFalse(r["live_lending"])

    def test_pathway_must_be_classified(self):
        self.case["product_pathway"] = "UNKNOWN"
        self.assertIn("PRODUCT_PATHWAY_UNCLASSIFIED", validate_case(self.case)["errors"])

    def test_pawnshop_license_required(self):
        self.case["product_pathway"] = "LICENSED_PAWNSHOP_PLEDGE"
        self.assertIn("PAWNSHOP_LICENSE_REQUIRED", validate_case(self.case)["errors"])

    def test_pawnshop_prohibited_hours(self):
        self.case.update({"product_pathway": "LICENSED_PAWNSHOP_PLEDGE",
                          "pawnshop_license_reference": "SYN-LIC",
                          "transaction_local_hour": 22})
        self.assertIn("PAWNSHOP_RESTRICTED_HOURS_18_TO_08",
                      validate_case(self.case)["errors"])

    def test_sensitive_identifiers_rejected_from_public_logs(self):
        self.case["public_log_fields"] = ["case_id", "vin", "plate_number"]
        errors = validate_case(self.case)["errors"]
        self.assertIn("PERSONAL_OR_VEHICLE_IDENTIFIERS_FORBIDDEN_IN_PUBLIC_LOG", errors)

    def test_offer_requires_authorization_and_reviews(self):
        self.case["stage"] = "OFFER"
        self.assertTrue(any(e.startswith("REQUIRED_EVIDENCE_MISSING:")
                            for e in validate_case(self.case)["errors"]))

    def test_custody_requires_legal_and_storage_evidence(self):
        self.case["stage"] = "CUSTODY"
        self.assertIn("CUSTODY_EVIDENCE_INCOMPLETE", validate_case(self.case)["errors"])

    def test_synthetic_case_must_be_labelled(self):
        self.case["evidence_label"] = "REAL"
        self.assertIn("SYNTHETIC_DATA_MUST_BE_LABELLED",
                      validate_case(self.case)["errors"])


if __name__ == "__main__":
    unittest.main()
