"""N001 Door Roof: simulation-only metadata and hazard screening.

This is not a structural design, engineering calculation or certification.
"""

ENUMS = {
    "form": {"LEAN_TO", "FLAT_WITH_FALL", "GABLE", "CURVED", "POLYCARBONATE_CANOPY", "FABRIC_AWNING", "OTHER"},
    "support": {"WALL_CANTILEVER", "WALL_BRACKET_AND_TIE", "POST_SUPPORTED", "FRAME_SUPPORTED", "SUSPENDED"},
    "location": {"EXTERIOR_ENTRANCE", "SEMI_EXTERIOR", "INTERIOR_TRANSITION"},
    "cover_material": {"METAL_SHEET", "POLYCARBONATE", "LAMINATED_GLASS", "TEMPERED_GLASS", "FABRIC", "TILE", "CONCRETE", "OTHER"},
    "frame_material": {"GALVANIZED_STEEL", "STAINLESS_STEEL", "ALUMINUM", "REINFORCED_CONCRETE", "TIMBER", "OTHER"},
    "wall_substrate": {"REINFORCED_CONCRETE", "MASONRY", "STRUCTURAL_STEEL", "TIMBER", "LIGHTWEIGHT_CLADDING"},
}

REQUIRED = ("form", "support", "location", "cover_material", "frame_material",
            "wall_substrate", "wind_design_evidence", "drainage_evidence",
            "connection_evidence", "site_survey_evidence")


def evaluate_door_roof(profile, mode="SIMULATION_ONLY"):
    base = {
        "mode": mode,
        "constructed": False,
        "installed": False,
        "structural_adequacy_certified": False,
        "wind_rain_performance_certified": False,
        "permit_determined": False,
        "accessibility_certified": False,
        "fire_compliance_certified": False,
    }
    if mode != "SIMULATION_ONLY":
        return {**base, "state": "HOLD_DOOR_ROOF_UNVERIFIED", "reason": "RUNTIME_MODE_NOT_SUPPORTED"}
    if not isinstance(profile, dict):
        return {**base, "state": "HOLD_DOOR_ROOF_UNVERIFIED", "reason": "INVALID_PROFILE"}
    if any(not isinstance(profile.get(k), str) or not profile[k].strip() for k in REQUIRED):
        return {**base, "state": "HOLD_DOOR_ROOF_UNVERIFIED", "reason": "MISSING_REQUIRED_METADATA"}

    for key, allowed in ENUMS.items():
        if profile[key] not in allowed:
            return {**base, "state": "HOLD_DOOR_ROOF_UNVERIFIED", "reason": f"UNKNOWN_{key.upper()}"}

    hazards = (
        "wind_uplift_unresolved", "water_ponding", "blocked_drainage",
        "overflow_toward_threshold", "water_on_accessible_route",
        "insufficient_headroom", "falling_object_risk", "glazing_retention_unverified",
        "door_swing_interference", "egress_interference", "fire_strategy_conflict",
        "boundary_or_public_way_conflict", "unsafe_maintenance_access",
        "electrical_hazard", "unknown_anchor_or_substrate",
    )
    if any(profile.get(flag) is True for flag in hazards):
        return {**base, "state": "HOLD_DOOR_ROOF_UNVERIFIED", "reason": "EXPLICIT_SAFETY_HAZARD"}

    if profile.get("fire_rated_wall_or_assembly") is True and profile.get("penetration_approved") is not True:
        return {**base, "state": "HOLD_DOOR_ROOF_UNVERIFIED", "reason": "FIRE_ASSEMBLY_PENETRATION_UNVERIFIED"}
    if profile.get("overhead_glazing") is True and profile.get("glazing_retention_evidence") is not True:
        return {**base, "state": "HOLD_DOOR_ROOF_UNVERIFIED", "reason": "OVERHEAD_GLAZING_EVIDENCE_REQUIRED"}
    if profile.get("drainage_overflow_path_verified") is not True:
        return {**base, "state": "HOLD_DOOR_ROOF_UNVERIFIED", "reason": "DRAINAGE_OVERFLOW_PATH_REQUIRED"}
    if profile.get("structural_calculation_verified") is not True:
        return {**base, "state": "HOLD_DOOR_ROOF_UNVERIFIED", "reason": "STRUCTURAL_CALCULATION_REQUIRED"}
    if profile.get("permit_or_exemption_verified") is not True:
        return {**base, "state": "HOLD_DOOR_ROOF_UNVERIFIED", "reason": "LOCAL_APPROVAL_STATUS_REQUIRED"}

    return {
        **base,
        "state": "DOOR_ROOF_PROFILE_RECORDED",
        "reason": "DECLARED_METADATA_SCREENED_NOT_ENGINEERING_APPROVAL",
        "form": profile["form"],
        "support": profile["support"],
        "cover_material": profile["cover_material"],
        "frame_material": profile["frame_material"],
    }
