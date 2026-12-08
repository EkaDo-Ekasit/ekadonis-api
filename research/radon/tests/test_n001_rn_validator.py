import json
import unittest
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from n001_rn_validator import validate_dataset, validate_synthetic_case
DATA = json.loads((ROOT / "RN_REFERENCE_DATASET.json").read_text(encoding="utf-8"))

class RadonReferenceTests(unittest.TestCase):
    def test_element_identity(self):
        self.assertEqual(DATA["element"]["symbol"], "Rn")
        self.assertEqual(DATA["element"]["atomic_number"], 86)

    def test_reference_isotopes(self):
        self.assertEqual(validate_dataset(DATA)["status"], "PASS")

    def test_all_fixtures_are_explicitly_synthetic(self):
        for case in DATA["synthetic_test_data"]:
            self.assertTrue(case["is_synthetic"])
            self.assertTrue(case["id"].startswith("SYNTH-"))

    def test_duplicate_and_unsorted_isotopes_hold(self):
        for case in DATA["synthetic_test_data"]:
            if case["id"] in ("SYNTH-RN-DUPLICATE-ISOTOPE", "SYNTH-RN-UNSORTED-ISOTOPE"):
                self.assertEqual(validate_synthetic_case(case)["status"], "HOLD")

    def test_negative_concentration_holds(self):
        case = next(x for x in DATA["synthetic_test_data"] if x["id"] == "SYNTH-RN-NEGATIVE-CONCENTRATION")
        self.assertEqual(validate_synthetic_case(case)["status"], "HOLD")

    def test_who_boundary_is_review_not_safety_clearance(self):
        case = next(x for x in DATA["synthetic_test_data"] if x["id"] == "SYNTH-RN-REFERENCE-LEVEL-BOUNDARY")
        self.assertEqual(validate_synthetic_case(case)["status"], "REVIEW_REFERENCE_LEVEL")

if __name__ == "__main__":
    unittest.main()
