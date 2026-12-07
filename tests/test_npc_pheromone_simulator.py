"""Unit tests for the offline NPC signal simulator."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.709007+07:00; TIMEZONE=Asia/Bangkok
import json
import tempfile
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path

from simulator.npc_pheromone_simulator import (
    demo_signal,
    process_signal,
    read_ledger,
    validate_signal,
)


class NPCSimulatorTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.ledger = Path(self.temp.name) / "npc-ledger.jsonl"
        self.now = datetime(2026, 12, 7, 0, 0, tzinfo=timezone.utc)

    def tearDown(self):
        self.temp.cleanup()

    def signal(self, suffix="0001"):
        return demo_signal(f"NPC-TEST-{suffix}", now=self.now)

    def test_valid_local_signal_is_accepted_without_execution(self):
        result = process_signal(self.signal(), self.ledger, now=self.now)
        self.assertEqual(result["event"], "LOCAL_ACCEPTED")
        event = read_ledger(self.ledger)[0]
        self.assertFalse(event["execution_authorized"])
        self.assertFalse(event["source_records_mutated"])

    def test_duplicate_signal_id_is_deduplicated(self):
        signal = self.signal()
        process_signal(signal, self.ledger, now=self.now)
        result = process_signal(signal, self.ledger, now=self.now)
        self.assertEqual(result["event"], "DUPLICATE_SIGNAL")
        self.assertEqual(len(read_ledger(self.ledger)), 1)

    def test_duplicate_delivery_id_is_deduplicated(self):
        first = self.signal("0001")
        second = self.signal("0002")
        second["delivery_id"] = first["delivery_id"]
        process_signal(first, self.ledger, now=self.now)
        result = process_signal(second, self.ledger, now=self.now)
        self.assertEqual(result["event"], "DUPLICATE_DELIVERY")

    def test_unknown_evidence_is_held(self):
        signal = self.signal()
        signal["evidence_status"] = "UNKNOWN"
        result = process_signal(signal, self.ledger, now=self.now)
        self.assertEqual(result["event"], "HOLD_EVIDENCE")

    def test_permission_pending_is_held(self):
        signal = self.signal()
        signal["permission_status"] = "PERMISSION_PENDING"
        result = process_signal(signal, self.ledger, now=self.now)
        self.assertEqual(result["event"], "HOLD_PERMISSION")

    def test_global_request_is_not_broadcast(self):
        signal = self.signal()
        signal["scope"] = "GLOBAL_REQUEST"
        result = process_signal(signal, self.ledger, now=self.now)
        self.assertEqual(result["event"], "HOLD_GLOBAL_REVIEW")

    def test_expired_signal_is_marked_expired_and_preserved(self):
        signal = self.signal()
        signal["ttl_seconds"] = 60
        later = self.now + timedelta(seconds=61)
        result = process_signal(signal, self.ledger, now=later)
        self.assertEqual(result["event"], "EXPIRED")
        self.assertEqual(len(read_ledger(self.ledger)), 1)

    def test_hop_limit_holds_signal(self):
        signal = self.signal()
        signal["hop_count"] = 4
        signal["max_hops"] = 4
        result = process_signal(signal, self.ledger, now=self.now)
        self.assertEqual(result["event"], "HOLD_MAX_HOPS")

    def test_invalid_action_mode_is_rejected(self):
        signal = self.signal()
        signal["action_mode"] = "EXECUTE"
        result = process_signal(signal, self.ledger, now=self.now)
        self.assertEqual(result["event"], "REJECTED")

    def test_missing_source_is_not_silently_accepted(self):
        signal = self.signal()
        signal["source_refs"] = []
        self.assertEqual(validate_signal(signal), [])
        signal["evidence_status"] = "PENDING"
        result = process_signal(signal, self.ledger, now=self.now)
        self.assertEqual(result["event"], "HOLD_EVIDENCE")

    def test_rejected_event_does_not_authorize_execution(self):
        signal = self.signal()
        signal["signal_type"] = "UNKNOWN_TYPE"
        result = process_signal(signal, self.ledger, now=self.now)
        self.assertEqual(result["event"], "REJECTED")
        event = read_ledger(self.ledger)[0]
        self.assertFalse(event.get("execution_authorized", False))

    def test_ledger_is_append_only_across_processing(self):
        process_signal(self.signal("0001"), self.ledger, now=self.now)
        process_signal(self.signal("0002"), self.ledger, now=self.now)
        lines = self.ledger.read_text(encoding="utf-8").splitlines()
        self.assertEqual(len(lines), 2)
        self.assertEqual(len(read_ledger(self.ledger)), 2)
        for line in lines:
            self.assertEqual(json.loads(line)["record_type"], "NPC_EVENT")


if __name__ == "__main__":
    unittest.main()
