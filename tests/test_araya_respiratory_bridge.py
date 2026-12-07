# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.706948+07:00; TIMEZONE=Asia/Bangkok
import json
import tempfile
import unittest
from pathlib import Path
from simulator.araya_respiratory_bridge import make_handoff, search_local, write_handoff

class RespiratoryBridgeTests(unittest.TestCase):
    def test_searches_only_selected_local_roots(self):
        with tempfile.TemporaryDirectory() as temp:
            root = Path(temp) / "chosen"
            root.mkdir()
            (root / "note.md").write_text("HIPPOCAMPUS keeps provenance\n", encoding="utf-8")
            results = search_local([str(root)], "hippocampus provenance")
            self.assertEqual(len(results), 1)
            self.assertEqual(results[0]["verification_status"], "UNVERIFIED")
            self.assertFalse(results[0]["execution_authorized"])

    def test_no_query_returns_no_results(self):
        self.assertEqual(search_local([], "   "), [])

    def test_handoff_keeps_governance_gates_closed(self):
        payload = make_handoff([], "test")
        self.assertFalse(payload["governance"]["execution_authorized"])
        self.assertFalse(payload["governance"]["external_transmission_authorized"])
        self.assertTrue(payload["governance"]["human_review_required"])

    def test_export_refuses_to_overwrite(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "handoff.json"
            payload = make_handoff([], "test")
            write_handoff(str(target), payload)
            with self.assertRaises(FileExistsError):
                write_handoff(str(target), payload)
            self.assertEqual(json.loads(target.read_text(encoding="utf-8"))["status"], "SIMULATED")

if __name__ == "__main__":
    unittest.main()
