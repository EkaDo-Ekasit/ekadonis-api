import json
import unittest
from pathlib import Path
from scripts.validate_holmium_reference import validate

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "research/elements/holmium/HOLMIUM_REFERENCE.json"
CROSS = ROOT / "research/elements/holmium/HOLMIUM_CROSS_ROOM_MAP.json"

class HolmiumReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(DATA.read_text(encoding="utf-8"))
        cls.cross = json.loads(CROSS.read_text(encoding="utf-8"))

    def test_reference_and_crossroom_map(self):
        self.assertTrue(validate(self.data, self.cross))

    def test_rejects_isotope_collapse(self):
        altered = json.loads(json.dumps(self.data))
        altered["isotopes"]["natural"]["isotope"] = "166Ho"
        with self.assertRaises(AssertionError):
            validate(altered, self.cross)

    def test_rejects_nutrient_claim(self):
        altered = json.loads(json.dumps(self.data))
        altered["chemistry"]["no_assumed_biological_role"] = False
        with self.assertRaises(AssertionError):
            validate(altered, self.cross)

    def test_requires_all_six_room_routes(self):
        altered = json.loads(json.dumps(self.cross))
        altered["rooms"] = altered["rooms"][:-1]
        with self.assertRaises(AssertionError):
            validate(self.data, altered)

if __name__ == "__main__":
    unittest.main()
