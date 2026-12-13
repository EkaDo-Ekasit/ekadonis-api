import os
import tempfile
import unittest

from plugin_bridge.registry import PluginRegistry
from plugin_bridge.store import EventStore
from plugin_bridge.engine import OmniLoop


class FakeAdapter:
    def healthcheck(self):
        return True

    def invoke(self, action, payload, token):
        return {"action": action, "echo": payload}


class PluginBridgeTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.store = EventStore(os.path.join(self.tmp.name, "test.sqlite3"))
        self.registry = PluginRegistry(self.store)

    def tearDown(self):
        self.tmp.cleanup()

    def register(self, **overrides):
        spec = {
            "plugin_id": "demo.connector",
            "provider": "demo",
            "display_name": "Demo connector",
            "allowed_actions": ["echo"],
        }
        spec.update(overrides)
        return self.registry.register(spec)

    def test_status_is_not_connected_without_adapter(self):
        self.register()
        self.assertEqual(self.registry.check_status("demo.connector")["status"], "ADAPTER_MISSING")

    def test_allowlisted_action_works_with_live_adapter(self):
        self.register()
        self.registry.bind_adapter("demo.connector", FakeAdapter())
        result = OmniLoop(self.registry, self.store).run({
            "plugin_id": "demo.connector", "action": "echo", "payload": {"x": 1}
        })
        self.assertTrue(result["ok"])
        self.assertEqual(result["result"]["echo"], {"x": 1})
        self.assertEqual(result["trace"], ["IMPULSE", "BUFFER", "WISDOM", "ACTION", "LEARNING"])

    def test_non_allowlisted_action_fails_closed(self):
        self.register()
        self.registry.bind_adapter("demo.connector", FakeAdapter())
        result = OmniLoop(self.registry, self.store).run({
            "plugin_id": "demo.connector", "action": "delete_all", "payload": {}
        })
        self.assertFalse(result["ok"])
        self.assertEqual(result["mode"], "FAIL_CLOSED")

    def test_event_ledger_rejects_update_and_delete(self):
        self.store.append_event("TEST", {"ok": True})
        import sqlite3
        with sqlite3.connect(self.store.database) as db:
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("UPDATE bridge_events SET event_type='CHANGED' WHERE seq=1")
            with self.assertRaises(sqlite3.IntegrityError):
                db.execute("DELETE FROM bridge_events WHERE seq=1")


if __name__ == "__main__":
    unittest.main()
