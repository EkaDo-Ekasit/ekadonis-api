import unittest

from scripts.door_direction import evaluate_direction


PROFILE = {
    "swing": "OUTWARD",
    "handing": "LEFT_HAND",
    "viewing_side": "EXTERIOR",
    "approach_side": "PULL",
    "flow_direction": "EGRESS",
    "source_resource": "room:lab",
    "destination_resource": "corridor:egress",
    "action": "PASS",
    "egress_required": True,
}


class DoorDirectionTests(unittest.TestCase):
    def test_valid_declared_profile_is_simulation_only(self):
        result = evaluate_direction(PROFILE)
        self.assertEqual(result["state"], "DIRECTION_PROFILE_VALID")
        self.assertFalse(result["actuated"])
        self.assertFalse(result["access_granted"])
        self.assertFalse(result["code_compliant"])

    def test_missing_view_or_flow_context_holds(self):
        self.assertEqual(evaluate_direction({})["reason"], "MISSING_DIRECTION_CONTEXT")

    def test_unknown_swing_holds(self):
        p = dict(PROFILE, swing="MAYBE")
        self.assertEqual(evaluate_direction(p)["reason"], "UNKNOWN_SWING")

    def test_unknown_handing_holds(self):
        p = dict(PROFILE, handing="UNKNOWN")
        self.assertEqual(evaluate_direction(p)["reason"], "UNKNOWN_HANDING")

    def test_non_hinged_door_has_no_handing(self):
        p = dict(PROFILE, swing="SLIDING", handing="LEFT_HAND")
        self.assertEqual(evaluate_direction(p)["reason"], "HANDING_NOT_APPLICABLE")

    def test_hinged_door_requires_handing(self):
        p = dict(PROFILE, handing="NOT_APPLICABLE")
        self.assertEqual(evaluate_direction(p)["reason"], "HANDING_REQUIRED")

    def test_egress_flag_rejects_ingress_only_profile(self):
        p = dict(PROFILE, flow_direction="INGRESS")
        self.assertEqual(evaluate_direction(p)["reason"], "EGRESS_DIRECTION_CONFLICT")

    def test_unknown_viewing_side_holds(self):
        p = dict(PROFILE, viewing_side="UNKNOWN")
        self.assertEqual(evaluate_direction(p)["reason"], "VIEWING_SIDE_UNDECLARED")

    def test_production_mode_never_controls_hardware(self):
        result = evaluate_direction(PROFILE, mode="PRODUCTION")
        self.assertEqual(result["state"], "HOLD_DIRECTION_UNVERIFIED")
        self.assertFalse(result["actuated"])


if __name__ == "__main__":
    unittest.main()
