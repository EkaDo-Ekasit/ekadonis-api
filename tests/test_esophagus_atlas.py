import importlib.util
from pathlib import Path
import unittest

MODULE = Path(__file__).resolve().parents[1] / "tools/audit_esophagus_atlas.py"
SPEC = importlib.util.spec_from_file_location("audit_esophagus_atlas", MODULE)
AUDIT = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AUDIT)


class EsophagusAtlasTests(unittest.TestCase):
    def test_structural_audit_passes(self):
        self.assertEqual(AUDIT.audit(), [])

    def test_four_wall_layers_and_regional_muscle_gradient(self):
        anatomy = AUDIT.load("esophagus-wall-and-regional-anatomy.json")
        self.assertEqual(len(anatomy["wall_layers"]), 4)
        self.assertEqual(
            [x["dominant_muscle"] for x in anatomy["regional_muscle"]],
            ["striated_skeletal", "mixed_striated_and_smooth", "smooth"],
        )

    def test_secondary_peristalsis_is_separate(self):
        motility = AUDIT.load("esophagus-swallowing-motility-model.json")
        sequence_ids = {x["id"] for x in motility["sequence"]}
        self.assertNotIn(motility["secondary_peristalsis"]["id"], sequence_ids)

    def test_crosslinks_cover_six_rooms_and_liver(self):
        links = AUDIT.load("esophagus-crosslinks.json")["links"]
        self.assertEqual(len(links), 7)
        self.assertTrue(all(x["status"] for x in links))


if __name__ == "__main__":
    unittest.main()
