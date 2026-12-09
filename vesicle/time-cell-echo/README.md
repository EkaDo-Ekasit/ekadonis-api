# TIME-CELL ECHO VESICLE
Status: SIMULATION_ONLY / portable software capsule / NO_VERSION
Project: NEBULA N-001
Rule: ADD_MORE_NEVER_ERASE
Branch: n001-bridge-live

## Purpose
A small, inspectable event capsule for carrying time provenance and bounded
Echo signals between systems. It is a software/data structure, not a biological
vesicle, living cell, autonomous agent, or covert propagation mechanism.

## Capsule contents
- `schema/echo-event.schema.json`: event envelope contract.
- `time_cell_echo.py`: standard-library-only event-chain and verification tool.
- `tests/test_time_cell_echo.py`: deterministic unit tests.
- GitHub Actions workflow: test and package a ZIP artifact on changes to this
  directory or its workflow.

## Time-cell model
Each event keeps separate clocks:
- `source_time`: time claimed by the originating source; nullable and untrusted.
- `observed_at`: time the receiving process observed the event.
- `recorded_at`: UTC timestamp assigned when the local record was created.
- `sequence`: monotonic position within one ledger.
- `previous_hash` and `event_hash`: SHA-256 integrity chain.

The hash chain detects accidental or unauthorized alteration of a ledger. It
does not prove who authored an event, prove source truth, or provide a digital
signature. Use authenticated signatures separately when required.

## Echo envelope
An Echo is a bounded, typed message with an explicit scope and permission state.
Default permission is HOLD. Unknown source, missing permission, expired
message, schema mismatch, or broken chain must remain HOLD. A receiver must
validate and explicitly approve import. The capsule never scans for targets,
self-installs, self-replicates, opens network connections, or executes payloads.

## Safe integration contract
1. Export the ZIP artifact from the GitHub Actions run.
2. Inspect files and verify the ledger/hash chain locally.
3. Confirm source, license, data classification, destination, and permissions.
4. Import only into a named, allowlisted destination with its owner's approval.
5. Run the destination's own tests and retain its receipt/commit/run evidence.
6. Keep unknown or unsupported items in HOLD; preserve original records.

## Local use
Python 3.10+; no third-party packages required.

```bash
python vesicle/time-cell-echo/time_cell_echo.py create \
  --ledger echo-ledger.jsonl \
  --source "local-research-note" \
  --scope "read-only:local-project" \
  --message "Echo capsule receipt" \
  --permission HOLD

python vesicle/time-cell-echo/time_cell_echo.py verify --ledger echo-ledger.jsonl
```

Use `permission=APPROVED` only after the receiving system's owner has granted
the relevant scope. APPROVED is a recorded assertion, not a credential.

## Evidence boundaries
- GitHub commit = source files stored on this branch.
- Successful workflow + artifact = tested package produced by GitHub Actions.
- Neither proves installation or activation in any other system.
- No external system is modified by this capsule.
- This is a versionless specification; do not assign a numbered product version.

## Lineage
Created additively in `EkaDo-Ekasit/ekadonis-api`, branch
`n001-bridge-live`. It does not modify `main`, replace earlier Echo records,
or claim account-wide synchronization.

## Latest build receipt
See [BUILD_RECEIPT.md](BUILD_RECEIPT.md) for the observed successful GitHub Actions test/package run and artifact digest. This is build evidence only, not evidence of external installation.


## Travel Luggage event-domain extension — 2026-12-09
- [NEBULA Travel Luggage module](../../research/travel-luggage/README.md)
- [Luggage event and asset specification](../../research/travel-luggage/NEBULA_TRAVEL_LUGGAGE_001.md)
- The existing Echo event envelope may carry BAG_REGISTERED, DIMENSIONS_MEASURED, WEIGHT_MEASURED, BATTERY_SCREENED, CHECKED_IN, ACCEPTED_BY_CARRIER, ARRIVED, DAMAGE_OBSERVED, CLAIM_OPENED and REPAIRED metadata events.
- Event payloads must exclude passenger identity, itinerary/PNR, passport, home address, baggage-tag ID, precise live location, private tracking URL, contents photos, valuables inventory, lock combination and credentials.
- Echo is data-only. This extension does not track a person, unlock a bag, control wheels/motors or connect to a live airline system. Default permission remains HOLD.
- No schema version change; NO_VERSION and ADD_MORE_NEVER_ERASE are retained.
