#!/usr/bin/env python3
"""Metadata-only digital key gate. Never authenticates or grants real access."""
from datetime import datetime, timezone


ACTIVE_STATES = {"ACTIVE"}
KNOWN_STATES = {"PENDING_ENROLLMENT", "ACTIVE", "SUSPENDED", "ROTATION_PENDING", "REVOKED", "EXPIRED"}
FORBIDDEN_FIELDS = {
    "private_key", "private_key_pem", "secret", "secret_key", "password",
    "otp_seed", "recovery_code", "bearer_token", "raw_token",
}


def _parse_utc(value):
    if not isinstance(value, str) or not value:
        return None
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None
    if parsed.tzinfo is None:
        return None
    return parsed.astimezone(timezone.utc)


def evaluate_key_metadata(registry, key_id, requested_scope, now_utc):
    """Check metadata only; successful metadata always stops before authentication."""
    if not isinstance(registry, dict) or not isinstance(registry.get("keys"), list):
        return {"status": "HOLD_INVALID_METADATA", "authenticated": False, "access_granted": False}

    now = _parse_utc(now_utc)
    if now is None or not isinstance(key_id, str) or not key_id or not isinstance(requested_scope, str) or not requested_scope:
        return {"status": "HOLD_INVALID_METADATA", "authenticated": False, "access_granted": False}

    matches = [item for item in registry["keys"] if isinstance(item, dict) and item.get("key_id") == key_id]
    if len(matches) != 1:
        return {"status": "DENY_UNKNOWN_KEY", "authenticated": False, "access_granted": False}

    key = matches[0]
    if any(field in key for field in FORBIDDEN_FIELDS):
        return {"status": "HOLD_INVALID_METADATA", "authenticated": False, "access_granted": False}

    status = key.get("status")
    if status not in KNOWN_STATES:
        return {"status": "HOLD_INVALID_METADATA", "authenticated": False, "access_granted": False}
    if status not in ACTIVE_STATES:
        return {"status": "DENY_REVOKED_OR_INACTIVE", "authenticated": False, "access_granted": False}

    not_before = _parse_utc(key.get("not_before"))
    expires_at = _parse_utc(key.get("expires_at"))
    if not_before is None or expires_at is None or expires_at <= not_before:
        return {"status": "HOLD_INVALID_METADATA", "authenticated": False, "access_granted": False}
    if now < not_before:
        return {"status": "DENY_NOT_YET_VALID", "authenticated": False, "access_granted": False}
    if now >= expires_at:
        return {"status": "DENY_EXPIRED", "authenticated": False, "access_granted": False}

    scopes = key.get("scopes")
    if not isinstance(scopes, list) or not all(isinstance(scope, str) for scope in scopes):
        return {"status": "HOLD_INVALID_METADATA", "authenticated": False, "access_granted": False}
    if requested_scope not in scopes:
        return {"status": "DENY_SCOPE_MISMATCH", "authenticated": False, "access_granted": False}

    # Intentionally never returns ALLOW: metadata is not proof of possession.
    return {
        "status": "HOLD_CRYPTOGRAPHIC_VERIFICATION_REQUIRED",
        "authenticated": False,
        "access_granted": False,
        "key_id": key_id,
        "requested_scope": requested_scope,
        "next_step": "Verify a fresh, origin-bound cryptographic challenge using the registered public key.",
    }
