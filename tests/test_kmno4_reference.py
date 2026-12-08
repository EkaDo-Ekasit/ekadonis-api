import copy, json, unittest
from pathlib import Path
from scripts.validate_kmno4_reference import validate
DATA=json.loads((Path(__file__).resolve().parents[1]/"research/compounds/potassium-permanganate/KMNO4_REFERENCE.json").read_text(encoding="utf-8"))
class KMnO4Tests(unittest.TestCase):
 def test_reference_valid(self): self.assertEqual(validate(DATA),9)
 def test_wrong_formula_fails(self):
  d=copy.deepcopy(DATA); d["identity"]["formula"]="MnO2"
  with self.assertRaises(AssertionError): validate(d)
 def test_manganese_oxidation_state_fails(self):
  d=copy.deepcopy(DATA); d["chemistry"]["oxidation_state"]="Mn is +2"
  with self.assertRaises(AssertionError): validate(d)
 def test_nutritional_claim_fails(self):
  d=copy.deepcopy(DATA); d["biology_firewall"]["nutritional_status"]="KMnO4 is a nutrient"
  with self.assertRaises(AssertionError): validate(d)
 def test_missing_safety_exclusion_fails(self):
  d=copy.deepcopy(DATA); d["safety_exclusions"].remove("NO_KMNO4_SYNTHESIS")
  with self.assertRaises(AssertionError): validate(d)
 def test_mnsod_crosslink_not_causal(self):
  d=copy.deepcopy(DATA); d["crosslinks"][2]["status"]="SUPPORTED"
  with self.assertRaises(AssertionError): validate(d)
if __name__=="__main__": unittest.main()
