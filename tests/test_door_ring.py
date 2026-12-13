import unittest

from scripts.door_ring import evaluate_ring


PROFILE = {
    "function": "PULL_ONLY",
    "construction": "FIXED_RING",
    "mounting": "SURFACE_MOUNT",
    "material": "STAINLESS_STEEL",
    "finish": "BRUSHED",
    "door_substrate": "SOLID_WOOD",
    "fire_assembly": "NOT_FIRE_RATED",
    "fastener_verified": True,
    "product_test_evidence": True,
}


class DoorRingTests(unittest.TestCase):
    def test_complete_profile_records_without_certification(self):
        result = evaluate_ring(PROFILE)
        self.assertEqual(result["state"], "RING_PROFILE_RECORDED")
        self.assertFalse(result["installed"])
        self.assertFalse(result["door_actuated"])
        self.assertFalse(result["access_granted"])
        self.assertFalse(result["accessibility_certified"])
        self.assertFalse(result["fire_certified"])

    def test_missing_metadata_holds(self):
        self.assertEqual(evaluate_ring({})["reason"], "MISSING_RING_METADATA")

    def test_unknown_material_holds(self):
        p = dict(PROFILE, material="MYSTERY_ALLOY")
        self.assertEqual(evaluate_ring(p)["reason"], "UNKNOWN_MATERIAL")

    def test_sharp_edge_holds(self):
        p = dict(PROFILE, sharp_edges=True)
        self.assertEqual(evaluate_ring(p)["reason"], "EXPLICIT_SAFETY_HAZARD")

    def test_finger_entrapment_holds(self):
        p = dict(PROFILE, finger_entrapment=True)
        self.assertEqual(evaluate_ring(p)["reason"], "EXPLICIT_SAFETY_HAZARD")

    def test_loose_fastener_holds(self):
        p = dict(PROFILE, loose_fasteners=True)
        self.assertEqual(evaluate_ring(p)["reason"], "EXPLICIT_SAFETY_HAZARD")

    def test_through_bolt_requires_door_thickness(self):
        p = dict(PROFILE, mounting="THROUGH_BOLT")
        self.assertEqual(evaluate_ring(p)["reason"], "DOOR_THICKNESS_REQUIRED")

    def test_fire_assembly_change_holds(self):
        p = dict(PROFILE, fire_assembly="ASSEMBLY_MODIFIED_OR_UNVERIFIED")
        self.assertEqual(evaluate_ring(p)["reason"], "FIRE_ASSEMBLY_UNVERIFIED")

    def test_fire_claim_requires_listing_evidence(self):
        p = dict(PROFILE, fire_assembly="CERTIFIED_ASSEMBLY_UNCHANGED")
        self.assertEqual(evaluate_ring(p)["reason"], "FIRE_LISTING_EVIDENCE_MISSING")

    def test_missing_fastener_evidence_holds(self):
        p = dict(PROFILE, fastener_verified=False)
        self.assertEqual(evaluate_ring(p)["reason"], "FASTENER_EVIDENCE_REQUIRED")

    def test_missing_product_test_evidence_holds(self):
        p = dict(PROFILE, product_test_evidence=False)
        self.assertEqual(evaluate_ring(p)["reason"], "PRODUCT_TEST_EVIDENCE_REQUIRED")

    def test_runtime_mode_never_installs(self):
        result = evaluate_ring(PROFILE, mode="PRODUCTION")
        self.assertEqual(result["state"], "HOLD_RING_UNVERIFIED")
        self.assertFalse(result["installed"])


if __name__ == "__main__":
    unittest.main()
