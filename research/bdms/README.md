# BDMS Research Data

This folder stores only public professional directory and appointment-schedule observations.

## Files

- source_registry.json — known official source entry points and connection/evidence states.
- observations.csv — append-only dated snapshots. Add rows; do not overwrite previous observations.
- change_log.csv — append-only differences between snapshots.

## Capture rules

1. One row per observed schedule slot and source snapshot.
2. Record observed_at and recorded_at with explicit timezone offsets.
3. Preserve the source's exact displayed schedule date/time and timezone.
4. Leave unknown values blank; never fabricate a phone number, appointment time or source update timestamp.
5. Use only official hospital switchboard / appointment channels, not personal staff numbers.
6. A missing row in a later snapshot means NOT_FOUND_IN_SNAPSHOT, not confirmed cancellation.
7. Store source URL and a stable observation identifier for every captured row.
8. Keep previous rows permanently; append corrections and change events.
9. Do not store patient data or private profile fields.
10. Do not run crawlers or authenticated requests until access permission and source terms have been reviewed.

## Initial state

The repository currently contains source discovery metadata and empty ledgers. No individual doctor schedule has been captured or verified yet.
