import importlib.util
from pathlib import Path
import unittest

MODULE = Path(__file__).resolve().parents[1] / "tools/audit_large_intestine_atlas.py"
SPEC = importlib.util.spec_from_file_location("audit_large_intestine_atlas", MODULE)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class LargeIntestineAtlasTests(unittest.TestCase):
    def test_structural_audit_passes(self):
        self.assertEqual(AUDIT.audit(), [])

    def test_colon_regions_and_appendix_are_distinct(self):
        anatomy = AUDIT.load("large-intestine-regional-anatomy.json")
        ids = {x["id"] for x in anatomy["regions"]}
        self.assertIn("LI-REG-CECUM", ids)
        self.assertNotIn("LI-STRUCT-APPENDIX", ids)
        self.assertIn("LI-STRUCT-APPENDIX", {x["id"] for x in anatomy["associated_structures"]})

    def test_colon_has_crypts_not_villi(self):
        anatomy = AUDIT.load("large-intestine-regional-anatomy.json")
        self.assertIn("no_villi_in_normal_colon", anatomy["wall_layers"][0]["feature"])

    def test_mucus_has_two_layers(self):
        model = AUDIT.load("colonic-barrier-transport-motility.json")
        self.assertEqual(len(model["barrier"]["architecture"]), 2)

    def test_crosslinks_cover_six_rooms_and_two_organ_atlases(self):
        links = AUDIT.load("large-intestine-crosslinks.json")["links"]
        self.assertEqual(len(links), 8)
        self.assertTrue(all(x["status"] for x in links))


if __name__ == "__main__":
    unittest.main()
