# NOAH CYCLE — Portable Vessel and Letter Capsule Interchange

**Record:** `N001-NOAH-CYCLE-PORTABLE-CARRIER`  
**Version:** `NO_VERSION`  
**State:** `SIMULATION_ONLY`

## Purpose
The NOAH CARRIER is a conceptual portable vessel that transports independent letter capsules through a manifest. Capsules may be sequenced, bundled, or cross-referenced, but their original payloads and lineage remain separate and recoverable.

## Operating cycle
`INTAKE → SOURCE_CHECK → CAPSULE_SEAL → MANIFEST_BUILD → LOAD → DISPATCH_SIMULATION → ARRIVAL_SIMULATION → RECEIVE_CHECK → UNLOAD → ARCHIVE`

## Interchange modes
- **SEQUENCE:** ordered carriage of separate capsules.
- **BUNDLE:** multiple capsules under one manifest; no payload concatenation.
- **CROSS_REFERENCE:** explicit links between capsules, preserving each source.
- **HOLD:** isolated carriage for unknown-source, disputed, or permission-pending items.

## Letter capsule minimum contract
`capsule_id`, `original_title`, `source_reference`, `payload_type`, `created_at`, `verification_state`, `handling_state`.

Original identity and source lineage are immutable. A manifest may reference and order capsules; it must not overwrite their contents or convert an unverified source into a verified one.

## Room routing
The route registry names M01–M06 as possible destinations. Routing is a proposal only; each room requires its own permission and validation. M04 ERA LOST ARCHIVE remains HOLD.

## Safety and governance
- `ADD_MORE_NEVER_ERASE`
- `VERIFY_BEFORE_INTEGRATION`
- `USER_PROVIDED != VERIFIED`
- `UNKNOWN_SOURCE = HOLD`
- `PDPA_ZERO_STORE`
- No secrets, patient data, or sensitive personal payloads.
- No live transport, provider sync, external write, or checksum is claimed by this simulation.
- The six gates remain: SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD.

## Example
A manifest can carry `CAPSULE-001` and `CAPSULE-002` together while preserving both capsule IDs, titles, source references, and verification states. On arrival, each capsule is checked and archived independently.

**Interpretation:** The vessel is the carrier; the capsule is the portable unit; the manifest is the cargo index; the receipt is the arrival record.

## Biblical and historical synthesis

- [Biblical and historical synthesis](research/NOAH_BIBLICAL_SYNTHESIS_NO_VERSION.md) — bounded study of Genesis 6–9, Hebrew terms tēḇāh / zāḵar / berît, historical comparisons and preservation principles.
- [Machine-readable synthesis](research/NOAH_BIBLICAL_SYNTHESIS_NO_VERSION.json)
- [Separated room-routing register](rooms/NOAH_CROSS_ROOM_ROUTING_NO_VERSION.json) — NOAH M01–M06 are distinct from the six Human Cell-Time-Organ Atlas rooms; all routes are proposals and M04 remains HOLD.
- [Biblical synthesis validator](research/validate_noah_biblical_synthesis.py) — structural checks only; not a theological or historical truth validator.

Validator note: the biblical synthesis check preserves Hebrew transliteration and Unicode punctuation as authored; CI validates structure only.
