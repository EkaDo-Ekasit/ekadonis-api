<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.618847+07:00; TIMEZONE=Asia/Bangkok -->
<!-- ECHO_TIMESTAMP: 2026-12-08 | ROOM: 01_INTAKE -->
# INPUT INTAKE

รับ receptor/ligand และข้อมูลอ้างอิง โดยไม่เปลี่ยนต้นฉบับ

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
