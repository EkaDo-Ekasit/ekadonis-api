import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import nebula_runtime as runtime


class RuntimeValidationTests(unittest.TestCase):
    def test_accepts_https_evidence(self):
        ok, reason = runtime.validate_event({
            "event_id": "evt-001",
            "source_url": "https://example.org/paper",
            "claim": "A testable research claim",
            "evidence_class": "PRIMARY_STUDY",
            "room_ids": ["R02"]
        })
        self.assertTrue(ok)
        self.assertEqual(reason, "ok")

    def test_rejects_non_https_source(self):
        ok, reason = runtime.validate_event({
            "event_id": "evt-002",
            "source_url": "http://example.org",
            "claim": "claim",
            "evidence_class": "REVIEW"
        })
        self.assertFalse(ok)
        self.assertEqual(reason, "source_url_must_use_https")

    def test_rejects_unknown_room(self):
        ok, reason = runtime.validate_event({
            "event_id": "evt-003",
            "source_url": "https://example.org",
            "claim": "claim",
            "evidence_class": "REVIEW",
            "room_ids": ["R99"]
        })
        self.assertFalse(ok)
        self.assertEqual(reason, "invalid_room_ids")

    def test_append_only_hash_chain(self):
        with tempfile.TemporaryDirectory() as folder:
            target = Path(folder) / "events.jsonl"
            with patch.object(runtime, "LEDGER", target):
                first = runtime.append_event({"event_id": "1"})
                second = runtime.append_event({"event_id": "2"})
            self.assertEqual(second["previous_hash"], first["event_hash"])
            self.assertEqual(len(target.read_text().splitlines()), 2)


if __name__ == "__main__":
    unittest.main()
