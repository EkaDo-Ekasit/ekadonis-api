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

    def test_wrong_version_is_rejected(self):
        data = copy.deepcopy(self.data)
        data["version"] = "1.0"
        with self.assertRaises(ValidationError):
            validate(data)


if __name__ == "__main__":
    unittest.main()
