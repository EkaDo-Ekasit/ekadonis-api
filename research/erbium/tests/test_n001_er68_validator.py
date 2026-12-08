import json
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from n001_er68_validator import validate_dataset,validate_synthetic_case

class Er68ReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data=json.loads((ROOT/"ER68_REFERENCE_DATASET.json").read_text())
    def test_reference_dataset_validates(self):
        self.assertEqual(validate_dataset(self.data)["status"],"PASS")
    def test_isotope_abundance_closes_to_100_percent(self):
        self.assertAlmostEqual(sum(x["abundance_percent"] for x in self.data["natural_isotopes"]),100.0,places=2)
    def test_all_reference_isotopes_have_source_ids(self):
        self.assertTrue(all(x.get("source_id") for x in self.data["natural_isotopes"]))
    def test_synthetic_controls_have_explicit_synthetic_ids(self):
        for case in self.data["synthetic_test_data"]:
            self.assertTrue(case["id"].startswith("SYNTH-"))
            self.assertTrue(case["is_synthetic"])
    def test_synthetic_good_control_passes(self):
        self.assertEqual(validate_synthetic_case(self.data["synthetic_test_data"][0])["status"],"PASS")
    def test_synthetic_bad_cases_hold(self):
        for case in self.data["synthetic_test_data"][1:]:
            self.assertEqual(validate_synthetic_case(case)["status"],"HOLD")

if __name__=="__main__":
    unittest.main()
