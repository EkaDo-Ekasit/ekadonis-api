import copy
import json
import unittest
from pathlib import Path
from scripts.validate_pb82_reference import validate

DATA = json.loads((Path(__file__).resolve().parents[1] / "research/elements/lead/PB82_LEAD_TOXICOLOGY_REFERENCE.json").read_text(encoding="utf-8"))

class Pb82ReferenceTests(unittest.TestCase):
    def test_reference_passes(self):
        self.assertEqual(validate(DATA), 10)
    def test_wrong_atomic_number_fails(self):
        d=copy.deepcopy(DATA); d["identity"]["atomic_number"]=46
        with self.assertRaises(AssertionError): validate(d)
    def test_essential_nutrient_claim_fails(self):
        d=copy.deepcopy(DATA); d["biological_status"]["essentiality"]="Essential nutrient"
        with self.assertRaises(AssertionError): validate(d)
    def test_missing_safety_exclusion_fails(self):
        d=copy.deepcopy(DATA); d["safety_exclusions"].remove("NO_LEAD_EXTRACTION_OR_REFINING")
        with self.assertRaises(AssertionError): validate(d)
    def test_manganese_crosslink_stays_hold(self):
        d=copy.deepcopy(DATA); d["homeostasis_and_crosslinks"]["manganese"]["evidence_status"]="SUPPORTED"
        with self.assertRaises(AssertionError): validate(d)
    def test_reference_value_not_safe_threshold(self):
        d=copy.deepcopy(DATA); d["laboratory_reference"]["limitations"][1]="Reference value is safe"
        with self.assertRaises(AssertionError): validate(d)

if __name__ == "__main__": unittest.main()
