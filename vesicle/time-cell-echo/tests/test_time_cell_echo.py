import importlib.util
import tempfile
import unittest
from pathlib import Path

MODULE_PATH = Path(__file__).resolve().parents[1] / "time_cell_echo.py"
SPEC = importlib.util.spec_from_file_location("time_cell_echo", MODULE_PATH)
echo = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(echo)


class TimeCellEchoTests(unittest.TestCase):
    def test_append_and_verify_chain(self):
        first = echo.create_event([], "test-source", "read-only:test", "first")
        second = echo.create_event([first], "test-source", "read-only:test", "second")
        ok, detail = echo.verify_events([first, second])
        self.assertTrue(ok, detail)
        self.assertEqual(second["previous_hash"], first["event_hash"])
        self.assertEqual(second["sequence"], 2)

    def test_default_is_hold_and_simulation(self):
        event = echo.create_event([], "unknown", "unapproved", "do not execute")
        self.assertEqual(event["permission"], "HOLD")
        self.assertEqual(event["state"], "SIMULATION_ONLY")

    def test_tampering_is_detected(self):
        event = echo.create_event([], "source", "scope", "original")
        event["message"] = "altered"
        ok, detail = echo.verify_events([event])
        self.assertFalse(ok)
        self.assertIn("event_hash mismatch", detail)

    def test_broken_chain_is_detected(self):
        first = echo.create_event([], "source", "scope", "one")
        second = echo.create_event([first], "source", "scope", "two")
        second["previous_hash"] = echo.ZERO_HASH
        second["event_hash"] = echo.digest(second)
        ok, detail = echo.verify_events([first, second])
        self.assertFalse(ok)
        self.assertIn("previous_hash mismatch", detail)

    def test_append_refuses_corrupt_ledger(self):
        event = echo.create_event([], "source", "scope", "one")
        event["message"] = "tampered"
        with self.assertRaises(ValueError):
            echo.create_event([event], "source", "scope", "two")

    def test_file_round_trip(self):
        with tempfile.TemporaryDirectory() as temp:
            ledger = Path(temp) / "events.jsonl"
            event = echo.create_event([], "local", "read-only", "receipt")
            echo.append_event(ledger, event)
            loaded = echo.read_ledger(ledger)
            self.assertEqual(loaded, [event])
            self.assertTrue(echo.verify_events(loaded)[0])


if __name__ == "__main__":
    unittest.main()
