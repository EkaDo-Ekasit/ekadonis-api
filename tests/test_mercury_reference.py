import json
import unittest
from pathlib import Path
from scripts.validate_mercury_reference import validate

DATA = Path(__file__).resolve().parents[1] / "research/elements/mercury/MERCURY_REFERENCE.json"

class MercuryReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(DATA.read_text(encoding="utf-8"))

    def test_valid_reference(self):
        self.assertTrue(validate(self.data))

    def test_rejects_species_collapse(self):
        altered = json.loads(json.dumps(self.data))
        altered["species_firewall"] = altered["species_firewall"][:2]
        with self.assertRaises(AssertionError):
            validate(altered)

    def test_rejects_nutritional_role(self):
        altered = json.loads(json.dumps(self.data))
        altered["biology_and_environment"]["no_nutritional_role"] = ""
        with self.assertRaises(AssertionError):
            validate(altered)

    def test_requires_safety_exclusions(self):
        altered = json.loads(json.dumps(self.data))
        altered["safety_exclusions"] = []
        with self.assertRaises(AssertionError):
            validate(altered)

if __name__ == "__main__":
    unittest.main()
