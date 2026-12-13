import unittest
from scripts.validate_ft3_system import validate

class FT3SystemTests(unittest.TestCase):
    def test_ft3_structure(self):
        validate()

if __name__ == "__main__":
    unittest.main()
