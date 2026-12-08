# GOLDEN SOUND JUNCTION — ชุมทางเสียงทอง

**Parent:** NEBULA N-001  
**Related module:** NEBULA LIGHTNING — THE LIGHTNING MYSTERY  
**Mode:** SIMULATION ONLY / REFERENCE ONLY / NO_VERSION  
**Status:** architecture and data-contract proposal; not a deployed audio service.

## Mission
Create a provenance-preserving hub for natural and environmental sound: receive recordings or measurements, analyze waveform and frequency content, study echoes and resonance, connect sound with light/time/weather context, and create clearly labelled synthetic sound.

The hub begins with thunder but is designed to expand to rain, wind, water, birds, insects, forests, geological sounds, and other environmental audio. It does not treat every sound as a verified physical measurement.

## Core stations
1. SOUND INTAKE — import only user-authorized files or explicitly permitted public sources; preserve original bytes and metadata separately.
2. WAVEFORM LAB — duration, peak, RMS, clipping and envelope. Digital full-scale values are not sound-pressure measurements.
3. SPECTRUM LAB — windowed FFT and power spectral density; record sample rate, window, FFT size, hop size, weighting and averaging.
4. TIME-FREQUENCY ATLAS — spectrograms and time-varying acoustic features.
5. ECHO & RESONANCE — reverberation and impulse-response analysis only when source, room, microphone, geometry and method are documented.
6. NATURAL SOUND ATLAS — indexed categories for thunder, rain, wind, water, fauna, flora and other natural environments.
7. SOUND SYNTHESIS — generate original synthetic textures and educational examples, always labelled SIMULATED.
8. LIGHT–SOUND BRIDGE — link flash timestamps with thunder arrival, without claiming exact strike geolocation from sound alone.

## Thunder science baseline
Thunder is the acoustic shock wave associated with rapid heating and expansion of air along a lightning channel. The sound can begin as a sharp crack and develop into a longer rumble as waves from different portions of the channel arrive at different times. Atmospheric temperature structure can refract sound and alter audibility. Therefore, a thunder recording's loudness or rumble duration alone is not a reliable distance or strike-location measurement.

A rough classroom approximation is about 3 seconds per kilometre between flash and thunder, but actual propagation varies with atmospheric conditions. If thunder is audible, shelter immediately; do not remain outside to measure the delay.

## Analysis contract
- Store source class: RECORDED_AUDIO, MEASURED_SENSOR_DATA, PUBLISHED_REFERENCE, SYNTHETIC_AUDIO, or ILLUSTRATIVE_FIXTURE.
- Store sample rate, channel count, encoding/codec and duration.
- Keep original recording unchanged; derived files are separate children with processing lineage.
- Record all preprocessing, filters, window functions, FFT parameters and software versions.
- Treat amplitude as digital full scale unless a documented calibrated microphone and measurement chain support dB SPL.
- Separate raw waveform, derived features, human annotation and model-generated labels.
- Preserve uncertainty, clipping, background noise, microphone response and environmental limitations.

See SOUND_RECORD_SCHEMA.json and SIMULATION_SPEC.json.

## Six-room routing
- M01 SPACE_STATION_SURVIVAL — sound exposure, safe listening, field-recording safety and emergency context.
- M02 STARLIGHT_ONE — light/audio timestamp correlation, audiovisual observation and visualization.
- M03 NEBULA_BRAIN — feature extraction, evidence graph, pattern comparison and uncertainty.
- M04 ERA_LOST_ARCHIVE — original recordings, source licenses, metadata lineage and HOLD.
- M05 SCIENCE_LAB — acoustics, signal processing, FFT/STFT, impulse response and reproducible experiments.
- M06 COSMIC_EXPLORATION — natural sound atlas and cross-domain discovery.

This is routing metadata in the canonical repository only. It does not modify independent room repositories or separate room storage.

## Rights, privacy and safety
Do not scrape or redistribute copyrighted recordings without permission or a compatible license. Keep license and attribution with each asset. Do not capture people covertly, infer speaker identity, or upload private audio to third parties without explicit authorization. Follow local noise exposure guidance and use conservative listening levels. No medical diagnosis or surveillance use.

## Governance
ADD MORE, NEVER ERASE. VERIFY BEFORE INTEGRATION. USER-PROVIDED != VERIFIED. UNKNOWN SOURCE = HOLD. PDPA ZERO-STORE. SIMULATION ONLY. NO_VERSION.

## Research references
- NOAA — The Sound of Thunder: https://www.noaa.gov/jetstream/lightning/sound-of-thunder
- U.S. NWS — Understanding Lightning: Thunder: https://www.weather.gov/safety/lightning-science-thunder
- WMO International Cloud Atlas — Thunder: https://cloudatlas.wmo.int/en/thunder.html
- W3C Web Audio API 1.1 draft: https://www.w3.org/TR/2026/WD-webaudio-1.1-20260922/
- MDN AnalyserNode: https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode
