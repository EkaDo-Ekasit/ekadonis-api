# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.702431+07:00; TIMEZONE=Asia/Bangkok
import unittest
from datetime import datetime, timezone

from simulator.araya_cardiac_cycle_echo import (
    PHASES, build_cycles, validate_stream,
)


class CardiacCycleEchoTests(unittest.TestCase):
    def setUp(self):
        self.start = datetime(2026, 12, 6, tzinfo=timezone.utc)

    def test_phase_order_and_complete_cycles(self):
        events = build_cycles(["N1"], ["R1"], 2, self.start)
        self.assertEqual([e["phase"] for e in events], list(PHASES) * 2)
        self.assertEqual(validate_stream(events), [])

    def test_node_room_streams_are_isolated(self):
        events = build_cycles(["N1", "N2"], ["R1", "R2"], 1, self.start)
        self.assertEqual(len(events), 16)
        self.assertEqual(len({e["event_id"] for e in events}), 16)
        self.assertEqual(validate_stream(events), [])

    def test_no_real_execution(self):
        events = build_cycles(["N1"], ["R1"], 1, self.start)
        self.assertTrue(all(e["execution_authorized"] is False for e in events))
        self.assertTrue(all(e["status"] == "simulated" for e in events))

    def test_incomplete_cycle_rejected(self):
        events = build_cycles(["N1"], ["R1"], 1, self.start)
        self.assertTrue(validate_stream(events[:-1]))

    def test_out_of_order_phase_rejected(self):
        events = build_cycles(["N1"], ["R1"], 1, self.start)
        events[1]["phase"], events[2]["phase"] = events[2]["phase"], events[1]["phase"]
        self.assertTrue(validate_stream(events))

    def test_duplicate_ids_rejected(self):
        events = build_cycles(["N1"], ["R1"], 1, self.start)
        events[1]["event_id"] = events[0]["event_id"]
        self.assertTrue(validate_stream(events))

    def test_invalid_inputs_rejected(self):
        with self.assertRaises(ValueError):
            build_cycles([], ["R1"])
        with self.assertRaises(ValueError):
            build_cycles(["N1"], ["R1"], 0)

    def test_naive_timestamp_rejected(self):
        with self.assertRaises(ValueError):
            build_cycles(["N1"], ["R1"], start_time=datetime(2026, 12, 6))


if __name__ == "__main__":
    unittest.main()
