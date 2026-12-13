import unittest
from scripts.validate_phosphate_system import validate

class PhosphateSystemTest(unittest.TestCase):
    def test_structure_sources_crosslinks_and_guardrails(self):
        self.assertTrue(validate())

if __name__ == "__main__":
    unittest.main()
