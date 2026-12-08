import json
import tempfile
import unittest
from pathlib import Path

from tools.desi_record_audit import audit_jsonl, validate_record


class DESIRecordAuditTests(unittest.TestCase):
    def setUp(self):
        self.valid = {
            "source_id": "DESI-TEST-001",
            "release": "DR1",
            "product": "redshift-catalog",
            "evidence_status": "DATA_OBSERVED",
            "source_url": "https://data.desi.lbl.gov/public/dr1/",
            "redshift": 0.75,
            "redshift_warning": 0,
            "spectral_type": "GALAXY",
        }

    def test_accepts_valid_record(self):
        self.assertEqual(validate_record(self.valid), [])

    def test_rejects_http_url(self):
        record = dict(self.valid, source_url="http://example.org/data")
        self.assertIn("source_url must be an absolute HTTPS URL", validate_record(record))

    def test_rejects_unknown_release_and_evidence(self):
        record = dict(self.valid, release="DR9", evidence_status="VERIFIED_MAYBE")
        errors = validate_record(record)
        self.assertIn("release must be EDR, DR1, DR2, or UNKNOWN", errors)
        self.assertIn("invalid evidence_status", errors)

    def test_rejects_negative_redshift(self):
        self.assertIn("redshift must be a non-negative number",
                      validate_record(dict(self.valid, redshift=-0.1)))

    def test_jsonl_audit_is_read_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "records.jsonl"
            path.write_text(json.dumps(self.valid) + "\n", encoding="utf-8")
            result = audit_jsonl(path)
            self.assertTrue(result["valid"])
            self.assertEqual(result["records_checked"], 1)
            self.assertFalse(result["network_access"])
            self.assertFalse(result["repository_mutation"])


if __name__ == "__main__":
    unittest.main()
