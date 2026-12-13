"""N001 Door Latch: a simulation-only policy enforcement point.

This module never authenticates users and never actuates a real lock/resource.
"""
from datetime import datetime, timezone


def _valid_time(value):
    if not isinstance(value, str) or not value:
        return False
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return False
    return parsed.tzinfo is not None


def evaluate_latch(request, key_decision, verifier_decision, lock_decision, mode="SIMULATION_ONLY"):
    """Return a simulated latch state; never perform real actuation."""
    base = {
        "actuated": False,
        "persistent_unlock": False,
        "mode": mode,
    }
    if mode != "SIMULATION_ONLY":
        return {**base, "state": "HOLD_NO_ACTUATION", "reason": "RUNTIME_ACTUATION_NOT_IMPLEMENTED"}

    if not isinstance(request, dict):
        return {**base, "state": "SIMULATED_CLOSED", "reason": "DENY_INVALID_REQUEST"}

    required = ("request_id", "subject_ref", "resource_id", "action", "scope", "timestamp")
    if any(not isinstance(request.get(field), str) or not request[field].strip() for field in required):
        return {**base, "state": "SIMULATED_CLOSED", "reason": "DENY_INVALID_REQUEST"}
    if request["action"] != "OPEN":
        return {**base, "state": "SIMULATED_CLOSED", "reason": "DENY_UNSUPPORTED_ACTION"}
    if not _valid_time(request["timestamp"]):
        return {**base, "state": "SIMULATED_CLOSED", "reason": "HOLD_INVALID_TIMESTAMP"}

    if key_decision != "KEY_METADATA_ACTIVE":
        return {**base, "state": "SIMULATED_CLOSED", "reason": "DENY_KEY_NOT_ACTIVE"}
    if verifier_decision != "SYNTHETIC_VERIFIED":
        return {**base, "state": "HOLD_NO_ACTUATION", "reason": "HOLD_CRYPTOGRAPHIC_VERIFICATION_REQUIRED"}
    if lock_decision != "ALLOW":
        return {**base, "state": "SIMULATED_CLOSED", "reason": "DENY_LOCK_POLICY"}

    granted_scopes = request.get("granted_scopes")
    if not isinstance(granted_scopes, list) or request["scope"] not in granted_scopes:
        return {**base, "state": "SIMULATED_CLOSED", "reason": "DENY_SCOPE_MISMATCH"}

    # This is a synthetic state transition only, not a real unlock or access grant.
    return {
        **base,
        "state": "SIMULATED_OPEN",
        "reason": "SYNTHETIC_POLICY_AND_PROOF_ACCEPTED",
        "request_id": request["request_id"],
        "resource_id": request["resource_id"],
        "scope": request["scope"],
    }
