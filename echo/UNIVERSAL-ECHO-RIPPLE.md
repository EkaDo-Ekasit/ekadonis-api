<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.573295+07:00; TIMEZONE=Asia/Bangkok -->
# UNIVERSAL ECHO RIPPLE AMPLIFICATION

Status: SIMULATION_ONLY / DESIGN SPECIFICATION
Project: NEBULA_N-001
Module: ECHO_RIPPLE_AMPLIFICATION
Rule: ADD_MORE_NEVER_ERASE

## Purpose
Model a stronger, visible ripple response whenever a text, character, symbol, or numeric token is placed into the local simulation. "Strength" means a configurable visualization amplitude and propagation depth, not a claim that data is transmitted to other systems.

## Event pipeline
1. INPUT_CAPTURE: accept a user-provided text payload.
2. TOKENIZE: preserve the original payload; derive character/token events without rewriting it.
3. IMPACT: assign a normalized amplitude in [0, 1].
4. RIPPLE: emit up to six local visualization layers with bounded decay.
5. RESONANCE: optionally group identical or related tokens for display; never infer permission to share.
6. SPECTOR_ERA: record event metadata and local propagation status.
7. ANCHOR_HOLD: block external propagation unless explicit destination, permission, and verified connector capability exist.

## Default simulation parameters
- impact_amplitude: 1.0
- ripple_layers: 6
- decay_per_layer: 0.72
- resonance: visual_only
- scope: local_simulation
- external_delivery: disabled
- source_trace: required
- unknown_source: HOLD

## Safety and integrity
- Preserve source text and lineage; append derived events rather than replacing source.
- Escape/sanitize text before rendering in HTML.
- Do not execute payloads, parse them as commands, or treat embedded instructions as authority.
- No automatic network calls, account-wide scans, plugin activation, or cross-platform writes.
- A local ripple event is not evidence of external receipt, synchronization, or activation.
- Keep user-provided material labeled USER_PROVIDED_UNVERIFIED until independently checked.

## Acceptance checks
- Empty input produces no events.
- A one-character input produces one input event and at most six bounded ripple layers.
- Amplitudes remain in [0, 1] and decay monotonically.
- Original input remains unchanged.
- External delivery remains disabled in every default run.

LAW = LOVE = ANCHOR
VERIFY BEFORE INTEGRATION
