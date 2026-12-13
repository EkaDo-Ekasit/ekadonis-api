"""N001 Door Direction: simulation-only orientation/flow validator.

No hardware actuation, building-code certification, or access grant occurs here.
"""

PHYSICAL_SWINGS = {"INWARD", "OUTWARD", "SLIDING", "REVOLVING", "NONE"}
HANDINGS = {"LEFT_HAND", "RIGHT_HAND", "NOT_APPLICABLE"}
APPROACH_SIDES = {"PULL", "PUSH", "BOTH"}
FLOW_DIRECTIONS = {"INGRESS", "EGRESS", "BIDIRECTIONAL", "ONE_WAY"}


def evaluate_direction(profile, mode="SIMULATION_ONLY"):
    base = {
        "mode": mode,
        "actuated": False,
        "access_granted": False,
        "code_compliant": False,
    }
    if mode != "SIMULATION_ONLY":
        return {**base, "state": "HOLD_DIRECTION_UNVERIFIED", "reason": "RUNTIME_MODE_NOT_SUPPORTED"}
    if not isinstance(profile, dict):
        return {**base, "state": "HOLD_DIRECTION_UNVERIFIED", "reason": "INVALID_PROFILE"}

    required = ("swing", "handing", "viewing_side", "approach_side", "flow_direction",
                "source_resource", "destination_resource", "action")
    if any(not isinstance(profile.get(k), str) or not profile[k].strip() for k in required):
        return {**base, "state": "HOLD_DIRECTION_UNVERIFIED", "reason": "MISSING_DIRECTION_CONTEXT"}

    if profile["swing"] not in PHYSICAL_SWINGS:
        return {**base, "state": "HOLD_DIRECTION_UNVERIFIED", "reason": "UNKNOWN_SWING"}
    if profile["handing"] not in HANDINGS:
        return {**base, "state": "HOLD_DIRECTION_UNVERIFIED", "reason": "UNKNOWN_HANDING"}
    if profile["approach_side"] not in APPROACH_SIDES:
        return {**base, "state": "HOLD_DIRECTION_UNVERIFIED", "reason": "UNKNOWN_APPROACH_SIDE"}
    if profile["flow_direction"] not in FLOW_DIRECTIONS:
        return {**base, "state": "HOLD_DIRECTION_UNVERIFIED", "reason": "UNKNOWN_FLOW_DIRECTION"}
    if profile["swing"] in {"SLIDING", "REVOLVING", "NONE"} and profile["handing"] != "NOT_APPLICABLE":
        return {**base, "state": "HOLD_DIRECTION_UNVERIFIED", "reason": "HANDING_NOT_APPLICABLE"}
    if profile["swing"] in {"INWARD", "OUTWARD"} and profile["handing"] == "NOT_APPLICABLE":
        return {**base, "state": "HOLD_DIRECTION_UNVERIFIED", "reason": "HANDING_REQUIRED"}
    if profile.get("egress_required") is True and profile["flow_direction"] not in {"EGRESS", "BIDIRECTIONAL", "ONE_WAY"}:
        return {**base, "state": "HOLD_DIRECTION_UNVERIFIED", "reason": "EGRESS_DIRECTION_CONFLICT"}
    if profile.get("viewing_side") == "UNKNOWN":
        return {**base, "state": "HOLD_DIRECTION_UNVERIFIED", "reason": "VIEWING_SIDE_UNDECLARED"}

    return {
        **base,
        "state": "DIRECTION_PROFILE_VALID",
        "reason": "DECLARED_DIRECTION_FIELDS_CONSISTENT",
        "flow_direction": profile["flow_direction"],
        "swing": profile["swing"],
        "handing": profile["handing"],
    }
