import json
import unittest
from pathlib import Path
from scripts.validate_promethium_reference import validate

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "research/elements/promethium/PROMETHIUM_REFERENCE.json"
CROSS = ROOT / "research/elements/promethium/PROMETHIUM_CROSS_ROOM_MAP.json"

class PromethiumReferenceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(DATA.read_text(encoding="utf-8"))
        cls.cross = json.loads(CROSS.read_text(encoding="utf-8"))

    def test_reference_and_crossroom_map(self):
        self.assertTrue(validate(self.data, self.cross))

    def test_rejects_stable_isotope_claim(self):
        altered = json.loads(json.dumps(self.data))
        altered["isotopes"]["stable_isotopes"] = ["147Pm"]
        with self.assertRaises(AssertionError):
            validate(altered, self.cross)

    def test_rejects_standard_atomic_weight(self):
        altered = json.loads(json.dumps(self.data))
        altered["identity"]["standard_atomic_weight"] = 145
        with self.assertRaises(AssertionError):
            validate(altered, self.cross)

    def test_keeps_synthetic_fixture_separate(self):
        altered = json.loads(json.dumps(self.data))
        altered["synthetic_test_fixture"]["classification"] = "MEASURED_DATA"
        with self.assertRaises(AssertionError):
            validate(altered, self.cross)

    def test_requires_all_six_room_routes(self):
        altered = json.loads(json.dumps(self.cross))
        altered["rooms"] = altered["rooms"][:-1]
        with self.assertRaises(AssertionError):
            validate(self.data, altered)

if __name__ == "__main__":
    unittest.main()
