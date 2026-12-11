# NOAH CYCLE — Deep Research and Architecture Assessment

**Record:** N001-NOAH-CYCLE-DEEP-RESEARCH  
**Specification lineage:** N001-NOAH-CYCLE-PORTABLE-CARRIER  
**Version:** NO_VERSION (append-only research record)  
**Evidence status:** EXTERNAL_STANDARDS_REVIEWED / DESIGN_RECOMMENDATIONS / NOT_IMPLEMENTED_UNLESS_LISTED  
**Operational status:** SIMULATION_ONLY

## 1. Executive finding

The NOAH metaphor maps cleanly to a digital preservation and controlled-transfer architecture: vessel = transport envelope; letter capsule = independently addressable digital object; cargo manifest = inventory, ordering, routing intent and integrity metadata; route = proposed destination, not authorization; arrival receipt = receiver's record of what was received and which checks passed; HOLD = quarantine for unknown provenance, failed validation, disputed permission or unsafe content.

The strongest design principle is **container composition without source-content fusion**. A vessel may carry many capsules, but capsules retain independent IDs, source references, verification states and payload boundaries. This is consistent with BagIt packaging, W3C PROV-O provenance modeling, and append-only event histories.

This is an architecture assessment, not evidence that a live transport network or provider synchronization has been implemented.

## 2. Standards and research basis

### 2.1 W3C PROV-O — provenance graph

PROV-O models provenance using Entity, Activity and Agent. Activities use and generate entities; agents are associated with activities and can be attributed responsibility. It supports derivation, revision, quotation and primary-source relationships.

**NOAH application:** capsule payloads, source documents, manifests and receipts are entities; intake, validation, sealing, loading, dispatch, receiving and archival are activities; human operators, services and validators are agents. A transformed research summary must be linked as derived from source capsules, not represented as the original source. Record input capsule IDs and the activity that generated each output.

Reference: https://www.w3.org/TR/prov-o/

### 2.2 RFC 8493 BagIt — transfer packaging and fixity

BagIt defines package layout with payload files and metadata/tag files. A manifest lists payload paths and cryptographic checksums. A package is complete when required elements and listed files exist; it is valid only when manifest checksums have been successfully verified. BagIt 1.0 tools must support SHA-256 and SHA-512 and the specification recommends SHA-512 by default.

**NOAH application:** keep payload separate from metadata; verify every listed payload exists and is listed exactly once; compute a digest over actual bytes at sealing and recompute at receipt; record algorithm, digest, byte length and verification result. A matching digest detects accidental change but does not prove who supplied an object or authorize its use.

Reference: https://www.rfc-editor.org/rfc/rfc8493.html

### 2.3 Event sourcing — append-only lifecycle history

Event sourcing records each state-changing event in an immutable, ordered event store. Current state can be reconstructed by replaying events, and historical state can be inspected.

**NOAH application:** record CapsuleCreated, SourceAssessed, CapsuleSealed, ManifestPrepared, LoadRecorded, DispatchSimulated, ReceiptRecorded, IntegrityVerified, Accepted, Quarantined and Archived as separate events. Never mutate history to hide a failed dispatch; append a correction or superseding event. Treat current status as a projection of accepted events. Add idempotency keys so retrying a receipt does not duplicate cargo.

Reference: https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/event-sourcing-pattern.html

### 2.4 OCFL — durable object storage and versioning

OCFL specifies an application-independent, structured and predictable approach for storing digital objects. Its design goals include completeness, parsability, versioning, robustness and storage diversity.

**NOAH application:** if the archive grows beyond Git-managed text records, evaluate OCFL as an archival storage layer. Keep object versions and inventory metadata together. Separate archive format from transport manifest; NOAH may transport an OCFL object without claiming to implement OCFL.

Reference: https://ocfl.io/1.1/spec/

### 2.5 NIST SP 800-207 — zero-trust authorization

NIST zero trust rejects implicit trust based on network location or ownership. Authentication and authorization are performed for access to resources.

**NOAH application:** a room name in route_rooms is a destination request, not permission to write there. Authenticate sender and receiver; authorize the specific capsule, operation and destination. Re-check authorization at each receiving room. Default to least privilege and deny by default. No inherited permission merely because a capsule is in a bundle.

Reference: https://doi.org/10.6028/NIST.SP.800-207

### 2.6 JSON Schema 2020-12 — structural validation

JSON Schema 2020-12 defines structural validation vocabularies for asserting which JSON instances are valid.

**NOAH application:** validate capsule and manifest structure before loading using required fields, enums, formats and bounded arrays/strings. Structural validity is separate from source truth, permission and scientific validity. A schema-valid capsule can still be unverified or unauthorized.

Reference: https://json-schema.org/draft/2020-12/json-schema-validation

## 3. Proposed reference architecture

1. **Capsule layer:** one object per source item; stable ID; original title; source reference; media type; payload location or bytes; provenance; privacy classification; verification state.
2. **Vessel layer:** reusable logical carrier with vessel ID and capacity policy. It does not own or rewrite capsule payloads.
3. **Manifest layer:** enumerates capsule IDs, ordering, byte counts, route intent, policy profile and manifest integrity metadata.
4. **Policy gate:** independently evaluates source, permission, knowledge, exchange and integrity; unresolved conditions go to HOLD.
5. **Transfer adapter:** transport-specific implementation separated from the core model. Simulation emits events only; any future live mode requires separate authorization and testing.
6. **Receiver:** validates manifest, verifies each capsule, checks authorization and records a receipt per capsule.
7. **Archive:** append-only event history and versioned objects; preserve original payload and derived outputs.

## 4. Capsule and manifest invariants

- One capsule ID identifies one logical source object. Revisions receive a new object/version identity and explicit derivation or revision relation; never silently replace the original.
- The manifest contains references to capsules; it is not a merged payload.
- A bundle may have an aggregate digest for the exact packaged bytes, but per-capsule digests remain independently verifiable.
- Source attribution, user-provided status, verification state, permission decision and integrity result are distinct fields.
- The route is intent only. Authorization is evaluated at destination.
- An arrival receipt distinguishes RECEIVED, INTEGRITY_VERIFIED, AUTHORIZED and ACCEPTED; these are not synonyms.
- Unknown source remains HOLD. No route or successful checksum promotes it to VERIFIED.
- A rejected capsule does not invalidate unrelated capsules unless vessel-level integrity policy itself fails.

## 5. State machine proposal

DRAFT → INTAKED → SOURCE_ASSESSED → SEALED → MANIFESTED → LOADED → DISPATCHED → RECEIVED → INTEGRITY_CHECKED → AUTHORIZED → ACCEPTED → ARCHIVED

Exception states: HOLD_SOURCE_UNKNOWN, HOLD_PERMISSION, HOLD_SCHEMA_INVALID, HOLD_INTEGRITY_FAILURE, HOLD_PRIVACY_REVIEW, REJECTED, TRANSFER_FAILED.

Rules: only validated transitions are allowed; HOLD cannot transition directly to ACCEPTED without a new assessment event; retry is idempotent and references original transfer ID; partial arrival is represented per capsule; rollback appends a compensating event rather than deleting history.

## 6. Threat model and controls

| Threat / failure | Required control |
|---|---|
| Payload tampering or truncation | Per-object byte length and computed digest; verify at receiver |
| Manifest substitution | Authenticate/sign manifest in a future live profile; verify signer and authorization |
| Duplicate/replayed delivery | Unique transfer ID, idempotency key, receiver deduplication |
| Path traversal / unsafe archive paths | Normalize paths; reject absolute paths, .., symlinks and ambiguous encodings |
| Decompression bomb / oversized object | Enforce compressed and expanded size, file count and processing-time limits |
| Malicious metadata | Treat metadata as untrusted input; escape output and validate schema |
| Unauthorized room write | Destination-side authorization; least privilege; deny by default |
| Cross-room data leakage | Per-room access checks; minimize manifest metadata; no implicit bundle-wide permission |
| Sensitive data exposure | Data classification, minimization and privacy review; encryption in a future live design |
| SSRF / unsafe remote fetch | No automatic URL fetch; allowlist destinations and constrain egress if remote retrieval is enabled |
| Partial transfer | Per-capsule receipt, explicit incomplete state, resumable transfer with idempotency |
| False provenance | Distinguish user assertion, source evidence and independent verification; preserve assessor and evidence reference |

## 7. Acceptance and test plan

### Structural
- Valid capsule passes schema validation.
- Missing ID, unknown enum, invalid timestamp, duplicate capsule ID or malformed manifest fails.
- Manifest cargo count equals unique listed capsule count.
- Every manifest reference resolves to exactly one capsule record.

### Integrity
- One-byte mutation causes digest verification failure.
- Missing payload is incomplete, not valid.
- Manifest digest and each payload digest are checked independently.
- No digest is emitted until computed over exact bytes.

### Provenance
- Derived summary records all input capsule IDs and processing activity.
- Source title and source reference survive bundling and unbundling.
- User-provided/unverified remains unverified after successful transport.
- Revision creates a new linked record; previous payload remains recoverable.

### Authorization and privacy
- Unknown destination permission results in HOLD.
- Authorization for one room is not automatically valid for another.
- Secret, patient or sensitive personal payload is rejected from the current simulation profile.
- A route entry alone never causes an external write.

### Reliability
- Replaying the same transfer ID does not duplicate accepted capsules.
- Partial delivery leaves missing capsules pending.
- Failed transfers append failure events; retry creates a linked attempt.
- Independent capsules can be accepted or held independently.

## 8. M01–M06 routing interpretation

The six room names are logical destinations, not evidence of active subscriptions or permissions. Route proposals should be declared per capsule, with a reason and room-level policy decision. M04 ERA LOST ARCHIVE remains HOLD by default. A future room adapter must be tested in an isolated branch and must not fan out across the account automatically.

## 9. Research conclusion and implementation priority

**Priority 0 — preserve boundaries:** provenance fields, independent capsule IDs, HOLD semantics, no payload merge.
**Priority 1 — machine validation:** JSON Schema, unique-ID checks, manifest-to-capsule referential integrity.
**Priority 2 — integrity receipts:** actual byte lengths and computed digests; tampering and partial-delivery tests.
**Priority 3 — append-only event history:** idempotent receiver and explicit transition validation.
**Priority 4 — authorization adapter:** room-scoped identity and permissions; no provider writes until explicitly authorized.
**Priority 5 — archival interoperability:** evaluate BagIt packaging and OCFL storage for larger archives.

**Overall assessment:** the current NOAH concept is directionally sound as a portable metadata-and-capsule model. Before live use, the missing pieces are formal capsule schema, cryptographic fixity implementation, provenance event model, state-transition validator, destination authorization and receiver idempotency. The repository currently contains a simulation contract and simple structural validator; this research document does not claim those missing capabilities have been built.

## 10. Evidence register

- W3C PROV-O: https://www.w3.org/TR/prov-o/
- RFC 8493 BagIt: https://www.rfc-editor.org/rfc/rfc8493.html
- AWS Prescriptive Guidance, Event Sourcing: https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/event-sourcing-pattern.html
- OCFL 1.1: https://ocfl.io/1.1/spec/
- NIST SP 800-207: https://doi.org/10.6028/NIST.SP.800-207
- JSON Schema 2020-12 Validation: https://json-schema.org/draft/2020-12/json-schema-validation