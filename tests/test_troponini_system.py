import unittest
from scripts.validate_troponini_system import validate
class TroponinISystemTests(unittest.TestCase):
    def test_troponini_system_structure(self):
        self.assertTrue(validate())
if __name__ == "__main__":
    unittest.main()
