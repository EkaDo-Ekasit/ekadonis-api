# NEBULA NPC — Reflection Capsule

- Root: `1co-TGPSC-Hold`
- Project: `NEBULA_N-001`
- Concept: `THE_LUMINOUS_BLACK_HOLE`
- Module: `N001-NPC-001`
- Mode: `SIMULATION_ONLY`
- Version policy: `NO_VERSION`
- Rule: `ADD_MORE_NEVER_ERASE`

## Files

| File | Purpose |
|---|---|
| `npc_reflection.py` | Offline parser and safety validator for a .tzm capsule |
| `NPC_REFLECTION_CAPSULE.txt` | Plain-text portable record |
| `README.md` | Architecture, lineage and governance |
| `npc_reflection_viewer.html` | Local browser viewer for pasted capsule text |
| `NPC_REFLECTION_CAPSULE.tzm` | Project-defined TGPSC text capsule |

## Model

NPC borrows the idea of stigmergy: agents coordinate indirectly by leaving
inspectable traces in a shared environment. In this project, a trace is a
typed data record with provenance, scope, evidence and permission status.
The ant analogy is an engineering metaphor, not a claim of biological
equivalence or autonomous AI communication.

## Processing

1. Receive a candidate signal.
2. Preserve its original source and lineage.
3. Validate its envelope and source references.
4. Check permission and evidence status.
5. Keep it local by default.
6. Hold unknown, conflicting, stale or unauthorized signals.
7. Append corrections and supersession records; never rewrite history.
8. Consider global routing only after explicit human review.

## Six gates

`SOURCE -> PERMISSION -> KNOWLEDGE -> EXCHANGE -> INTEGRITY -> HOLD`

HOLD applies to the affected signal or action, not automatically to the
entire project. An ACK means receipt/processing only, not agreement or truth.
Repeated copies from one source are not independent corroboration.

## Run the offline validator

From the repository root:

```sh
python npc/pheromone_reflection/npc_reflection.py npc/pheromone_reflection/NPC_REFLECTION_CAPSULE.tzm
```

The validator reads local text only. It does not access a network, credentials,
GitHub APIs, webhooks, devices or other agents. A valid result means only
that the capsule passes this limited structural/policy check.

## Evidence and implementation boundary

The existing NPC simulator and research record remain separate source artifacts.
This capsule does not replace them. The .tzm suffix is a project-defined
plain-text format, not a universal interchange standard. The HTML viewer
processes pasted text locally and does not fetch or transmit data.

## Invariants

- `ADD_MORE_NEVER_ERASE`
- `VERIFY_BEFORE_INTEGRATION`
- `USER_PROVIDED != VERIFIED`
- `UNKNOWN_SOURCE = HOLD`
- `SIMULATION != REAL_OPERATION`
- `NO_SECRET_IN_PUBLIC_GIT`
- `NO_AUTOMATIC_EXECUTION_FROM_SIGNAL`
- `OWNER_RETAINS_FINAL_AUTHORITY`

No live agent network, external transport, webhook, credential or autonomous
action is created by these files.
