<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.619577+07:00; TIMEZONE=Asia/Bangkok -->
<!-- ECHO_TIMESTAMP: 2026-12-08 | ROOM: 02_STRUCTURE_VALIDATION -->
# STRUCTURE VALIDATION

ตรวจชนิดไฟล์ ความครบถ้วน chain/residue/atom และ provenance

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
