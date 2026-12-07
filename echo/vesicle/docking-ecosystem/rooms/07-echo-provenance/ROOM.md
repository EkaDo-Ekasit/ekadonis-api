<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.623126+07:00; TIMEZONE=Asia/Bangkok -->
<!-- ECHO_TIMESTAMP: 2026-12-08 | ROOM: 07_ECHO_PROVENANCE -->
# ECHO PROVENANCE

เชื่อม input/output ด้วย timestamp, SHA-256 และ event lineage

## Inputs
- Source file paths and source identifiers
- Source status: USER_PROVIDED_UNVERIFIED until checked
- Parent event ID and timestamp

## Outputs
- Validated artifact references only
- Parameters and tool versions where applicable
- Result status: NOT_RUN until evidence exists

## Safety and provenance
- Preserve source bytes; write derived outputs separately
- Do not infer missing molecular structures or parameters
- Unknown source or failed validation -> HOLD this item
- No clinical, biological, or therapeutic conclusion is established

## Echo event
- Event date: 2026-12-08
- Mode: SIMULATION_ONLY
- Lineage: append-only
