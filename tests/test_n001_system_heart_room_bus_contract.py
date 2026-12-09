"""Contract tests: the System Heart governs but does not imply live bus fanout."""
import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CONTRACT = ROOT / "integrations" / "N001_SYSTEM_HEART_ROOM_BUS_CONTRACT_20261209.json"

class SystemHeartRoomBusContractTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(CONTRACT.read_text(encoding="utf-8"))

    def test_provider_and_room_inventory(self):
        self.assertEqual(len(self.data["provider_ids"]), 17)
        self.assertEqual(len(set(self.data["provider_ids"])), 17)
        self.assertEqual(self.data["room_ids"], ["01", "02", "03", "04", "05", "06"])

    def test_fail_closed_and_no_implicit_external_execution(self):
        status = self.data["status"]
        self.assertTrue(status["core_present"])
        self.assertTrue(status["contract_staged"])
        self.assertFalse(status["provider_adapter_callsites_implemented"])
        self.assertFalse(status["room_subscriptions_verified"])
        self.assertFalse(status["live_external_sync"])
        self.assertFalse(status["account_wide_rollout"])
        self.assertTrue(self.data["system_heart"]["local_acceptance_does_not_authorize_external_action"])

    def test_record_only_is_the_only_implemented_action(self):
        self.assertEqual(self.data["system_heart"]["accepted_local_action"], "RECORD_ONLY")
        self.assertFalse(self.data["validation"]["external_network_calls"])

if __name__ == "__main__":
    unittest.main()
