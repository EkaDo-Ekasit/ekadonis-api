import unittest

from scripts.door_roof import evaluate_door_roof


PROFILE = {
    "form": "LEAN_TO",
    "support": "POST_SUPPORTED",
    "location": "EXTERIOR_ENTRANCE",
    "cover_material": "METAL_SHEET",
    "frame_material": "GALVANIZED_STEEL",
    "wall_substrate": "REINFORCED_CONCRETE",
    "wind_design_evidence": "ENGINEER_REVIEWED",
    "drainage_evidence": "CAPACITY_AND_OVERFLOW_REVIEWED",
    "connection_evidence": "ANCHOR_AND_LOAD_PATH_REVIEWED",
    "site_survey_evidence": "SITE_SURVEY_COMPLETE",
    "structural_calculation_verified": True,
    "drainage_overflow_path_verified": True,
    "permit_or_exemption_verified": True,
}


class DoorRoofTests(unittest.TestCase):
    def test_complete_profile_records_without_certification(self):
        result = evaluate_door_roof(PROFILE)
        self.assertEqual(result["state"], "DOOR_ROOF_PROFILE_RECORDED")
        self.assertFalse(result["constructed"])
        self.assertFalse(result["installed"])
        self.assertFalse(result["structural_adequacy_certified"])
        self.assertFalse(result["wind_rain_performance_certified"])
        self.assertFalse(result["permit_determined"])

    def test_missing_metadata_holds(self):
        self.assertEqual(evaluate_door_roof({})["reason"], "MISSING_REQUIRED_METADATA")

    def test_unknown_support_holds(self):
        p = dict(PROFILE, support="UNKNOWN_SUSPENDED_SYSTEM")
        self.assertEqual(evaluate_door_roof(p)["reason"], "UNKNOWN_SUPPORT")

    def test_wind_uplift_hazard_holds(self):
        p = dict(PROFILE, wind_uplift_unresolved=True)
        self.assertEqual(evaluate_door_roof(p)["reason"], "EXPLICIT_SAFETY_HAZARD")

    def test_water_on_accessible_route_holds(self):
        p = dict(PROFILE, water_on_accessible_route=True)
        self.assertEqual(evaluate_door_roof(p)["reason"], "EXPLICIT_SAFETY_HAZARD")

    def test_egress_interference_holds(self):
        p = dict(PROFILE, egress_interference=True)
        self.assertEqual(evaluate_door_roof(p)["reason"], "EXPLICIT_SAFETY_HAZARD")

    def test_fire_wall_penetration_requires_approval(self):
        p = dict(PROFILE, fire_rated_wall_or_assembly=True)
        self.assertEqual(evaluate_door_roof(p)["reason"], "FIRE_ASSEMBLY_PENETRATION_UNVERIFIED")

    def test_overhead_glazing_requires_retention_evidence(self):
        p = dict(PROFILE, overhead_glazing=True)
        self.assertEqual(evaluate_door_roof(p)["reason"], "OVERHEAD_GLAZING_EVIDENCE_REQUIRED")

    def test_drainage_overflow_path_required(self):
        p = dict(PROFILE, drainage_overflow_path_verified=False)
        self.assertEqual(evaluate_door_roof(p)["reason"], "DRAINAGE_OVERFLOW_PATH_REQUIRED")

    def test_structural_calculation_required(self):
        p = dict(PROFILE, structural_calculation_verified=False)
        self.assertEqual(evaluate_door_roof(p)["reason"], "STRUCTURAL_CALCULATION_REQUIRED")

    def test_local_approval_status_required(self):
        p = dict(PROFILE, permit_or_exemption_verified=False)
        self.assertEqual(evaluate_door_roof(p)["reason"], "LOCAL_APPROVAL_STATUS_REQUIRED")

    def test_runtime_mode_never_constructs(self):
        result = evaluate_door_roof(PROFILE, mode="PRODUCTION")
        self.assertEqual(result["state"], "HOLD_DOOR_ROOF_UNVERIFIED")
        self.assertFalse(result["constructed"])


if __name__ == "__main__":
    unittest.main()
