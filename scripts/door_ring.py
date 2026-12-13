"""N001 Door Ring: metadata-only, simulation-only ring fitting screen.

This module does not certify hardware, accessibility, fire assemblies or installation.
"""

ENUMS = {
    "function": {"PULL_ONLY", "KNOCKER_ONLY", "PULL_AND_KNOCKER", "DECORATIVE_ONLY"},
    "construction": {"FIXED_RING", "PIVOTING_RING", "HINGED_RING", "RECESSED_RING"},
    "mounting": {"SURFACE_MOUNT", "THROUGH_BOLT", "BACK_TO_BACK", "RECESSED_MOUNT"},
    "material": {"STAINLESS_STEEL", "BRASS", "BRONZE", "CARBON_STEEL", "ALUMINUM", "POLYMER", "WOOD", "OTHER"},
    "finish": {"UNCOATED", "POLISHED", "BRUSHED", "PAINTED", "POWDER_COATED", "PLATED", "PATINATED"},
    "door_substrate": {"SOLID_WOOD", "ENGINEERED_WOOD", "STEEL", "ALUMINUM", "GLASS", "COMPOSITE"},
}

REQUIRED = ("function", "construction", "mounting", "material", "finish",
            "door_substrate", "fire_assembly")


def evaluate_ring(profile, mode="SIMULATION_ONLY"):
    base = {
        "mode": mode,
        "installed": False,
        "door_actuated": False,
        "access_granted": False,
        "accessibility_certified": False,
        "fire_certified": False,
        "performance_certified": False,
    }
    if mode != "SIMULATION_ONLY":
        return {**base, "state": "HOLD_RING_UNVERIFIED", "reason": "RUNTIME_MODE_NOT_SUPPORTED"}
    if not isinstance(profile, dict):
        return {**base, "state": "HOLD_RING_UNVERIFIED", "reason": "INVALID_PROFILE"}
    if any(not isinstance(profile.get(k), str) or not profile[k].strip() for k in REQUIRED):
        return {**base, "state": "HOLD_RING_UNVERIFIED", "reason": "MISSING_RING_METADATA"}

    for key, allowed in ENUMS.items():
        if profile[key] not in allowed:
            return {**base, "state": "HOLD_RING_UNVERIFIED", "reason": f"UNKNOWN_{key.upper()}"}

    if profile["fire_assembly"] not in {
        "CERTIFIED_ASSEMBLY_UNCHANGED", "ASSEMBLY_MODIFIED_OR_UNVERIFIED", "NOT_FIRE_RATED"
    }:
        return {**base, "state": "HOLD_RING_UNVERIFIED", "reason": "UNKNOWN_FIRE_ASSEMBLY"}
    if profile["fire_assembly"] == "ASSEMBLY_MODIFIED_OR_UNVERIFIED":
        return {**base, "state": "HOLD_RING_UNVERIFIED", "reason": "FIRE_ASSEMBLY_UNVERIFIED"}
    if profile["fire_assembly"] == "CERTIFIED_ASSEMBLY_UNCHANGED" and profile.get("fire_listing_evidence") is not True:
        return {**base, "state": "HOLD_RING_UNVERIFIED", "reason": "FIRE_LISTING_EVIDENCE_MISSING"}

    hazards = ("sharp_edges", "burrs", "finger_entrapment", "pinch_points",
               "snag_points", "loose_fasteners", "protrusion_hazard",
               "door_damage", "egress_interference", "accessibility_conflict")
    if any(profile.get(flag) is True for flag in hazards):
        return {**base, "state": "HOLD_RING_UNVERIFIED", "reason": "EXPLICIT_SAFETY_HAZARD"}

    if profile["mounting"] in {"THROUGH_BOLT", "RECESSED_MOUNT"} and profile.get("door_thickness_mm") is None:
        return {**base, "state": "HOLD_RING_UNVERIFIED", "reason": "DOOR_THICKNESS_REQUIRED"}
    if profile.get("fastener_verified") is not True:
        return {**base, "state": "HOLD_RING_UNVERIFIED", "reason": "FASTENER_EVIDENCE_REQUIRED"}
    if profile.get("product_test_evidence") is not True:
        return {**base, "state": "HOLD_RING_UNVERIFIED", "reason": "PRODUCT_TEST_EVIDENCE_REQUIRED"}

    return {
        **base,
        "state": "RING_PROFILE_RECORDED",
        "reason": "DECLARED_METADATA_SCREENED_NOT_CERTIFIED",
        "function": profile["function"],
        "construction": profile["construction"],
        "material": profile["material"],
        "mounting": profile["mounting"],
    }
