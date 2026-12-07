# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.705254+07:00; TIMEZONE=Asia/Bangkok
import tempfile
import unittest
from pathlib import Path
from simulator.araya_hippocampus import (
    append_memory, make_memory, list_memories, retrieve, consolidate
)

class HippocampusTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ledger = Path(self.tmp.name) / "memory.jsonl"
    def tearDown(self):
        self.tmp.cleanup()
    def test_append_and_retrieve(self):
        row = make_memory("ARAYA synapse validates incoming records", "SRC-1",
                          ["araya", "validation"], "USER_PROVIDED")
        self.assertTrue(append_memory(self.ledger, row))
        self.assertEqual(len(retrieve(self.ledger, "synapse validation")), 1)
    def test_duplicate_is_idempotent(self):
        row = make_memory("same memory", "SRC-2")
        self.assertTrue(append_memory(self.ledger, row))
        self.assertFalse(append_memory(self.ledger, row))
        self.assertEqual(len(list_memories(self.ledger)), 1)
    def test_original_rows_are_not_changed_by_consolidation(self):
        row = make_memory("immutable source note", "SRC-3", ["archive"])
        append_memory(self.ledger, row)
        before = self.ledger.read_text(encoding="utf-8")
        index = consolidate(self.ledger)
        after = self.ledger.read_text(encoding="utf-8")
        self.assertEqual(before, after)
        self.assertFalse(index["source_records_mutated"])
        self.assertEqual(index["deletions"], 0)
    def test_unverified_does_not_become_verified(self):
        row = make_memory("candidate claim", "SRC-4", evidence_status="UNVERIFIED")
        append_memory(self.ledger, row)
        self.assertEqual(consolidate(self.ledger)["evidence_counts"]["UNVERIFIED"], 1)
        self.assertEqual(consolidate(self.ledger)["evidence_counts"]["VERIFIED"], 0)
    def test_rejects_unknown_evidence_label(self):
        with self.assertRaises(ValueError):
            make_memory("bad status", "SRC-5", evidence_status="CONFIRMED")
    def test_rejects_naive_timestamp(self):
        from datetime import datetime
        with self.assertRaises(ValueError):
            make_memory("bad time", "SRC-6", created_at=datetime(2026, 1, 1))
    def test_rejects_corrupt_ledger(self):
        self.ledger.write_text("{broken}\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            list_memories(self.ledger)

if __name__ == "__main__":
    unittest.main()
