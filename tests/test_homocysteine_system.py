import unittest
from scripts.validate_homocysteine_system import validate
class HomocysteineSystemTest(unittest.TestCase):
    def test_structure_and_guardrails(self):
        self.assertTrue(validate())
if __name__ == "__main__":
    unittest.main()
