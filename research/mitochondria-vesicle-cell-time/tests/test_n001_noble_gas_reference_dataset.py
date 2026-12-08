import importlib.util, json, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ENGINE_PATH = ROOT / "n001_noble_gas_unified_engine.py"
DATA_PATH = ROOT / "NOBLE_GAS_REFERENCE_DATASET_SYNTHETIC_2026-12-08.json"
REPO_ROOT = ROOT.parents[1]
REGISTRY_PATH = REPO_ROOT / "echo/heart/human-cell-time-organ-atlas/GLOBAL_CROSS_ROOM_REGISTRY.json"
ROOMS = ["01-genome-epigenome-atlas", "02-mitochondrial-peptide-atlas", "03-energy-ion-homeostasis", "04-organelle-vesicle-network", "05-organ-signal-network", "06-cell-time-aging-atlas"]
spec = importlib.util.spec_from_file_location("n001_noble_gas_engine", ENGINE_PATH)
engine = importlib.util.module_from_spec(spec)
spec.loader.exec_module(engine)

class SyntheticReferenceDatasetTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(DATA_PATH.read_text(encoding="utf-8"))
        cls.result = engine.validate(cls.data)

    def test_fixture_is_unambiguously_synthetic(self):
        notice = self.data["synthetic_notice"]
        self.assertIs(notice["is_synthetic"], True)
        self.assertIs(notice["real_sample"], False)
        self.assertIs(notice["certified_reference_material"], False)
        self.assertEqual(self.data["evidence_status"], "SYNTHETIC_NOT_REAL_MEASUREMENT")
        self.assertTrue(all(str(v).startswith("SYNTH-") for v in [
            self.data["noble_gases"]["bulk_composition"][0]["sample_id"],
            self.data["noble_gases"]["isotope_signature"][0]["sample_id"],
        ]))

    def test_all_four_noble_gas_layers_are_exercised(self):
        layers = self.result["layers"]
        self.assertEqual(layers["bulk_gas"]["records"], 1)
        self.assertEqual(layers["isotope_signature"]["records"], 3)
        self.assertEqual(layers["inventory"]["records"], 2)
        self.assertEqual(layers["inventory"]["derived_net_inventory_intervals"], 3)
        self.assertEqual(layers["recovery_efficiency"]["records"], 3)
        self.assertEqual(layers["recovery_efficiency"]["derived_recovery_results"], 3)

    def test_recovery_is_species_specific_and_separate_from_purity(self):
        got = {r["gas"]: r for r in self.result["derived_recovery_efficiency"]}
        self.assertAlmostEqual(got["He"]["recovery_fraction"], 0.80)
        self.assertAlmostEqual(got["Ne"]["recovery_fraction"], 0.75)
        self.assertAlmostEqual(got["Ar"]["recovery_fraction"], 0.90)
        self.assertAlmostEqual(got["He"]["product_purity_mole_fraction"], 0.999)
        self.assertNotEqual(got["He"]["recovery_fraction"], got["He"]["product_purity_mole_fraction"])

    def test_full_upstream_chain_is_invoked(self):
        self.assertIsNotNone(self.result["upstream_chain"])
        self.assertEqual(self.result["upstream_chain"]["engine"], "N001_O2_CO2_H2_ARGON_NEON_INTEGRATED_VALIDATION_ENGINE")
        self.assertIn(self.result["upstream_chain"]["status"], ("PASS", "PASS_WITH_WARNINGS"))
        high = [x for x in self.result["issues"] if x["severity"] in ("HIGH", "CRITICAL")]
        self.assertEqual(high, [], msg=json.dumps(high, indent=2))

    def test_net_inventory_is_not_mislabeled_as_gross_flow(self):
        for row in self.result["derived_net_inventory_change"]:
            self.assertIn("NOT_GROSS_SOURCE_OR_SINK", row["interpretation"])

if __name__ == "__main__":
    unittest.main()
