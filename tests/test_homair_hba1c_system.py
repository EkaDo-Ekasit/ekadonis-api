import unittest
from scripts.validate_homair_hba1c_system import validate
class HOMAIRHbA1cTests(unittest.TestCase):
    def test_homair_hba1c_system_structure(self):
        self.assertTrue(validate())
if __name__ == "__main__":
    unittest.main()
