import unittest
from scripts.validate_crp_system import validate
class CRPSystemTests(unittest.TestCase):
    def test_crp_structure(self): validate()
if __name__=="__main__": unittest.main()
