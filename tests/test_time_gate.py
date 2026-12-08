import json
import unittest
from decimal import Decimal
from pathlib import Path

from scripts.time_gate import evaluate_gate


MATRIX_PATH = Path(__file__).resolve().parents[1] / "research" / "time" / "N001_TIME_GATE_TEST_MATRIX.json"


class TimeGateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.matrix = json.loads(MATRIX_PATH.read_text(encoding="utf-8"))

    def test_original_canonical_gate_probes(self):
        expected = {
            "11.5999": "REJECT_OUT_OF_WINDOW",
            "11.60": "PASS_IN_WINDOW",
            "11.61": "PASS_IN_WINDOW",
            "11.67": "PASS_IN_WINDOW",
            "11.70": "PASS_IN_WINDOW",
            "11.71": "REJECT_OUT_OF_WINDOW",
            "11.76": "REJECT_OUT_OF_WINDOW",
            "not-a-number": "HOLD_INVALID_INPUT",
        }
        for value, status in expected.items():
            with self.subTest(value=value):
                self.assertEqual(evaluate_gate(value)["status"], status)

    def test_synthetic_matrix_cases(self):
        for case in self.matrix["test_cases"]:
            with self.subTest(case=case["id"]):
                result = evaluate_gate(
                    case["value"],
                    lower=case.get("lower", "11.60"),
                    upper=case.get("upper", "11.70"),
                    boundary_mode=case.get("boundary_mode", "CLOSED"),
                )
                self.assertEqual(result["status"], case["expected"])
                if case["expected"] in {"PASS_IN_WINDOW", "REJECT_OUT_OF_WINDOW"}:
                    self.assertEqual(result["in_window"], case["expected"] == "PASS_IN_WINDOW")
                else:
                    self.assertIsNone(result["in_window"])

    def test_invalid_configuration_matrix(self):
        for case in self.matrix["invalid_configuration_cases"]:
            with self.subTest(case=case["id"]):
                result = evaluate_gate(
                    case["value"],
                    lower=case["lower"],
                    upper=case["upper"],
                    boundary_mode=case["boundary_mode"],
                )
                self.assertEqual(result["status"], case["expected"])
                self.assertIsNone(result["in_window"])

    def test_121_point_decimal_sweep(self):
        sweep = self.matrix["deterministic_sweep"]
        start = Decimal(sweep["start"])
        step = Decimal(sweep["step"])
        self.assertEqual(sweep["count"], 121)
        for index in range(sweep["count"]):
            value = start + step * index
            result = evaluate_gate(format(value, "f"))
            expected = "PASS_IN_WINDOW" if Decimal("11.60") <= value <= Decimal("11.70") else "REJECT_OUT_OF_WINDOW"
            with self.subTest(index=index, value=str(value)):
                self.assertEqual(result["status"], expected)

    def test_exact_decimal_precision_is_not_rounded(self):
        self.assertEqual(evaluate_gate("11.700000000000000000000000000001")["status"], "REJECT_OUT_OF_WINDOW")
        self.assertEqual(evaluate_gate("11.699999999999999999999999999999")["status"], "PASS_IN_WINDOW")
        self.assertEqual(evaluate_gate("11.600000000000000000000000000001")["status"], "PASS_IN_WINDOW")
        self.assertEqual(evaluate_gate("11.599999999999999999999999999999")["status"], "REJECT_OUT_OF_WINDOW")

    def test_decimal_and_float_inputs(self):
        self.assertEqual(evaluate_gate(Decimal("11.67"))["status"], "PASS_IN_WINDOW")
        self.assertEqual(evaluate_gate(11.67)["status"], "PASS_IN_WINDOW")

    def test_deterministic_repeat_and_order_independence(self):
        values = ["11.60", "11.67", "11.70", "11.71", "NaN", "11.61"]
        first = [evaluate_gate(value)["status"] for value in values]
        second = [evaluate_gate(value)["status"] for value in values]
        reversed_results = [evaluate_gate(value)["status"] for value in reversed(values)]
        self.assertEqual(first, second)
        self.assertEqual(reversed_results, list(reversed(first)))

    def test_custom_interval_does_not_change_default(self):
        self.assertEqual(evaluate_gate("0", lower="0", upper="1")["status"], "PASS_IN_WINDOW")
        self.assertEqual(evaluate_gate("11.67")["status"], "PASS_IN_WINDOW")
        self.assertEqual(evaluate_gate("0")["status"], "REJECT_OUT_OF_WINDOW")

    def test_invalid_inputs_and_configurations_remain_distinct(self):
        self.assertEqual(evaluate_gate("NaN")["status"], "HOLD_INVALID_INPUT")
        self.assertEqual(evaluate_gate("11.67", lower="NaN")["status"], "HOLD_INVALID_CONFIGURATION")
        self.assertEqual(evaluate_gate("11.67", lower="12", upper="11")["status"], "HOLD_INVALID_CONFIGURATION")


if __name__ == "__main__":
    unittest.main()
