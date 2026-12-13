import unittest

from scripts.door_latch import evaluate_latch


REQUEST = {
    "request_id": "SYNTHETIC-REQ-001",
    "subject_ref": "SYNTHETIC-SUBJECT-001",
    "resource_id": "room:science-lab",
    "action": "OPEN",
    "scope": "room:science-lab:read",
    "granted_scopes": ["room:science-lab:read"],
    "timestamp": "2026-12-09T12:00:00Z",
}


class DoorLatchTests(unittest.TestCase):
    def evaluate(self, request=None, key="KEY_METADATA_ACTIVE", proof="SYNTHETIC_VERIFIED", policy="ALLOW", mode="SIMULATION_ONLY"):
        return evaluate_latch(REQUEST if request is None else request, key, proof, policy, mode)

    def test_synthetic_authorized_request_opens_only_in_simulation(self):
        result = self.evaluate()
        self.assertEqual(result["state"], "SIMULATED_OPEN")
        self.assertFalse(result["actuated"])
        self.assertFalse(result["persistent_unlock"])

    def test_key_metadata_hold_does_not_open(self):
        result = self.evaluate(key="HOLD_CRYPTOGRAPHIC_VERIFICATION_REQUIRED")
        self.assertEqual(result["state"], "SIMULATED_CLOSED")
        self.assertEqual(result["reason"], "DENY_KEY_NOT_ACTIVE")

    def test_missing_or_unverified_crypto_proof_holds(self):
        result = self.evaluate(proof="UNKNOWN")
        self.assertEqual(result["state"], "HOLD_NO_ACTUATION")

    def test_lock_policy_must_allow(self):
        result = self.evaluate(policy="HOLD")
        self.assertEqual(result["state"], "SIMULATED_CLOSED")
        self.assertEqual(result["reason"], "DENY_LOCK_POLICY")

    def test_exact_scope_required(self):
        request = dict(REQUEST, scope="room:science-lab:write")
        result = self.evaluate(request=request)
        self.assertEqual(result["reason"], "DENY_SCOPE_MISMATCH")

    def test_unknown_or_missing_request_fields_fail_closed(self):
        self.assertEqual(self.evaluate(request={})["reason"], "DENY_INVALID_REQUEST")
        missing_subject = dict(REQUEST)
        del missing_subject["subject_ref"]
        self.assertEqual(self.evaluate(request=missing_subject)["reason"], "DENY_INVALID_REQUEST")

    def test_invalid_time_holds(self):
        request = dict(REQUEST, timestamp="not-a-time")
        self.assertEqual(self.evaluate(request=request)["reason"], "HOLD_INVALID_TIMESTAMP")

    def test_only_open_action_is_supported(self):
        request = dict(REQUEST, action="DELETE")
        self.assertEqual(self.evaluate(request=request)["reason"], "DENY_UNSUPPORTED_ACTION")

    def test_production_mode_never_actuates(self):
        result = self.evaluate(mode="PRODUCTION")
        self.assertEqual(result["state"], "HOLD_NO_ACTUATION")
        self.assertFalse(result["actuated"])

    def test_duplicate_or_replay_detection_is_out_of_scope(self):
        # The simulation has no persistent replay cache; production verifier must add one.
        result = self.evaluate()
        self.assertEqual(result["state"], "SIMULATED_OPEN")


if __name__ == "__main__":
    unittest.main()
