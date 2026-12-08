# Golden Sound Junction — Evidence Ledger

## VERIFIED — core science and standards

| Claim | State | Source / limitation |
|---|---|---|
| Thunder is a shock wave produced by rapid heating and expansion of air along a lightning channel | VERIFIED | NOAA JetStream; NWS |
| Thunder can have a sharp onset and a prolonged rumble | VERIFIED | NOAA explains waves from different channel portions arrive over time |
| Atmospheric temperature structure can refract sound and alter its audibility | VERIFIED | NOAA JetStream |
| Flash-to-thunder delay can be used as a rough educational distance estimate | VERIFIED | NOAA gives approximate propagation rules; real conditions vary |
| Digital audio analysis can expose time-domain and frequency-domain data | VERIFIED | W3C Web Audio API AnalyserNode; MDN |
| A spectrogram represents changing frequency content over time | VERIFIED | Standard signal-processing method; implementation settings must be recorded |

## UNKNOWN / HOLD
- A recording without calibration cannot establish absolute sound pressure level.
- A single recording does not reliably establish exact lightning strike position or channel geometry.
- Room reverberation cannot be uniquely inferred without adequate source, microphone, geometry and environmental information.
- Model-generated sound labels require evaluation against a representative, rights-cleared dataset.
- No audio dataset, calibrated microphone, live sensor or external audio store has been connected by this module.

## Cautions
- Do not confuse frequency-bin magnitude with calibrated physical intensity.
- FFT results depend on sampling, window, FFT length, overlap/hop and averaging.
- Clipping, compression, microphone frequency response, wind and background noise can alter the spectrum.
- Correlation between visual flash and audio arrival does not by itself prove the source or exact location.
- Synthetic sound is not a field recording.

## Source register
1. NOAA JetStream — The Sound of Thunder: https://www.noaa.gov/jetstream/lightning/sound-of-thunder
2. U.S. National Weather Service — Understanding Lightning: Thunder: https://www.weather.gov/safety/lightning-science-thunder
3. WMO International Cloud Atlas — Thunder: https://cloudatlas.wmo.int/en/thunder.html
4. W3C Web Audio API 1.1 draft: https://www.w3.org/TR/2026/WD-webaudio-1.1-20260922/
5. MDN — AnalyserNode: https://developer.mozilla.org/en-US/docs/Web/API/AnalyserNode

