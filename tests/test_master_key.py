import unittest

from scripts.master_key import evaluate_key_metadata


NOW = "2026-12-09T12:00:00Z"
VALID_KEY = {
    "key_id": "N001-KEY-TEST-001",
    "status": "ACTIVE",
    "scopes": ["room:science-lab:read"],
    "not_before": "2026-12-01T00:00:00Z",
    "expires_at": "2027-01-01T00:00:00Z",
    "public_key_fingerprint": "sha256:synthetic-test-fingerprint",
}
REGISTRY = {"keys": [VALID_KEY]}


class MasterKeyMetadataTests(unittest.TestCase):
    def test_valid_metadata_never_grants_access(self):
        result = evaluate_key_metadata(REGISTRY, VALID_KEY["key_id"], "room:science-lab:read", NOW)
        self.assertEqual(result["status"], "HOLD_CRYPTOGRAPHIC_VERIFICATION_REQUIRED")
        self.assertFalse(result["authenticated"])
        self.assertFalse(result["access_granted"])

    def test_unknown_key_denied(self):
        self.assertEqual(evaluate_key_metadata(REGISTRY, "missing", "room:x:read", NOW)["status"], "DENY_UNKNOWN_KEY")

    def test_scope_mismatch_denied(self):
        self.assertEqual(evaluate_key_metadata(REGISTRY, VALID_KEY["key_id"], "room:x:write", NOW)["status"], "DENY_SCOPE_MISMATCH")

    def test_revoked_or_suspended_key_denied(self):
        for state in ("REVOKED", "SUSPENDED", "EXPIRED", "PENDING_ENROLLMENT", "ROTATION_PENDING"):
            with self.subTest(state=state):
                key = dict(VALID_KEY, status=state)
                self.assertEqual(evaluate_key_metadata({"keys": [key]}, key["key_id"], "room:science-lab:read", NOW)["status"], "DENY_REVOKED_OR_INACTIVE")

    def test_not_yet_valid_and_expired(self):
        future = dict(VALID_KEY, not_before="2026-12-10T00:00:00Z")
        old = dict(VALID_KEY, expires_at="2026-12-09T11:59:59Z")
        self.assertEqual(evaluate_key_metadata({"keys": [future]}, future["key_id"], "room:science-lab:read", NOW)["status"], "DENY_NOT_YET_VALID")
        self.assertEqual(evaluate_key_metadata({"keys": [old]}, old["key_id"], "room:science-lab:read", NOW)["status"], "DENY_EXPIRED")

    def test_private_material_is_rejected(self):
        key = dict(VALID_KEY, private_key="DO_NOT_STORE")
        self.assertEqual(evaluate_key_metadata({"keys": [key]}, key["key_id"], "room:science-lab:read", NOW)["status"], "HOLD_INVALID_METADATA")

    def test_duplicate_key_id_is_denied(self):
        self.assertEqual(evaluate_key_metadata({"keys": [VALID_KEY, dict(VALID_KEY)]}, VALID_KEY["key_id"], "room:science-lab:read", NOW)["status"], "DENY_UNKNOWN_KEY")

    def test_invalid_registry_or_time_is_held(self):
        self.assertEqual(evaluate_key_metadata({}, "x", "room:x:read", NOW)["status"], "HOLD_INVALID_METADATA")
        self.assertEqual(evaluate_key_metadata(REGISTRY, VALID_KEY["key_id"], "room:science-lab:read", "not-a-time")["status"], "HOLD_INVALID_METADATA")
        naive = dict(VALID_KEY, expires_at="2027-01-01T00:00:00")
        self.assertEqual(evaluate_key_metadata({"keys": [naive]}, naive["key_id"], "room:science-lab:read", NOW)["status"], "HOLD_INVALID_METADATA")


if __name__ == "__main__":
    unittest.main()
