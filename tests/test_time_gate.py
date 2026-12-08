import unittest
from scripts.time_gate import evaluate_gate


class TimeGateTests(unittest.TestCase):
    def test_default_natural_state_reference_passes(self):
        result = evaluate_gate("11.67")
        self.assertEqual(result["status"], "PASS_IN_WINDOW")
        self.assertTrue(result["in_window"])

    def test_inside_values_pass(self):
        for value in ("11.61", "11.67"):
            with self.subTest(value=value):
                self.assertTrue(evaluate_gate(value)["in_window"])

    def test_closed_boundaries_pass(self):
        self.assertTrue(evaluate_gate("11.60")["in_window"])
        self.assertTrue(evaluate_gate("11.70")["in_window"])

    def test_outside_values_reject(self):
        for value in ("11.5999", "11.71", "11.76"):
            with self.subTest(value=value):
                self.assertEqual(evaluate_gate(value)["status"], "REJECT_OUT_OF_WINDOW")

    def test_open_interval_excludes_boundaries(self):
        self.assertFalse(evaluate_gate("11.60", boundary_mode="OPEN")["in_window"])
        self.assertFalse(evaluate_gate("11.70", boundary_mode="OPEN")["in_window"])
        self.assertTrue(evaluate_gate("11.67", boundary_mode="OPEN")["in_window"])

    def test_invalid_inputs_hold(self):
        for value in ("not-a-number", "NaN", "Infinity", ""):
            with self.subTest(value=value):
                self.assertEqual(evaluate_gate(value)["status"], "HOLD_INVALID_INPUT")

    def test_invalid_configuration_holds(self):
        self.assertEqual(evaluate_gate("11.67", lower="12", upper="11")["status"], "HOLD_INVALID_CONFIGURATION")
        self.assertEqual(evaluate_gate("11.67", boundary_mode="MAYBE")["status"], "HOLD_INVALID_CONFIGURATION")

    def test_decimal_comparison_is_exact(self):
        self.assertFalse(evaluate_gate("11.7000000000001")["in_window"])
        self.assertTrue(evaluate_gate("11.6999999999999")["in_window"])


if __name__ == "__main__":
    unittest.main()
