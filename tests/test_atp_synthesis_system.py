import unittest
from scripts.validate_atp_synthesis_system import validate

class ATPSynthesisSystemTest(unittest.TestCase):
    def test_registry_sources_rooms_and_simulation_boundary(self):
        self.assertTrue(validate())

if __name__ == "__main__":
    unittest.main()
