import importlib.util
import json
import unittest
from pathlib import Path

ENGINE_ROOT = Path(__file__).resolve().parents[1]
REPO_ROOT = ENGINE_ROOT.parents[1]
DATASET = json.loads((REPO_ROOT / "research/radon/RN_REFERENCE_DATASET.json").read_text(encoding="utf-8"))
BRIDGE = json.loads((ENGINE_ROOT / "N001_RN_REFERENCE_BRIDGE.json").read_text(encoding="utf-8"))

class NobleGasRadonReferenceBridgeTests(unittest.TestCase):
    def test_radon_is_registered_as_reference_only(self):
        self.assertEqual(BRIDGE["integration_mode"], "REFERENCE_ONLY_NOT_PROCESS_GAS")
        self.assertEqual(BRIDGE["source_dataset"], "research/radon/RN_REFERENCE_DATASET.json")
        self.assertFalse(BRIDGE["process_engine"]["radon_in_operational_gas_tuple"])

    def test_existing_operational_gas_scope_is_not_silently_expanded(self):
        path = ENGINE_ROOT / "n001_noble_gas_unified_engine.py"
        spec = importlib.util.spec_from_file_location("n001_ng_engine_radon_test", path)
        engine = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(engine)
        self.assertEqual(engine.GASES, ("He", "Ne", "Ar"))
        self.assertNotIn("Rn", engine.GASES)

    def test_radon_reference_is_radioactive_and_not_a_stable_isotope_set(self):
        self.assertEqual(DATASET["element"]["symbol"], "Rn")
        self.assertEqual(DATASET["element"]["atomic_number"], 86)
        self.assertEqual(DATASET["element"]["standard_atomic_weight_status"],
                         "NO_STANDARD_ATOMIC_WEIGHT; NO_STABLE_ISOTOPES")
        self.assertTrue(all(x["status"] == "REFERENCE" for x in DATASET["isotopes"]))

    def test_reference_bridge_has_no_physical_operations(self):
        safety = BRIDGE["safety"]
        self.assertFalse(safety["physical_synthesis"])
        self.assertFalse(safety["radioactive_material_handling"])
        self.assertFalse(safety["gas_generation"])
        self.assertFalse(safety["instrument_control"])

if __name__ == "__main__":
    unittest.main()
