import copy
import json
import unittest
from pathlib import Path

from scripts.validate_ion_matrix import ValidationError, validate

MATRIX = Path(__file__).resolve().parents[1] / "research/ion-matrix/ION_TRACE_MATRIX.json"


class IonMatrixValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data = json.loads(MATRIX.read_text(encoding="utf-8"))

    def test_current_matrix_passes(self):
        self.assertGreaterEqual(len(validate(self.data)), 8)

    def test_duplicate_node_is_rejected(self):
        data = copy.deepcopy(self.data)
        data["element_nodes"].append(copy.deepcopy(data["element_nodes"][0]))
        with self.assertRaises(ValidationError):
            validate(data)

    def test_unknown_source_id_is_rejected(self):
        data = copy.deepcopy(self.data)
        data["crosslink_edges"][0]["source_ids"] = ["UNKNOWN_SOURCE"]
        with self.assertRaises(ValidationError):
            validate(data)

    def test_missing_hold_boundary_is_rejected(self):
        data = copy.deepcopy(self.data)
        del data["crosslink_edges"][0]["hold_boundary"]
        with self.assertRaises(ValidationError):
            validate(data)

    def test_mnsod_cannot_be_relabelled_as_iron(self):
        data = copy.deepcopy(self.data)
        next(x for x in data["enzyme_cofactor_matrix"] if x["enzyme"] == "MnSOD / SOD2")["metal"] = "Fe"
        with self.assertRaises(ValidationError):
            validate(data)

    def test_sod1_requires_copper_and_zinc(self):
        data = copy.deepcopy(self.data)
        next(x for x in data["enzyme_cofactor_matrix"] if x["enzyme"] == "Cu/Zn-SOD / SOD1")["metal"] = "Zn"
        with self.assertRaises(ValidationError):
            validate(data)

    def test_missing_room_target_is_rejected(self):
        data = copy.deepcopy(self.data)
        data["crosslink_targets"] = [x for x in data["crosslink_targets"] if x["room"] != "M06"]
        with self.assertRaises(ValidationError):
            validate(data)

    def test_lanthanide_extension_has_eight_elements(self):
        self.assertEqual(len(self.data["lanthanide_extension"]["elements"]), 8)

    def test_lanthanide_routes_cover_m01_to_m06_without_fanout(self):
        routes = self.data["lanthanide_extension"]["room_routes"]
        self.assertEqual({item["room"] for item in routes}, {"M01", "M02", "M03", "M04", "M05", "M06"})
        self.assertEqual(self.data["lanthanide_extension"]["room_route_policy"], "CONCEPTUAL_METADATA_ONLY_NO_AUTOMATIC_FANOUT")

    def test_promethium_reuses_existing_reference_pr(self):
        profile = json.loads((MATRIX.parent / "LANTHANIDE_59_66_REFERENCE.json").read_text(encoding="utf-8"))
        pm = next(item for item in profile["elements"] if item["atomic_number"] == 61)
        self.assertEqual(pm["source_artifact_pr"], 41)
        self.assertEqual(pm["source_branch"], "n001-promethium-pm61-reference-20261209")

    def test_promethium_has_no_standard_atomic_weight(self):
        profile = json.loads((MATRIX.parent / "LANTHANIDE_59_66_REFERENCE.json").read_text(encoding="utf-8"))
        pm = next(item for item in profile["elements"] if item["atomic_number"] == 61)
        self.assertIsNone(pm["standard_atomic_weight"])
        self.assertIn("no stable isotope", pm["isotope_summary"].lower())

    def test_lanthanide_edges_require_materials_only_status_and_hold(self):
        data = copy.deepcopy(self.data)
        data["lanthanide_material_edges"][0]["evidence_status"] = "BIOLOGICAL_COFACTOR"
        with self.assertRaises(ValidationError):
            validate(data)

    def test_synthetic_fixture_is_firewalled(self):
        fixture = json.loads((MATRIX.parent / "LANTHANIDE_SYNTHETIC_TEST_FIXTURES.json").read_text(encoding="utf-8"))
        self.assertEqual(fixture["data_class"], "SYNTHETIC")
        self.assertFalse(fixture["real_world_observation"])
        self.assertTrue(fixture["not_for_scientific_inference"])

    def test_wrong_version_is_rejected(self):
        data = copy.deepcopy(self.data)
        data["version"] = "1.0"
        with self.assertRaises(ValidationError):
            validate(data)


if __name__ == "__main__":
    unittest.main()
