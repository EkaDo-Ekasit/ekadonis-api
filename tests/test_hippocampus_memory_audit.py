import json
import tempfile
import unittest
from pathlib import Path

from tools.hippocampus_memory_audit import audit_jsonl, validate_record


class HippocampusMemoryAuditTests(unittest.TestCase):
    def setUp(self):
        self.valid = {
            "memory_id": "HPC-TEST-001",
            "memory_type": "EPISODIC",
            "source_id": "USER-INPUT-001",
            "evidence_status": "USER_PROVIDED",
            "privacy_class": "PRIVATE",
            "recorded_time": "2026-12-09T10:00:00+07:00",
            "source_url": None,
            "permission_scope": "PRIVATE",
        }

    def test_accepts_valid_record(self):
        self.assertEqual(validate_record(self.valid), [])

    def test_rejects_invalid_enums(self):
        record = dict(self.valid, memory_type="DREAM", evidence_status="TRUE")
        errors = validate_record(record)
        self.assertIn("invalid memory_type", errors)
        self.assertIn("invalid evidence_status", errors)

    def test_rejects_http_source_url(self):
        record = dict(self.valid, source_url="http://example.com")
        self.assertIn("source_url must be an absolute HTTPS URL or null", validate_record(record))

    def test_inferred_requires_basis(self):
        record = dict(self.valid, evidence_status="INFERRED")
        self.assertIn("INFERRED records require confidence_basis", validate_record(record))

    def test_sensitive_cannot_be_public(self):
        record = dict(self.valid, privacy_class="SENSITIVE", permission_scope="PUBLIC")
        self.assertIn("SENSITIVE records cannot declare PUBLIC permission_scope", validate_record(record))

    def test_jsonl_audit_is_read_only(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "memories.jsonl"
            path.write_text(json.dumps(self.valid) + "\n", encoding="utf-8")
            result = audit_jsonl(path)
            self.assertTrue(result["valid"])
            self.assertEqual(result["records_checked"], 1)
            self.assertFalse(result["network_access"])
            self.assertFalse(result["repository_mutation"])
            self.assertFalse(result["personal_data_ingestion"])


if __name__ == "__main__":
    unittest.main()
