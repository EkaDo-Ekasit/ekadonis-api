<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.624403+07:00; TIMEZONE=Asia/Bangkok -->
# Vesicle membrane / envelope contract

Each capsule must carry capsule_id, source_id, source_status, created_at with timezone,
payload_ref, lineage, permission_scope, integrity_state, lifecycle_state, and audit_refs.

Gates:
- SOURCE: preserve origin; user-provided is not automatically verified.
- PERMISSION: deny by default when scope is absent.
- KNOWLEDGE: separate raw payload from interpretation.
- EXCHANGE: export only to explicitly authorized destinations.
- INTEGRITY: validate schema; record a digest only when actually computed.
- HOLD: quarantine uncertain or failed items without blocking unrelated items.

Do not place secrets, access tokens, credentials, or sensitive personal records in
portable public repository payloads. Redact before export.
