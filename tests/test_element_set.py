import json
import unittest
from pathlib import Path
from scripts.validate_element_set import validate

DATA = Path(__file__).resolve().parents[1] / "research/elements/atomic-number-set-1-3-12-34-33-42-5-7-11/ELEMENT_SET.json"

class ElementSetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(DATA.read_text(encoding="utf-8"))

    def test_valid_reference(self):
        self.assertTrue(validate(self.data))

    def test_rejects_wrong_atomic_number_order(self):
        altered = json.loads(json.dumps(self.data))
        altered["elements"][0]["atomic_number"] = 2
        with self.assertRaises(AssertionError):
            validate(altered)

    def test_rejects_arsenic_as_nutrient(self):
        altered = json.loads(json.dumps(self.data))
        altered["elements"][4]["nutritional_status"] = "essential nutrient"
        with self.assertRaises(AssertionError):
            validate(altered)

    def test_requires_safety_boundaries(self):
        altered = json.loads(json.dumps(self.data))
        altered["safety_exclusions"] = []
        with self.assertRaises(AssertionError):
            validate(altered)

if __name__ == "__main__":
    unittest.main()
