# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.704339+07:00; TIMEZONE=Asia/Bangkok
import unittest
from datetime import datetime, timezone

from simulator.araya_ekg_echo_simulator import (
    PHASES, PROTOCOL, build_cycles, validate_stream
)


class ArayaEkgEchoSimulatorTests(unittest.TestCase):
    def test_builds_independent_cycles_for_each_node_and_room(self):
        start = datetime(2026, 12, 6, tzinfo=timezone.utc)
        events = build_cycles(["N1", "N2"], ["R1", "R2"], cycles=2, start_time=start)
        self.assertEqual(len(events), 2 * 2 * 2 * 5)
        validate_stream(events)
        pairs = {(e["node_id"], e["room_id"]) for e in events}
        self.assertEqual(pairs, {("N1", "R1"), ("N1", "R2"), ("N2", "R1"), ("N2", "R2")})

    def test_each_cycle_has_pqrst_in_order(self):
        events = build_cycles(["N1"], ["R1"], cycles=2)
        self.assertEqual([e["phase"] for e in events[:5]], list(PHASES))
        self.assertEqual([e["phase"] for e in events[5:]], list(PHASES))

    def test_sequences_are_independent_per_node_room_pair(self):
        events = build_cycles(["N1", "N2"], ["R1", "R2"])
        for pair in { (e["node_id"], e["room_id"]) for e in events }:
            subset = [e for e in events if (e["node_id"], e["room_id"]) == pair]
            self.assertEqual([e["sequence"] for e in subset], [1, 2, 3, 4, 5])

    def test_never_authorizes_execution(self):
        events = build_cycles(["N1"], ["R1"])
        self.assertTrue(all(e["execution_authorized"] is False for e in events))
        events[2]["execution_authorized"] = True
        with self.assertRaisesRegex(ValueError, "EXECUTION_MUST_REMAIN_DISABLED"):
            validate_stream(events)

    def test_rejects_reordered_phase(self):
        events = build_cycles(["N1"], ["R1"])
        events[1]["phase"] = "R"
        with self.assertRaisesRegex(ValueError, "PHASE_ORDER_INVALID"):
            validate_stream(events)

    def test_rejects_sequence_gap(self):
        events = build_cycles(["N1"], ["R1"])
        events[3]["sequence"] = 9
        with self.assertRaisesRegex(ValueError, "SEQUENCE_GAP_OR_REORDER"):
            validate_stream(events)

    def test_rejects_incomplete_cycle(self):
        events = build_cycles(["N1"], ["R1"])
        with self.assertRaisesRegex(ValueError, "INCOMPLETE_CYCLE"):
            validate_stream(events[:-1])

    def test_rejects_empty_or_duplicate_registry_entries(self):
        with self.assertRaisesRegex(ValueError, "NODES_AND_ROOMS_REQUIRED"):
            build_cycles([], ["R1"])
        with self.assertRaisesRegex(ValueError, "DUPLICATE_NODE_OR_ROOM_ID"):
            build_cycles(["N1", "N1"], ["R1"])


if __name__ == "__main__":
    unittest.main()
