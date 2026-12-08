# N001 Master Key — ลูกกุญแจ

- Record: `N001-MASTER-KEY-SYSTEM-001`
- Parent: `1co-TGPSC-Hold / NEBULA N-001`
- Paired component: `N001 MASTER LOCK`
- Canon: `NO_VERSION`
- Mode: `SIMULATION_ONLY`
- State: `DESIGN_AND_METADATA_VALIDATION_ONLY`

## Model

The lock is the policy enforcement point. The key is a scoped credential representing a subject's enrolled authenticator. A key is not a universal bypass. Each request must identify a subject, a specific scope, a target room/resource, and a fresh cryptographic proof.

Preferred production design: WebAuthn/FIDO2 passkeys or a hardware-backed public-key authenticator. The client holds the private key; the verifier stores only the public credential/reference and metadata. The verifier must validate a fresh challenge, signature, relying-party/origin binding, user verification requirements, and replay resistance.

## Important implementation boundary

`scripts/master_key.py` checks registry metadata only. Even when metadata is valid, its only positive result is `HOLD_CRYPTOGRAPHIC_VERIFICATION_REQUIRED`. It never authenticates a person, verifies a signature, unlocks a room, or grants access. Production WebAuthn implementation, credential storage, trusted clock, session handling, and recovery require a separately reviewed implementation.

## Lifecycle

`PENDING_ENROLLMENT → ACTIVE → ROTATION_PENDING → REVOKED`

A credential may also be `SUSPENDED` or `EXPIRED`. Revocation is explicit and immediate at the verifier. Rotation creates and verifies a replacement before the old credential is revoked, where the provider supports safe overlap.

## Registry rules

Allowed metadata includes key ID, credential type/reference, public-key fingerprint, subject ID, explicit scopes, UTC validity bounds, status, revocation time, and rotation lineage.

Never commit private keys, passwords, OTP seeds, recovery codes, bearer tokens, or raw authenticator secrets. Never log secret material. Do not create a shared master secret that opens all rooms.

## Authorization sequence

1. Resolve the key ID to exactly one registry record.
2. Reject unknown, duplicated, malformed, inactive, not-yet-valid, or expired records.
3. Require exact requested scope; no implicit wildcard.
4. Verify a fresh cryptographic challenge bound to the expected origin/relying party.
5. Enforce replay protection and user-verification policy.
6. Only then let the paired lock evaluate the room/resource policy.
7. Emit a redacted audit event; never include credential secret material.

## Room mapping

The six Human Cell Time Organ Atlas rooms receive this document as a reference contract only. This does not enroll keys or enable access. Other GitHub rooms require a verified repository path and owner before modification.

## Tests

```bash
python -m unittest discover -s tests -p "test_master_key.py" -v
```

The tests use synthetic metadata and an injected UTC timestamp. They do not exercise real authentication, clocks, networks, passkeys, or physical locks.

## Governance

`ADD_MORE_NEVER_ERASE`; `VERIFY_BEFORE_INTEGRATION`; `UNKNOWN_SOURCE=HOLD`; `SIMULATION_ONLY`; `NO_VERSION`.


## Final-head CI trigger

This section was appended after all six room-reference updates so the master-key workflow runs again against the final pull-request head. See the PR check suite for the exact head SHA and final result.
