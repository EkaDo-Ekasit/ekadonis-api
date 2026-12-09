import json
import tempfile
import unittest
from pathlib import Path

from tools.nebula_discovery import (
    build_report,
    inventory_rooms,
    validate_source_register,
)


class NebulaDiscoveryTests(unittest.TestCase):
    def test_inventory_lists_candidate_rooms_without_reading_contents(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "research").mkdir()
            (root / "research" / "README.md").write_text("private text", encoding="utf-8")
            (root / "simulator").mkdir()
            (root / "simulator" / "run.py").write_text("print('x')", encoding="utf-8")
            (root / "node_modules").mkdir()
            (root / "node_modules" / "ignored.js").write_text("x", encoding="utf-8")

            report = inventory_rooms(root)
            self.assertEqual(report["room_count"], 2)
            self.assertEqual(report["file_count"], 2)
            self.assertEqual(
                {room["path"] for room in report["rooms"]},
                {"research", "simulator"},
            )
            self.assertIn("README.md", report["rooms"][0]["room_metadata_files"])
            self.assertNotIn("private text", json.dumps(report))

    def test_valid_source_register_is_structural_only(self):
        source = [{
            "source_id": "SRC-001",
            "title": "Example official document",
            "url": "https://example.org/document",
            "publisher": "Example",
            "published_at": None,
            "retrieved_at": "2026-12-09T00:00:00+07:00",
            "evidence_status": "SOURCE_VERIFIED",
            "scope": "public documentation",
        }]
        result = validate_source_register(source)
        self.assertEqual(result["valid_count"], 1)
        self.assertIn("not proof", result["verification_boundary"].lower())
        self.assertEqual(
            result["entries"][0]["verification_note"],
            "STRUCTURE_ONLY_URL_NOT_FETCHED",
        )

    def test_invalid_or_unsafe_url_is_held(self):
        source = [{
            "source_id": "SRC-002",
            "title": "Unsafe URL",
            "url": "http://localhost/private",
            "publisher": "Unknown",
            "published_at": None,
            "retrieved_at": "2026-12-09",
            "evidence_status": "SOURCE_VERIFIED",
            "scope": "test",
        }]
        result = validate_source_register(source)
        self.assertEqual(result["invalid_count"], 1)
        self.assertFalse(result["entries"][0]["valid"])

    def test_unknown_evidence_label_is_rejected(self):
        source = [{
            "source_id": "SRC-003",
            "title": "Unverified",
            "url": "https://example.org",
            "publisher": "Unknown",
            "published_at": None,
            "retrieved_at": "2026-12-09",
            "evidence_status": "VERIFIED_BY_AI",
            "scope": "test",
        }]
        self.assertEqual(validate_source_register(source)["invalid_count"], 1)

    def test_report_declares_no_external_fetch_or_mutation(self):
        with tempfile.TemporaryDirectory() as tmp:
            report = build_report(Path(tmp))
            self.assertFalse(report["summary"]["external_fetch_performed"])
            self.assertFalse(report["summary"]["repository_mutated"])
            self.assertFalse(report["summary"]["credentials_accessed"])


if __name__ == "__main__":
    unittest.main()
