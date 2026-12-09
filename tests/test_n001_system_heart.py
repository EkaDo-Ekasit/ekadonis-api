"""Deterministic tests for the offline NEBULA System Heart."""
import tempfile
import unittest
from pathlib import Path

from simulator.n001_system_heart import (
    append_decision, evaluate, parse_time, read_ledger, verify_ledger,
)

BASE = {
    "event_id": "HEART-EVT-0001",
    "project_root": "1co-TGPSC-Hold",
    "project_id": "NEBULA_N-001",
    "module_id": "N001-SYSTEM-HEART",
    "room_id": "RESEARCH-INBOX",
    "producer_id": "LOCAL-TEST",
    "source_ref": "https://example.org/source",
    "created_at": "2026-12-09T08:00:00+07:00",
    "discovered_at": "2026-12-09T08:01:00+07:00",
    "received_at": "2026-12-09T08:02:00+07:00",
    "evidence_status": "GITHUB_OBSERVED",
    "permission_status": "ALLOWED_WITHIN_SCOPE",
    "action_mode": "RECORD_ONLY",
    "payload": {"kind": "test"},
}


class SystemHeartTests(unittest.TestCase):
    def test_explicit_timezone_required(self):
        with self.assertRaises(ValueError):
            parse_time("2026-12-09T08:00:00")

    def test_verified_local_record_is_accepted_without_execution(self):
        result = evaluate(BASE)
        self.assertEqual(result["status"], "LOCAL_ACCEPTED")
        self.assertFalse(result["execution_authorized"])
        self.assertFalse(result["network_transmission"])
        self.assertFalse(result["upstream_mutation"])

    def test_user_reported_evidence_is_held(self):
        item = dict(BASE, evidence_status="USER_REPORTED")
        self.assertEqual(evaluate(item)["status"], "HOLD_EVIDENCE")

    def test_pending_permission_is_held(self):
        item = dict(BASE, permission_status="PERMISSION_PENDING")
        self.assertEqual(evaluate(item)["status"], "HOLD_PERMISSION")

    def test_external_action_is_held(self):
        item = dict(BASE, action_mode="SEND_TO_EXTERNAL_ROOM")
        self.assertEqual(evaluate(item)["status"], "HOLD_ACTION")

    def test_future_timestamp_is_held(self):
        item = dict(BASE, created_at="2026-12-09T08:10:00+07:00")
        self.assertEqual(evaluate(item)["status"], "HOLD_TIME")

    def test_received_before_discovery_is_held(self):
        item = dict(BASE, received_at="2026-12-09T08:00:00+07:00")
        self.assertEqual(evaluate(item)["status"], "HOLD_TIME")

    def test_append_and_hash_chain(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "heart.jsonl"
            first = append_decision(path, BASE)
            second = append_decision(path, dict(BASE, event_id="HEART-EVT-0002"))
            self.assertEqual(first["sequence"], 1)
            self.assertEqual(second["sequence"], 2)
            self.assertEqual(second["previous_hash"], first["record_hash"])
            self.assertTrue(verify_ledger(path)[0])
            self.assertEqual(len(read_ledger(path)), 2)

    def test_tampering_is_detected_and_blocks_append(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "heart.jsonl"
            append_decision(path, BASE)
            rows = read_ledger(path)
            rows[0]["room_id"] = "ALTERED"
            path.write_text(__import__("json").dumps(rows[0]) + "\n", encoding="utf-8")
            self.assertFalse(verify_ledger(path)[0])
            with self.assertRaises(ValueError):
                append_decision(path, BASE)


if __name__ == "__main__":
    unittest.main()
