import unittest
from scripts.validate_homair_system import validate
class HOMAIRTests(unittest.TestCase):
    def test_homair_structure(self):
        self.assertTrue(validate())
if __name__ == "__main__":
    unittest.main()
