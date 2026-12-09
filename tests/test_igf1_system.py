import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from validate_igf1_system import validate

class IGF1SystemTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.payload = json.loads((ROOT / "research/igf1/IGF1_SYSTEM.json").read_text(encoding="utf-8"))

    def test_module_contract(self):
        self.assertTrue(validate(self.payload))

    def test_six_room_coverage(self):
        self.assertEqual({x["room_code"] for x in self.payload["room_paths"]}, {"01","02","03","04","05","06"})

    def test_not_mdp(self):
        self.assertFalse(self.payload["identity_firewall"]["IGF1_is_mitochondrial_derived_peptide"])

    def test_no_enhancement_dosing(self):
        self.assertTrue(self.payload["risk_guardrails"]["no_hormone_dosing_or_self_administration_guidance"])

if __name__ == "__main__":
    unittest.main()
