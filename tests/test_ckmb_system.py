import unittest
from scripts.validate_ckmb_system import validate

class CKMBSystemTests(unittest.TestCase):
    def test_ckmb_system_structure(self):
        self.assertTrue(validate())

if __name__ == "__main__":
    unittest.main()
