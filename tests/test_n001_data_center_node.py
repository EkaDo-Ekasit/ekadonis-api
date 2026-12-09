import unittest
from scripts.validate_n001_data_center_node import validate

class DataCenterNodeTests(unittest.TestCase):
    def test_structural_package(self):
        self.assertTrue(validate())

if __name__ == "__main__":
    unittest.main()
