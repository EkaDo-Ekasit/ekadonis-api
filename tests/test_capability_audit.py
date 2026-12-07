# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.708112+07:00; TIMEZONE=Asia/Bangkok
import unittest

from tools.capability_audit import audit


class CapabilityRegistryAuditTests(unittest.TestCase):
    def test_registry_and_schema_pass_policy_audit(self):
        self.assertEqual(audit(), [])


if __name__ == "__main__":
    unittest.main()
