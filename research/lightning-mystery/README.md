# NEBULA LIGHTNING — THE LIGHTNING MYSTERY

**Root:** 1co-TGPSC-Hold  
**Project:** NEBULA N-001  
**Mode:** SIMULATION ONLY / REFERENCE ONLY / NO_VERSION  
**Status:** Research scaffold; not an operational weather or lightning-warning service.

## Mission
Study lightning as a natural electrical discharge, distinguish observed physics from open scientific questions, build a transparent conceptual simulator, and maintain a safety-first evidence archive. “The mystery” means the parts of lightning formation and prediction that remain incompletely understood—not evidence of supernatural causes.

## Research lanes
1. Atmospheric electrification: charge separation in mixed-phase thunderclouds, ice crystals, graupel, supercooled water, and strong updrafts.
2. Discharge physics: initiation, stepped leaders, streamers, attachment, return strokes, dart leaders, intracloud and cloud-to-ground flashes.
3. Light and sound: luminous plasma channel, rapid air heating, pressure wave, thunder, and optical/acoustic observation limits.
4. Pattern analysis: branching geometry, flash/stroke distinction, polarity, event timing, and uncertainty.
5. Weather context and safety: official Thai Meteorological Department guidance and public science references. No lightning prediction or alert claim without a validated live data source and sensor/service integration.

## Evidence baseline
- Lightning is an electrical discharge between charge regions within clouds, between clouds, or between cloud and ground.
- A common negative cloud-to-ground flash develops a downward stepped leader; an upward streamer connects to it; the bright return stroke propagates back up the channel.
- Thunder is the acoustic shock wave produced by rapid heating and expansion of air around the lightning channel.
- Thunderstorm charge separation is associated with mixed-phase ice processes, but the complete microscopic initiation physics is not fully settled.
- This project does not claim to forecast the exact place and time of an individual lightning strike.

See EVIDENCE_LEDGER.md for source-level distinctions and open questions.

## Architecture / room routing
- M01 SPACE_STATION_SURVIVAL: safety protocols, exposure scenarios, emergency checklists.
- M02 STARLIGHT_ONE: optical observation, flash timing, camera limits, visual pattern rendering.
- M03 NEBULA_BRAIN: evidence graph, hypothesis comparison, provenance and uncertainty.
- M04 ERA_LOST_ARCHIVE: original sources, historical observations, unknown-source HOLD.
- M05 SCIENCE_LAB: atmospheric electricity, plasma, leader/streamer sequence, reproducible simulations.
- M06 COSMIC_EXPLORATION: cross-domain research, lightning types, upper-atmosphere events and open questions.

This is routing metadata inside the N-001 repository. It does not prove that separate room repositories or storage systems have been changed.

## Data contract
Each observation or source record should retain source URL and publisher; retrieval date/time in UTC; event time and timezone if known; location precision and coordinate provenance; measurement name, SI unit, instrument/method, and uncertainty; raw-source preservation pointer; evidence state (VERIFIED, DISPUTED, UNKNOWN, HOLD); and whether a value is observed, derived, simulated, or illustrative.

Do not infer strike location from a photograph alone. Do not mix flash counts with stroke counts. Do not present simulated branches as measured electric-field paths.

## Simulation boundary
The first simulator is a visual/conceptual model, not a discharge solver. It may render cloud charge regions; branching leader paths using seeded stochastic rules; streamer connection and return-stroke animation; optional repeated strokes and flicker; and an illustrative flash-to-thunder delay. Every screen and export must label synthetic output as SIMULATED. No high-voltage experiment, lightning triggering, or physical-device control is in scope.

## Safety
If thunder is audible, move to a substantial enclosed building or a hard-topped vehicle and follow local official warnings. Avoid open fields, isolated trees, water, exposed metal, and outdoor activity during a thunderstorm. This research module is not an emergency alert service.

Thai reference: https://www.tmd.go.th/info/พายุฝนฟ้าคะนอง

## Governance
- ADD MORE, NEVER ERASE.
- VERIFY BEFORE INTEGRATION.
- USER-PROVIDED != VERIFIED.
- UNKNOWN SOURCE = HOLD.
- SIMULATION ONLY / conceptual-not-alive.
- NO_VERSION: do not assign a numbered version.
- No default-branch write, merge, deployment, live alert, or sensor connection is implied by this draft PR.

## Review checklist
- [ ] Review scientific claims against the evidence ledger.
- [ ] Keep open scientific questions explicitly unresolved.
- [ ] Verify source dates, units, and provenance before ingesting observations.
- [ ] Keep simulation fixtures separate from real observations.
- [ ] Review safety copy against current Thai official guidance.
- [ ] Confirm room mapping before any cross-repository rollout.

## Cross-module integration — GOLDEN SOUND JUNCTION

The companion sound hub is defined at [research/golden-sound-junction/README.md](../golden-sound-junction/README.md). It handles thunder audio as one natural-sound category and provides provenance-aware waveform, spectrum, time-frequency, echo/resonance and audiovisual timing analysis.

The sound hub does not infer exact strike location from thunder loudness or delay, and it does not replace lightning safety guidance. Recorded audio, calibrated measurements and synthetic audio remain distinct data classes.
