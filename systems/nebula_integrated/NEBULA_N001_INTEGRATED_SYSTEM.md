# NEBULA N-001 — Integrated System Architecture

PROJECT=NEBULA_N-001
ROOT=1co-TGPSC-Hold
VERSION=NO_VERSION
MODE=SIMULATION_ONLY
INTEGRATION=STAGED_FOR_REVIEW
LIVE_SYNC=NOT_ENABLED
CLINICAL_VALIDATION=NOT_ESTABLISHED
ADD_MORE_NEVER_ERASE=ACTIVE
VERIFY_BEFORE_INTEGRATION=ACTIVE
NO_AUTOMATIC_MERGE=ACTIVE
NO_DEPLOYMENT_CLAIMS=ACTIVE

## 1. Unified architecture

NEBULA is organized as a governed research-and-simulation architecture. Its modules exchange timestamped, provenance-labelled records through explicit interfaces. No module is assumed to be a live service or physically connected device.

### A. Biological research layer
- HEART_SYSTEM: electrical activation, excitation-contraction coupling, calcium cycling, mechanical work, coronary supply, mitochondrial energetics, quality control and recovery.
- MDEI: integrated dynamic-equilibrium research core.
  - D = ER/SR–mitochondria contact distance
  - A = MAM/MERC contact area
  - C = mitochondrial calcium flux
  - P = ATP production rate
  - MDEI = (S_D*S_A*S_C*S_P)^(1/4)
- ATP Reserve Capacity validation engine:
  - ARC = J_ATP_MAX - J_ATP_BASAL
  - REST → WORKLOAD → RECOVERY
  - ATP pool, ATP production flux and ATP reserve remain distinct.
- All normalized scales, directions, units, calibration ranges and biological coefficients remain undefined until sourced and validated. No MDEI or ARC score is calculated from wearable signals.

### B. Device network layer
Core pair: BLACK_BOX + RING_WATCH.
- BLACK_BOX: electric-cell power source, processing hub and logical master clock.
- RING_WATCH: signal receiver linked to the black box; sensor and radio capabilities require hardware specification.
- STEREO_COMPASS_HEADSET: compass input plus synchronized left/right directional-audio endpoint.
- Data route: RING → BLACK_BOX → HEADSET.
- Direction route: COMPASS → BLACK_BOX → STEREO.
- The compass sensor is assigned to the headset in the current concept; do not relocate it without an additive design decision.

### C. Synchronization and messaging
Every packet carries source, monotonic timestamp, kind, payload and optional quality metadata. The black box is the logical clock authority in the simulation. Validate clock offset, packet age, packet loss, end-to-end latency and left/right channel skew. Reject stale or unknown-source packets; mark missing data UNKNOWN/HOLD.

### D. Safety and evidence
- Hardware connected = false until bench evidence exists.
- Live sync = not enabled.
- Clinical validation = not established.
- Compass calibration and magnetic-interference checks are mandatory before navigation testing.
- Battery voltage/current/temperature limits must come from the actual cell datasheet.
- Directional audio mapping in the simulation is illustrative only and is not safe for real navigation.
- Biological claims require primary-source review, cell-type stratification, acute/chronic separation and causal evidence.
- User-provided or Grok-provided claims retain provenance and are not verified by receipt.

### E. Governance and external ecosystem
GitHub is the versioned evidence/archive surface. Data workflows analyze authorized datasets only. Supabase, Slack, Gmail, Outlook, Calendar, Vercel, Booking.com, Trip.com, Skyscanner, Flight Network, Binance, Public Equity Investing, Spotify, Apple Music and Product Design are optional external domains/connectors—not automatically connected subsystems. Each requires its own permission, purpose, schema, and audit trail. No financial trade, booking, message send, deployment, playlist change, database mutation or account-wide sync is implied by this architecture.

## 2. Unified event envelope

Required fields:
- event_id: stable unique identifier supplied by the implementation
- project: NEBULA_N-001
- module: source module name
- source: device, dataset, paper, user or connector identifier
- provenance: ORIGINAL / USER_PROVIDED / EXTERNAL_SOURCE / DERIVED
- verification: VERIFIED / DISPUTED / UNKNOWN / HOLD
- timestamp_monotonic_ms: source-local monotonic time where available
- timestamp_utc: optional wall-clock timestamp
- payload_type and payload
- quality_flags and limitations

Do not fabricate event IDs, timestamps, measurements, source metadata or verification state.

## 3. Integration sequence
1. Inventory source modules and preserve original lineage.
2. Normalize event envelopes without altering source values.
3. Validate schema, units, timestamps, provenance and missingness.
4. Connect simulation interfaces only.
5. Run unit tests and synthetic test vectors clearly labelled SIMULATED.
6. Bench-test hardware separately with datasheets and calibrated instruments.
7. Review evidence and safety gates.
8. Submit a draft pull request; human review required before merge or deployment.

## 4. Non-goals
This document does not create an autonomous agent, synchronize every account or discussion board, connect physical hardware, diagnose disease, calculate validated biological reserve, or authorize clinical use.
