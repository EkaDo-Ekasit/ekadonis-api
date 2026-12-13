# Audio Rights, Privacy and Safe Handling

## Rights
- Do not scrape or redistribute music, films, broadcasts, or field recordings without permission or a compatible license.
- Preserve creator, publisher, license URL, attribution text, territory/term restrictions and derivative-work rules.
- If rights are unknown, mark RIGHTS_UNVERIFIED and HOLD; do not ingest the media bytes or republish.
- Synthetic sound should be original and must not imitate a named artist or reproduce a protected recording.

## Privacy
- No covert recording or hidden microphone activation.
- No speaker identification, voiceprint creation, or sensitive-trait inference.
- Do not upload private audio to external services without explicit authorization.
- Apply data minimization and PDPA-aware retention; this repository specification does not itself guarantee deletion or zero storage in external services.
- Keep raw audio local or in an explicitly approved storage destination. Do not assume a connected cloud service is private by default.

## Listening and field safety
- Keep playback at conservative levels; avoid prolonged high-volume headphone listening.
- Do not enter exposed areas or remain outdoors during thunderstorms to record thunder.
- If thunder is audible, seek shelter; recording is never a reason to delay safety action.

## Data integrity
- Preserve original files unchanged.
- Store processing history and derive new artifacts rather than overwriting source audio.
- A cryptographic hash may be recorded only when actually computed from the exact file bytes.
