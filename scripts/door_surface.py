"""N001 Door Surface: metadata-only, simulation-only surface profile screening.

This module does not certify materials, fire assemblies, accessibility or installation.
"""

ENUMS = {
    "texture": {"SMOOTH", "MATTE_MICROTEXTURE", "WOOD_GRAIN", "FABRIC_GRAIN", "EMBOSSED_PATTERN", "PERFORATED"},
    "tactile_profile": {"FLUSH", "LOW_RELIEF", "HIGH_RELIEF", "SOFT", "RIGID"},
    "finish": {"UNCOATED", "PAINTED", "POWDER_COATED", "LAMINATED", "VENEERED", "BRUSHED_METAL", "GLAZED"},
    "substrate": {"SOLID_WOOD", "ENGINEERED_WOOD", "STEEL", "ALUMINUM", "GLASS", "COMPOSITE", "OTHER"},
    "surface_location": {"PUSH_SIDE", "PULL_SIDE", "BOTH_SIDES", "EDGE", "LOWER_KICK_ZONE", "GLAZING"},
    "fire_assembly": {"CERTIFIED_ASSEMBLY_UNCHANGED", "ASSEMBLY_MODIFIED_OR_UNVERIFIED", "NOT_FIRE_RATED"},
}


def evaluate_surface(profile, mode="SIMULATION_ONLY"):
    base = {
        "mode": mode,
        "installed": False,
        "fire_certified": False,
        "accessibility_certified": False,
        "performance_certified": False,
    }
    if mode != "SIMULATION_ONLY":
        return {**base, "state": "HOLD_SURFACE_UNVERIFIED", "reason": "RUNTIME_MODE_NOT_SUPPORTED"}
    if not isinstance(profile, dict):
        return {**base, "state": "HOLD_SURFACE_UNVERIFIED", "reason": "INVALID_PROFILE"}

    required = ("texture", "tactile_profile", "finish", "substrate",
                "surface_location", "fire_assembly")
    if any(not isinstance(profile.get(k), str) or not profile[k].strip() for k in required):
        return {**base, "state": "HOLD_SURFACE_UNVERIFIED", "reason": "MISSING_SURFACE_METADATA"}

    for key, allowed in ENUMS.items():
        if profile[key] not in allowed:
            return {**base, "state": "HOLD_SURFACE_UNVERIFIED", "reason": f"UNKNOWN_{key.upper()}"}

    if profile.get("sharp_edges") is True or profile.get("snag_points") is True:
        return {**base, "state": "HOLD_SURFACE_UNVERIFIED", "reason": "EDGE_OR_SNAG_HAZARD"}
    if profile["surface_location"] == "PUSH_SIDE" and profile.get("lower_255mm_smooth") is False:
        return {**base, "state": "HOLD_SURFACE_UNVERIFIED", "reason": "LOWER_PUSH_SIDE_SURFACE_CONFLICT"}
    if profile["fire_assembly"] == "ASSEMBLY_MODIFIED_OR_UNVERIFIED":
        return {**base, "state": "HOLD_SURFACE_UNVERIFIED", "reason": "FIRE_ASSEMBLY_UNVERIFIED"}
    if profile["fire_assembly"] == "CERTIFIED_ASSEMBLY_UNCHANGED" and profile.get("fire_listing_evidence") is not True:
        return {**base, "state": "HOLD_SURFACE_UNVERIFIED", "reason": "FIRE_LISTING_EVIDENCE_MISSING"}

    return {
        **base,
        "state": "SURFACE_PROFILE_RECORDED",
        "reason": "DECLARED_METADATA_SCREENED_NOT_CERTIFIED",
        "texture": profile["texture"],
        "substrate": profile["substrate"],
        "finish": profile["finish"],
    }
