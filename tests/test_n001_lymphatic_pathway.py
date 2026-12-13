import unittest
from scripts.validate_n001_lymphatic_pathway import validate
class LymphaticPathwayTests(unittest.TestCase):
 def test_structural_registry_and_six_rooms(self):
  self.assertTrue(validate())
if __name__=="__main__": unittest.main()
