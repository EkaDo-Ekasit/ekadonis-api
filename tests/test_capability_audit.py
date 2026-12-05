import unittest

from tools.capability_audit import audit


class CapabilityRegistryAuditTests(unittest.TestCase):
    def test_registry_and_schema_pass_policy_audit(self):
        self.assertEqual(audit(), [])


if __name__ == "__main__":
    unittest.main()
