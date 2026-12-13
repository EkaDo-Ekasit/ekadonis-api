import unittest
from pathlib import Path
import importlib.util

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "validate_cycle054_autonomic.py"
SPEC = importlib.util.spec_from_file_location("validate_cycle054_autonomic", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class TestCycle054Autonomic(unittest.TestCase):
    def test_full_structural_contract(self):
        MODULE.validate()

    def test_six_registered_rooms(self):
        self.assertEqual(len(MODULE.ROOMS), 6)
        self.assertEqual(len(set(MODULE.ROOMS)), 6)

    def test_no_default_numeric_balance_proxy(self):
        core = MODULE.load(MODULE.CORE)
        prohibited = core["model"]["state_representation"]["prohibited"]
        self.assertIn("single universal autonomic balance number", prohibited)
        self.assertIn("inferring whole-body autonomic state from HRV", prohibited)


if __name__ == "__main__":
    unittest.main()
