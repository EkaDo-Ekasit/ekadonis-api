# NEBULA N-001 — PROV / FAIR Interoperability Note
STATUS=PROPOSED_MAPPING
MODE=SIMULATION_ONLY
VERSION=NO_VERSION
LIVE_SYNC=NOT_ENABLED
POLICY=ADD_MORE_NEVER_ERASE

## Purpose
Map the chromosome-level event lineage to established provenance and research-data
principles without claiming formal standards conformance before implementation and
validation.

## W3C PROV mapping

| N001 concept | PROV concept | Meaning |
|---|---|---|
| source payload / dataset / file | prov:Entity | A versioned or immutable information object |
| capture / normalize / analyze / transmit / reconcile | prov:Activity | An operation that uses or generates entities |
| user / reviewer / service / agent | prov:Agent | An accountable actor |
| parent event / derived artifact | prov:wasDerivedFrom | Traceable derivation |
| source used by an activity | prov:used | Input relationship |
| output created by activity | prov:wasGeneratedBy | Generation relationship |
| reviewer responsibility | prov:wasAssociatedWith | Activity association |
| source attribution | prov:wasAttributedTo | Entity attribution |
| activity ordering | prov:wasInformedBy | Activity dependency |
| logical timestamps | prov:startedAtTime / prov:endedAtTime | Temporal provenance |

A local N001 event ID remains authoritative within this project. A PROV identifier
is a mapping, not a replacement. A new derived artifact must reference its source
entity and generating activity. Preserve the original artifact and its own
provenance record.

## FAIR mapping

- Findable: stable event/artifact IDs, descriptive metadata, searchable registry.
- Accessible: retrieval only through authorized channels and documented permissions.
- Interoperable: explicit schema, controlled event vocabulary, qualified links,
  and documented units/identifiers.
- Reusable: source citation, provenance, method, versionless canonical policy,
  rights/usage constraints, quality and validation status.

FAIR does not mean open/public. Private or sensitive artifacts remain access
controlled; metadata should not expose secrets or unnecessary personal data.

## Event lifecycle extension

DISCOVER -> CAPTURE -> NORMALIZE -> VALIDATE -> CLASSIFY -> ROUTE -> TRANSMIT
-> RECEIVE -> REFLECT -> ACKNOWLEDGE -> EXCHANGE -> RECONCILE -> REVIEW -> ARCHIVE

For every activity record:
- activity_id and event_id;
- used entity references;
- generated entity references;
- responsible agent reference;
- parent/correlation identifiers;
- logical time and measured time separately (if available);
- permission, provenance, validation and integrity status;
- explicit outcome and any unresolved HOLD.

## Integrity and delivery distinctions

- SENT != RECEIVED
- RECEIVED != ACKNOWLEDGED
- ACKNOWLEDGED != VALIDATED
- VALIDATED != APPROVED_FOR_RELEASE
- CI_PASS applies only to the exact commit and workflow run tested.
- A file read-back verifies content retrieval, not runtime correctness or scientific
  validity.
- A source citation does not independently validate a causal claim.

## Repository and workflow security gates

For future GitHub Actions workflows:
1. Use least-privilege workflow/job permissions.
2. Prefer workflow dependency lockfiles where available; otherwise pin third-party
   actions to reviewed full commit SHAs.
3. Keep pull-request validation read-only where possible.
4. Do not expose secrets to untrusted pull-request code.
5. Do not automatically merge, deploy, or modify branch protections from this
   lineage system.
6. Record the exact commit SHA for every CI claim.

## Verification status

This document is a design mapping. No PROV serializer, RDF export, FAIR evaluator,
cross-platform connector, or runtime synchronization is implemented by this note.
Formal conformance is NOT_TESTED. Hardware, clinical and scientific validity remain
outside this software provenance layer.

## References
- W3C PROV-DM: https://www.w3.org/TR/prov-dm/
- W3C PROV-O: https://www.w3.org/TR/prov-o/
- W3C PROV constraints: https://www.w3.org/TR/prov-constraints/
- FAIR Guiding Principles: https://doi.org/10.1038/sdata.2016.18
- GitHub Actions secure use: https://docs.github.com/en/actions/reference/security/secure-use
- GitHub Actions security hardening: https://docs.github.com/en/code-security/tutorials/secure-your-organization/protect-against-threats
