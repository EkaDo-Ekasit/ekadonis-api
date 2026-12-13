import importlib.util
from pathlib import Path
import unittest

MODULE = Path(__file__).resolve().parents[1] / "tools/audit_liver_atlas.py"
SPEC = importlib.util.spec_from_file_location("audit_liver_atlas", MODULE)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class LiverAtlasAuditTests(unittest.TestCase):
    def test_current_atlas_passes_structural_audit(self):
        self.assertEqual(AUDIT.audit(), [])

    def test_blood_and_bile_are_separate_opposed_routes(self):
        data = AUDIT.load("liver-zonation-flow-model.json")
        routes = {x["id"]: x["direction"] for x in data["flows"]}
        self.assertEqual(routes["LIV-FLOW-BLOOD"], "PORTAL_TO_CENTRAL")
        self.assertEqual(routes["LIV-FLOW-BILE"], "TOWARD_PORTAL_TRACT_DUCTS")

    def test_six_existing_rooms_are_linked(self):
        data = AUDIT.load("liver-crosslinks.json")
        self.assertEqual(len(data["links"]), 6)
        self.assertTrue(all(x["status"] for x in data["links"]))


if __name__ == "__main__":
    unittest.main()
