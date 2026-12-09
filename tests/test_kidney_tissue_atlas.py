import unittest
from tools.audit_kidney_tissue_atlas import audit, load

class KidneyAtlasTests(unittest.TestCase):
    def test_structural_audit(self):
        self.assertEqual(audit(), [])

    def test_species_firewall(self):
        self.assertEqual(load("kidney-cell-atlas.json")["species"], "Homo sapiens")

    def test_barrier_has_three_layers(self):
        layers = {x["layer"] for x in load("glomerular-barrier-nephron-physiology.json")["glomerular_filtration_barrier"]}
        self.assertTrue({"fenestrated_glomerular_endothelium_and_glycocalyx", "glomerular_basement_membrane", "podocyte_foot_processes_and_slit_diaphragm"}.issubset(layers))

    def test_urothelium_is_distinct(self):
        cells = load("kidney-cell-atlas.json")["populations"]
        uro = next(x for x in cells if x["id"] == "KID-CELL-URETERIC")
        self.assertEqual(uro["compartment"], "calyces_renal_pelvis_ureter")

    def test_non_causal_crosslinks(self):
        links = load("kidney-crosslinks.json")["links"]
        self.assertTrue(all("NOT_CAUSAL" in x["status"] for x in links))
        self.assertTrue(all(x["from"] == "10-kidney-atlas" for x in links))

if __name__ == "__main__":
    unittest.main()
