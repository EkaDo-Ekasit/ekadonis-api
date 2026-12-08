# N001 DOOR LATCH — ลิ้นประตู

- Record: `N001-DOOR-LATCH-SYSTEM-001`
- Parent: `1co-TGPSC-Hold / NEBULA N-001`
- Canon: `NO_VERSION`
- Mode: `SIMULATION_ONLY`
- State: `DESIGN_AND_SIMULATION_VALIDATION_ONLY`

## Place in the lock/key/latch model

- **MASTER KEY:** identifies the credential and its requested scope; its current repository implementation checks metadata only.
- **MASTER LOCK:** evaluates the access policy and produces a decision.
- **DOOR LATCH:** the Policy Enforcement Point (PEP) that applies the decision to one explicitly identified resource.

The latch is not an identity provider and does not create or verify credentials. It cannot override a deny/hold decision from the lock. It cannot convert key metadata into proof of possession.

## Decision sequence

1. Receive a unique request with subject reference, resource, action, exact scope and timestamp.
2. Validate request structure and time representation.
3. Require active key metadata.
4. Require an independent cryptographic verifier decision.
5. Require an explicit `ALLOW` from the lock policy.
6. Require exact scope membership.
7. Only then record a synthetic `SIMULATED_OPEN` transition.
8. Otherwise remain closed or held; emit redacted audit information.

## Security model

The design follows OWASP Authorization guidance: deny by default, least privilege, and authorization checks on every request. The architecture separates a Policy Decision Point (PDP) from a Policy Enforcement Point (PEP), consistent with OWASP authorization patterns and NIST SP 800-162 ABAC concepts.

## Critical limits

`scripts/door_latch.py` is a deterministic simulation. It never unlocks a real room, GitHub repository, API, database, or physical door. The synthetic proof marker exists only in tests. It is not accepted as a real authenticator. No runtime access enforcement, session management, replay cache, hardware interface, or production cryptographic verification is implemented.

The six Atlas rooms receive documentation references only. Other repositories/rooms remain HOLD until their paths and owners are confirmed. No global account-wide access changes are made.

## Tests

```bash
python -m unittest discover -s tests -p "test_door_latch.py" -v
python -m py_compile scripts/door_latch.py
```

## Governance

`ADD_MORE_NEVER_ERASE`; `VERIFY_BEFORE_INTEGRATION`; `UNKNOWN_SOURCE=HOLD`; `SIMULATION_ONLY`; `NO_VERSION`.
