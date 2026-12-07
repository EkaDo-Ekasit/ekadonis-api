"""Tests for the versionless NPC coordination engine."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.710434+07:00; TIMEZONE=Asia/Bangkok
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from simulator.npc_versionless_engine import (
    fixture, parse_timestamp, process, read_events, time_state,
)


class VersionlessEngineTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.ledger = Path(self.tmp.name) / "events.jsonl"
        self.now = datetime(2026, 12, 7, 11, 34, 24, tzinfo=timezone.utc)

    def tearDown(self):
        self.tmp.cleanup()

    def test_timezone_is_required(self):
        with self.assertRaises(ValueError):
            parse_timestamp("2026-12-07T11:34:24")

    def test_time_provenance_keeps_three_clocks(self):
        t = self.now.isoformat()
        result = time_state(t, t, t, 60)
        self.assertEqual(result["time_state"], "FRESH")
        self.assertIn("source_timestamp", result)
        self.assertIn("discovered_at", result)
        self.assertIn("received_at", result)

    def test_expired_data_is_held(self):
        old = self.now - timedelta(seconds=120)
        signal = fixture("NPC-OLD-0001", "https://alpha.example.org/x", old)
        signal["ttl_seconds"] = 30
        result = process(signal, self.ledger, self.now)
        self.assertEqual(result["status"], "HOLD_TIME")

    def test_future_clock_skew_is_held(self):
        future = self.now + timedelta(hours=1)
        signal = fixture("NPC-FUTURE-0001", "https://alpha.example.org/x", self.now)
        signal["created_at"] = future.isoformat()
        result = process(signal, self.ledger, self.now)
        self.assertEqual(result["status"], "HOLD_TIME")

    def test_local_signal_is_accepted_without_side_effects(self):
        signal = fixture("NPC-LOCAL-0001", "https://alpha.example.org/x", self.now)
        result = process(signal, self.ledger, self.now)
        self.assertEqual(result["status"], "ACCEPTED_LOCAL")
        event = read_events(self.ledger)[0]
        self.assertFalse(event["execution_authorized"])
        self.assertFalse(event["network_transmission"])
        self.assertFalse(event["credentials_accessed"])
        self.assertFalse(event["source_records_mutated"])

    def test_duplicate_signal_is_deduplicated(self):
        signal = fixture("NPC-DUP-0001", "https://alpha.example.org/x", self.now)
        process(signal, self.ledger, self.now)
        self.assertEqual(process(signal, self.ledger, self.now)["status"], "DUPLICATE_SIGNAL")

    def test_unknown_evidence_is_held(self):
        signal = fixture("NPC-HOLD-0001", "https://alpha.example.org/x", self.now)
        signal["evidence_status"] = "UNKNOWN"
        self.assertEqual(process(signal, self.ledger, self.now)["status"], "HOLD_EVIDENCE")

    def test_pending_permission_is_held(self):
        signal = fixture("NPC-HOLD-0002", "https://alpha.example.org/x", self.now)
        signal["permission_status"] = "PERMISSION_PENDING"
        self.assertEqual(process(signal, self.ledger, self.now)["status"], "HOLD_PERMISSION")

    def test_global_request_is_not_broadcast(self):
        signal = fixture("NPC-GLOBAL-0001", "https://alpha.example.org/x", self.now)
        signal["scope"] = "GLOBAL_REQUEST"
        self.assertEqual(process(signal, self.ledger, self.now)["status"], "HOLD_GLOBAL_REVIEW")

    def test_independent_origins_can_corroborate(self):
        original = fixture("NPC-SOURCE-0001", "https://alpha.example.org/a", self.now)
        process(original, self.ledger, self.now)
        corroboration = fixture("NPC-CORROBORATE-0001", "https://beta.example.net/b", self.now)
        corroboration["signal_type"] = "CORROBORATION"
        corroboration["target_signal_ids"] = ["NPC-SOURCE-0001"]
        self.assertEqual(process(corroboration, self.ledger, self.now)["status"], "CORROBORATED")

    def test_same_origin_does_not_count_as_independent(self):
        original = fixture("NPC-SOURCE-0002", "https://www.alpha.example.org/a", self.now)
        process(original, self.ledger, self.now)
        corroboration = fixture("NPC-CORROBORATE-0002", "https://alpha.example.org/b", self.now)
        corroboration["signal_type"] = "CORROBORATION"
        corroboration["target_signal_ids"] = ["NPC-SOURCE-0002"]
        self.assertEqual(process(corroboration, self.ledger, self.now)["status"], "HOLD_INSUFFICIENT_INDEPENDENT_SOURCES")

    def test_retraction_is_append_only_relation(self):
        original = fixture("NPC-SOURCE-0003", "https://alpha.example.org/a", self.now)
        process(original, self.ledger, self.now)
        retract = fixture("NPC-RETRACT-0003", "https://alpha.example.org/a", self.now)
        retract["signal_type"] = "RETRACTION"
        retract["target_signal_ids"] = ["NPC-SOURCE-0003"]
        self.assertEqual(process(retract, self.ledger, self.now)["status"], "RELATION_RECORDED")
        self.assertEqual(len(read_events(self.ledger)), 2)

    def test_supersession_is_append_only_relation(self):
        original = fixture("NPC-SOURCE-0004", "https://alpha.example.org/a", self.now)
        process(original, self.ledger, self.now)
        replacement = fixture("NPC-SUPERSEDE-0004", "https://alpha.example.org/b", self.now)
        replacement["signal_type"] = "SUPERSESSION"
        replacement["target_signal_ids"] = ["NPC-SOURCE-0004"]
        self.assertEqual(process(replacement, self.ledger, self.now)["status"], "RELATION_RECORDED")
        self.assertEqual(len(read_events(self.ledger)), 2)


if __name__ == "__main__":
    unittest.main()
