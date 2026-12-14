"""Tests for the NEBULA Electron context reader."""
from __future__ import annotations

import unittest
from datetime import datetime, timezone

from plugin_bridge.electron_context import ElectronReader, NebulaResponseProtocol


class FixedClock:
    def __call__(self):
        return datetime(2026, 12, 14, 9, 0, tzinfo=timezone.utc)


class ElectronReaderTests(unittest.TestCase):
    def test_reads_context_and_marks_context_only(self):
        reader = ElectronReader(clock=FixedClock())
        result = reader.read_before_reply({
            "goes_noaa": {"source": "NOAA"},
            "electron_transport": {"state": "SIMULATED"},
            "proton_gradient": {"delta_pH": 0.4},
            "atp_simulation": {"atp": 12},
        })
        self.assertEqual(result.evidence_status, "CONTEXT_ONLY")
        self.assertEqual(result.electron_transport["state"], "SIMULATED")
        self.assertEqual(result.last_read_utc, "2026-12-14T09:00:00+00:00")

    def test_external_data_is_attached_but_not_called_verified(self):
        reader = ElectronReader(clock=FixedClock())
        result = reader.read_before_reply({}, {"kp_index": 3})
        self.assertEqual(result.evidence_status, "SOURCE_PROVIDED")
        self.assertEqual(result.goes_noaa["kp_index"], 3)

    def test_does_not_mutate_caller_data(self):
        reader = ElectronReader(clock=FixedClock())
        source = {"goes_noaa": {"flux": [1, 2]}}
        external = {"new_value": 3}
        reader.read_before_reply(source, external)
        self.assertNotIn("new_value", source["goes_noaa"])
        self.assertEqual(external, {"new_value": 3})

    def test_invalid_context_is_rejected(self):
        reader = ElectronReader(clock=FixedClock())
        with self.assertRaises(TypeError):
            reader.read_before_reply([])

    def test_protocol_emits_policy_and_optional_ledger_event(self):
        class Store:
            def __init__(self):
                self.events = []
            def append_event(self, event_type, payload):
                self.events.append((event_type, payload))

        store = Store()
        protocol = NebulaResponseProtocol(event_store=store)
        result = protocol.prepare_reply("hello", {"atp_simulation": {"mode": "SIM"}})
        self.assertTrue(result["response_policy"]["host_hook_required"])
        self.assertEqual(len(store.events), 1)
        self.assertEqual(store.events[0][0], "ELECTRON_CONTEXT_READ")


if __name__ == "__main__":
    unittest.main()
