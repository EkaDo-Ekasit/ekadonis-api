# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.706431+07:00; TIMEZONE=Asia/Bangkok
import unittest
from datetime import datetime, timezone
from simulator.araya_neural_junctions import build_junctions, validate_junctions, STAGES

class NeuralJunctionTests(unittest.TestCase):
    def setUp(self):
        self.links = [
            {"connection_id":"L1","source":"NODE-A","destination":"ROOM-A","channel":"INTERNAL"},
            {"connection_id":"L2","source":"NODE-B","destination":"ROOM-B","channel":"HTTPS"},
        ]
    def test_every_link_has_all_three_stages(self):
        events = build_junctions(self.links, datetime(2026,1,1,tzinfo=timezone.utc))
        self.assertEqual(len(events), 6)
        self.assertEqual(validate_junctions(events), [])
        self.assertEqual([e["stage"] for e in events[:3]], list(STAGES))
    def test_permission_and_execution_are_closed(self):
        events = build_junctions(self.links)
        self.assertTrue(all(e["permission_granted"] is False for e in events))
        self.assertTrue(all(e["execution_authorized"] is False for e in events))
    def test_duplicate_connection_rejected(self):
        with self.assertRaises(ValueError):
            build_junctions([self.links[0], self.links[0]])
    def test_missing_route_rejected(self):
        with self.assertRaises(ValueError):
            build_junctions([{"connection_id":"L3","source":"A"}])
    def test_reordered_stage_rejected(self):
        events = build_junctions(self.links)
        events[0]["sequence"] = 2
        self.assertTrue(any("sequence incomplete" in e or "stage order invalid" in e for e in validate_junctions(events)))
    def test_route_mutation_rejected(self):
        events = build_junctions(self.links)
        events[1]["destination"] = "UNEXPECTED"
        self.assertTrue(any("route identity changed" in e for e in validate_junctions(events)))

if __name__ == "__main__":
    unittest.main()
