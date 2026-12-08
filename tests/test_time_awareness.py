import copy
import json
import unittest
from pathlib import Path

from scripts.validate_time_awareness import validate_model

ROOT = Path(__file__).resolve().parents[1]
MODEL_PATH = ROOT / "research" / "time-awareness" / "N001_TIME_AWARENESS_MODEL.json"


class TimeAwarenessModelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.model = json.loads(MODEL_PATH.read_text(encoding="utf-8"))

    def test_canonical_manifest_passes(self):
        self.assertEqual(validate_model(self.model), [])

    def test_original_statement_is_preserved(self):
        text = self.model["source_statement"]["text"]
        self.assertIn("เวลา คือ วิญญาณ", text)
        self.assertIn("ตลอดสิ้นกาลนาน", text)

    def test_jhana_is_analogy_only(self):
        self.assertEqual(
            self.model["concepts"]["jhana"]["mapping_status"],
            "ANALOGY_ONLY_NOT_A_TRADITIONAL_JHANA_STAGE_MAPPING",
        )

    def test_insight_never_executes_automatically(self):
        self.assertEqual(self.model["concepts"]["insight"]["default_status"], "UNVERIFIED_HOLD")
        self.assertFalse(self.model["concepts"]["insight"]["automatic_action"])

    def test_unknown_scalar_unit_remains_held(self):
        gate = self.model["time_gate_reference"]
        self.assertEqual(gate["scalar"], "11.67")
        self.assertIsNone(gate["unit"])
        self.assertEqual(gate["status"], "UNIT_UNKNOWN_HOLD")

    def test_six_rooms_are_reference_only(self):
        self.assertEqual(
            {r["room_id"] for r in self.model["room_routes"]},
            {"M01", "M02", "M03", "M04", "M05", "M06"},
        )
        self.assertTrue(all(r["automatic_write"] is False for r in self.model["room_routes"]))
        self.assertTrue(all(r["automatic_broadcast"] is False for r in self.model["room_routes"]))

    def test_rejects_runtime_activation(self):
        mutated = copy.deepcopy(self.model)
        mutated["mode"] = "LIVE"
        self.assertTrue(any("SIMULATION_ONLY" in error for error in validate_model(mutated)))

    def test_rejects_automatic_room_fanout(self):
        mutated = copy.deepcopy(self.model)
        mutated["room_routes"][0]["automatic_broadcast"] = True
        self.assertTrue(any("metadata-only" in error for error in validate_model(mutated)))

    def test_rejects_inferred_jhana_state(self):
        mutated = copy.deepcopy(self.model)
        mutated["focus_rhythm"]["automatic_state_inference"] = True
        self.assertTrue(any("automatic_state_inference" in error for error in validate_model(mutated)))


if __name__ == "__main__":
    unittest.main()
