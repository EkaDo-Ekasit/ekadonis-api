import unittest

from scripts.door_surface import evaluate_surface


PROFILE = {
    "texture": "MATTE_MICROTEXTURE",
    "tactile_profile": "FLUSH",
    "finish": "POWDER_COATED",
    "substrate": "STEEL",
    "surface_location": "PUSH_SIDE",
    "fire_assembly": "NOT_FIRE_RATED",
    "lower_255mm_smooth": True,
}


class DoorSurfaceTests(unittest.TestCase):
    def test_declared_surface_profile_records_without_certification(self):
        result = evaluate_surface(PROFILE)
        self.assertEqual(result["state"], "SURFACE_PROFILE_RECORDED")
        self.assertFalse(result["installed"])
        self.assertFalse(result["fire_certified"])
        self.assertFalse(result["accessibility_certified"])
        self.assertFalse(result["performance_certified"])

    def test_missing_metadata_holds(self):
        self.assertEqual(evaluate_surface({})["reason"], "MISSING_SURFACE_METADATA")

    def test_unknown_texture_holds(self):
        p = dict(PROFILE, texture="UNKNOWN_PATTERN")
        self.assertEqual(evaluate_surface(p)["reason"], "UNKNOWN_TEXTURE")

    def test_sharp_edge_holds(self):
        p = dict(PROFILE, sharp_edges=True)
        self.assertEqual(evaluate_surface(p)["reason"], "EDGE_OR_SNAG_HAZARD")

    def test_snag_point_holds(self):
        p = dict(PROFILE, snag_points=True)
        self.assertEqual(evaluate_surface(p)["reason"], "EDGE_OR_SNAG_HAZARD")

    def test_non_smooth_lower_push_zone_holds(self):
        p = dict(PROFILE, lower_255mm_smooth=False)
        self.assertEqual(evaluate_surface(p)["reason"], "LOWER_PUSH_SIDE_SURFACE_CONFLICT")

    def test_modified_fire_assembly_holds(self):
        p = dict(PROFILE, fire_assembly="ASSEMBLY_MODIFIED_OR_UNVERIFIED")
        self.assertEqual(evaluate_surface(p)["reason"], "FIRE_ASSEMBLY_UNVERIFIED")

    def test_fire_rated_claim_requires_listing_evidence(self):
        p = dict(PROFILE, fire_assembly="CERTIFIED_ASSEMBLY_UNCHANGED")
        self.assertEqual(evaluate_surface(p)["reason"], "FIRE_LISTING_EVIDENCE_MISSING")

    def test_production_mode_never_installs(self):
        result = evaluate_surface(PROFILE, mode="PRODUCTION")
        self.assertEqual(result["state"], "HOLD_SURFACE_UNVERIFIED")
        self.assertFalse(result["installed"])


if __name__ == "__main__":
    unittest.main()
