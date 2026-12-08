import json
import random
import unittest
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from n001_noble_gas_anomaly_guard import (
    check_isotope_interference, check_calibration_drift,
    check_inventory_balance, check_recovery_balance,
)
from n001_noble_gas_hold_router import propagate_hold, release_to_review, ROOMS
from n001_noble_gas_mutation_runner import run_mutations

try:
    from hypothesis import given, settings, strategies as st
    HYPOTHESIS = True
except ImportError:
    HYPOTHESIS = False
    # Keep deterministic tests importable when optional Hypothesis is absent.
    # The property-based test class is skipped below in that environment.
    def settings(*args, **kwargs):
        return lambda function: function
    def given(*args, **kwargs):
        return lambda function: function
    class _UnavailableStrategies:
        def __getattr__(self, name):
            return lambda *args, **kwargs: None
    st = _UnavailableStrategies()

class NobleGasDeterministicFuzzTests(unittest.TestCase):
    def test_seeded_randomized_guard_inputs_never_return_malformed_issues(self):
        rng = random.Random(20261208)
        values = [None, True, False, "", "NaN", -1, 0, 1, 1e-300, 1e300,
                  float("nan"), float("inf"), [], {}, [1, 2]]
        targets = [check_isotope_interference, check_calibration_drift,
                   check_inventory_balance, check_recovery_balance]
        for _ in range(1500):
            record = {key: rng.choice(values) for key in (
                "interference_detected", "interference_assessment_complete",
                "interfering_species", "affected_mz", "correction_method",
                "correction_validated", "qc_sequence", "max_abs_drift_per_position",
                "boundary_defined", "all_streams_accounted",
                "measured_inflow_mol", "measured_outflow_mol",
                "measured_accumulation_mol", "tolerance_mol",
                "feed_species_mol", "product_species_mol", "tail_species_mol",
                "measured_loss_species_mol", "accumulation_mol")}
            for target in targets:
                result = target(record)
                self.assertIsInstance(result, list)
                self.assertTrue(all(isinstance(x, dict) and isinstance(x.get("code"), str)
                                    for x in result))

    def test_arbitrary_bytes_json_fuzz_rejects_malformed_payloads_safely(self):
        from n001_noble_gas_fuzz_target import TestOneInput
        rng = random.Random(17)
        for _ in range(1000):
            payload = bytes(rng.randrange(256) for _ in range(rng.randrange(0, 96)))
            TestOneInput(payload)
        for payload in (b"{}", b"[]", b'{"feed_species_mol":-1}',
                        b'{"qc_sequence":[null],"max_abs_drift_per_position":0}'):
            TestOneInput(payload)

class NobleGasMutationGateTests(unittest.TestCase):
    def test_critical_mutants_are_killed(self):
        result = run_mutations()
        self.assertEqual(result["status"], "PASS")
        self.assertEqual(result["mutants_total"], 3)
        self.assertEqual(result["killed"], [
            "MUT_BOUNDARY_GT_TO_GTE",
            "MUT_DISABLE_INTERFERENCE_BRANCH",
            "MUT_HOLD_PROMOTION_FLAG"])
        self.assertEqual(result["mutation_score"], 1.0)

@unittest.skipUnless(HYPOTHESIS, "Hypothesis is not installed in this workflow")
class NobleGasPropertyBasedTests(unittest.TestCase):
    @settings(max_examples=250, deadline=None, derandomize=True)
    @given(
        outflow=st.integers(min_value=0, max_value=10**9),
        accumulation=st.integers(min_value=0, max_value=10**9),
    )
    def test_balanced_inventory_is_never_flagged(self, outflow, accumulation):
        record = {"boundary_defined": True, "all_streams_accounted": True,
                  "measured_inflow_mol": outflow + accumulation,
                  "measured_outflow_mol": outflow,
                  "measured_accumulation_mol": accumulation, "tolerance_mol": 0}
        self.assertEqual(check_inventory_balance(record), [])

    @settings(max_examples=150, deadline=None, derandomize=True)
    @given(room_codes=st.lists(st.text(min_size=1, max_size=8), min_size=1, max_size=12,
                               unique=True))
    def test_hold_router_never_promotes_any_generated_room(self, room_codes):
        result = propagate_hold({"event_id": "PROP", "origin_room": "03",
            "reason_code": "SYNTHETIC", "source_id": "SYNTH-SOURCE",
            "status": "HOLD", "promotion_allowed": False}, room_codes)
        self.assertEqual(result["room_count"], len(room_codes))
        self.assertTrue(all(x["state"] == "HOLD" and x["quarantined"] and
                            not x["promotion_allowed"] for x in result["hold_receipts"]))

    @settings(max_examples=100, deadline=None, derandomize=True)
    @given(flags=st.lists(st.booleans(), min_size=5, max_size=5))
    def test_release_gate_never_returns_accepted(self, flags):
        keys = ["source_verified", "permission_granted", "evidence_reviewed",
                "integrity_passed", "reviewer_id"]
        approvals = dict(zip(keys, flags))
        if approvals["reviewer_id"]:
            approvals["reviewer_id"] = "SYNTH-REVIEWER"
        else:
            approvals["reviewer_id"] = ""
        result = release_to_review({"event_id": "PROP"}, approvals)
        self.assertIn(result["status"], ("HOLD", "REVIEW_READY"))
        self.assertFalse(result["promotion_allowed"])

if __name__ == "__main__":
    unittest.main()
