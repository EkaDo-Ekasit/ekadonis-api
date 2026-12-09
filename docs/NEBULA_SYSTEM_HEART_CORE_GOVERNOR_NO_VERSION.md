# NEBULA N-001 — SYSTEM HEART / CORE GOVERNOR

- Project root: \`1co-TGPSC-Hold\`
- Project: \`NEBULA N-001\`
- Module: \`N001-SYSTEM-HEART\`
- Version: \`NO_VERSION\`
- Mode: \`OFFLINE / SIMULATION_ONLY\`
- Change rule: \`ADD_MORE_NEVER_ERASE\`
- Working branch: \`n001-system-heart-core-20261209\`
- Main branch: protected by project policy; no merge or write authorized here.

## 1. Role

The System Heart is the project's local governance and coordination core. It is not a biological organ, autonomous agent, always-on service, message broker, or universal connector. It provides a common decision contract for modules that explicitly call it.

## 2. Responsibilities

1. **Intake** — accept a structured event envelope from a caller; do not crawl or discover sources itself.
2. **Time provenance** — retain source-created, discovered and received timestamps separately; require explicit ISO-8601 offsets.
3. **Source & evidence gate** — preserve source references and distinguish verified observations from user-reported, unknown, pending or conflicting claims.
4. **Permission gate** — require an explicit in-scope permission state; a connected tool or repository does not imply permission for every action.
5. **Knowledge gate** — reject malformed project/module identities and hold unsupported evidence.
6. **Exchange gate** — current implementation supports local record-only handling; external routing is always HOLD.
7. **Integrity gate** — append decisions to a JSONL ledger with sequence, previous hash and SHA-256 record hash; verify before each append.
8. **Hold gate** — return a reasoned HOLD state without erasing or silently correcting the source item.

## 3. Decision contract

- \`LOCAL_ACCEPTED\`: evidence is \`SOURCE_VERIFIED\`, \`GITHUB_OBSERVED\` or \`SIMULATION_ONLY\`; permission is \`ALLOWED_WITHIN_SCOPE\`; action is \`RECORD_ONLY\`; timestamps and envelope pass validation.
- \`HOLD_SOURCE\`: source reference absent.
- \`HOLD_TIME\`: timestamp missing/invalid, received-before-discovered, or source clock is more than five minutes ahead of discovery.
- \`HOLD_EVIDENCE\`: evidence is \`USER_REPORTED\`, \`UNKNOWN\`, \`PENDING\`, \`CONFLICT\` or \`HOLD\`.
- \`HOLD_PERMISSION\`: permission is pending or denied.
- \`HOLD_ACTION\`: action is anything other than local \`RECORD_ONLY\`.
- \`REJECTED\`: required fields, identity, data types or controlled vocabulary are invalid.

A LOCAL_ACCEPTED result means only that the local envelope may be recorded. It does not prove the external source is authentic, prove that an event occurred, authorize execution, or establish a live connection.

## 4. Six-gate architecture

\`SOURCE -> PERMISSION -> KNOWLEDGE -> EXCHANGE -> INTEGRITY -> HOLD\`

Each gate has an explicit outcome. Unknown or failed gates hold that item, not the entire project. No automatic global broadcast, cross-provider synchronization, email, calendar, finance, device control, deployment or production write is implemented.

## 5. Existing components — preserve, do not replace

- \`simulator/npc_versionless_engine.py\`: versionless event semantics, TTL, source-origin heuristic, supersession and retraction relations.
- \`research/rakkaew_time_trace/rakkaew_time_trace.py\`: Rakkaew-specific time provenance, time-number simulation and hash-chained ledger.
- \`vesicle/time-cell-echo/\`: existing versionless event capsule.
- \`docs/NEBULA_GITHUB_HEART_AUTHORITY_GOVERNANCE_2026-12-07.md\`: authority and delegated action charter.

The System Heart adds a small shared governance decision core; it does not rewrite or silently unify the contracts above. Adapters between modules remain a separate, explicitly tested task.

## 6. Integrity and privacy

The local SHA-256 chain detects accidental or deliberate edits to ledger records when verified against the retained chain. It is not a digital signature, trusted timestamp, identity proof, source-authentication mechanism or tamper-proof external anchor. The ledger must contain only project-safe, non-secret metadata. Never store API keys, credentials, patient data, private messages or personal data in the public repository.

## 7. Validation

- Unit tests cover explicit timezone, evidence/permission/action holds, future clock skew, timestamp ordering, append-only sequence, hash chaining and tamper detection.
- GitHub Actions runs offline unit tests only.
- Passing CI means the tested code passed on the hosted runner; it does not mean deployment, continuous operation, external synchronization or Foundation affiliation.

## 8. Status

\`IMPLEMENTED\` when source files are committed; \`CI_PENDING\` until the workflow result is inspected. Runtime integration into every room is \`NOT_IMPLEMENTED\`. External services and other providers are \`NOT_CONNECTED / HOLD\`.

\`VERIFY_BEFORE_INTEGRATION\` · \`USER_PROVIDED != VERIFIED\` · \`UNKNOWN_SOURCE = HOLD\` · \`SIMULATION != REAL_OPERATION\` · \`NO_VERSION\`
