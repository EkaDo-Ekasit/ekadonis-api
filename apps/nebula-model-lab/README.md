<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.536492+07:00; TIMEZONE=Asia/Bangkok -->
# NEBULA N-001 :: ARAYA MODEL LAB

Full-stack React + Node.js prototype. Target branch: `n001-bridge-live`.

## Strict safety posture

- `SIMULATION_ONLY` at all times.
- Persistent UI banner: `MODE: SIMULATION_ONLY | GITHUB: NOT_CONNECTED | NOTEBOOKLM: NOT_CONNECTED | HARDWARE: NOT_CONNECTED`.
- The only permitted outbound request is a user-triggered Gemini model inference through Section 11. It may consume API quota and sends the prompt to Google. No GitHub, NotebookLM, Bluetooth, Wi-Fi, ESP32, phone, or browser-device connection is implemented.
- Device schema exports permanently set `hardware_connected: false`, `simulation_only: true`, and `execution_authorized: false`.
- P-Q-R-S-T and X/Y/Z/T are symbolic software simulation only, not medical measurements.
- GP PASS requires six checked items and an explicit named Human GP Sign-off.
- Continuity archive appends records only and exports JSON. It is browser-local, not a cloud archive; browser storage can be cleared by the user.

## Security

- `GEMINI_API_KEY` is read only by the Node server from its runtime environment.
- Never set `VITE_GEMINI_API_KEY` or place secrets in React code.
- Uses official `@google/genai` SDK (`>=2.34.0`) in Agent Platform enterprise mode and `ai.interactions.create`.
- Every model call uses `store: false` and the Section 6 governance system instruction.
- Server validates the allowlisted model, non-empty prompt, 8,000-character maximum, secret-like patterns, and basic per-IP rate limit (10 requests/minute).
- Client receives generic provider errors only; no stack trace or environment values.
- The model allowlist is exactly `gemini-4-hydrogen` and `gemini-3.8-flash`. Both are listed in current Google model documentation as Interactions API-capable models; account/project access, region, billing, and API enablement still apply.

## Run locally

Node.js 20+ recommended.

```sh
cd apps/nebula-model-lab
npm install
cp .env.example .env
# Add GEMINI_API_KEY to .env on the server only if you want to test live API calls.
npm run dev
```

Vite runs the React UI and proxies `/api` to the Node server. Production build:

```sh
npm run build
npm start
```

The Node server serves the built `dist` directory. Set `GEMINI_API_KEY` in the server runtime environment; do not expose it to the browser.

## Offline tests

```sh
npm test
```

Tests use Node's built-in test runner and inject a mocked Gemini interaction client. They make no Google API requests and spend no API quota.

## Sections

1. Echo Room & Time Cell Simulator — local X/Y/Z/T canvas, PQRST cycle, evidence gate, and explicit side-effect HOLD.
2. Section 11 Interactions API Tester — structured response format, Section 6 system instruction, Human GP review/sign-off, Section 12 experiment records, and append-only Mintra continuity archive.
3. Device Bridge — ESP32 / phone / browser schema builder with locked safety flags.

## Governance

Section 6 rules are encoded in `server/governance.js`. `UNKNOWN SOURCE = HOLD`, `VERIFY BEFORE INTEGRATION`, and `ADD MORE, NEVER ERASE` remain active. A complete phase sequence never grants permission or executes an action.
