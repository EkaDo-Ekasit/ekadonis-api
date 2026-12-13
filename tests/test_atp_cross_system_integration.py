import unittest
from scripts.validate_atp_cross_system import validate

class ATPCrossSystemIntegrationTest(unittest.TestCase):
    def test_registry_sources_endpoints_and_six_rooms(self):
        self.assertTrue(validate())

if __name__ == "__main__":
    unittest.main()
