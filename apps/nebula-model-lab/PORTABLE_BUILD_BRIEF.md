<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.536343+07:00; TIMEZONE=Asia/Bangkok -->
# PORTABLE BUILD BRIEF — NEBULA N-001 :: ARAYA MODEL LAB

Use this brief when continuing the prototype in an external Build environment.

## Build target
Create or continue a full-stack React + Node.js application named
`NEBULA N-001 :: ARAYA MODEL LAB`. Preserve the current implementation under
`apps/nebula-model-lab/` as the source of truth. Do not replace it with a frontend-only
mockup. Keep the project in strict `SIMULATION_ONLY` mode.

## Existing project structure
- `src/App.jsx`, `src/main.jsx`, `src/style.css`: React UI
- `server/index.js`, `server/app.js`: Node/Express runtime and API validation
- `server/governance.js`: Section 6 governance and structured response schema
- `server/app.test.js`: offline Node test suite with injected mock Gemini client
- `.env.example`: server-only environment variable template
- `README.md`: local setup and safety notes

## Immutable runtime banner
Show this exact persistent banner on every tab:
`MODE: SIMULATION_ONLY | GITHUB: NOT_CONNECTED | NOTEBOOKLM: NOT_CONNECTED | HARDWARE: NOT_CONNECTED`

Do not claim a live connection merely because the source code is stored in GitHub.

## Required tabs
1. **Echo Room & Time Cell Simulator** — X/Y/Z/T coordinate canvas, P-Q-R-S-T
   symbolic event phases, evidence labels, and Safety Gate states
   `SIMULATION_READY` / `HOLD`. `UNKNOWN` evidence and unapproved side-effect
   proposals must block readiness. No real action may be executed.
2. **Section 11 + Continuity** — POST `/api/lab/section11-check`, structured
   `response_format`, Section 6 governance system instruction, explicit named Human
   GP Sign-off before GP `PASS`, Section 12 experiment records, and Mintra's
   append-only continuity archive with JSON export and the policy
   `ADD MORE, NEVER ERASE`.
3. **Device Bridge** — ESP32 / phone / browser schema builder. Hard-lock
   `hardware_connected: false`, `simulation_only: true`, and
   `execution_authorized: false`.

## Security requirements
- Keep `GEMINI_API_KEY` only in the Node server runtime. Never use a `VITE_*`
  variable or expose the key to React.
- Use official `@google/genai >=2.34.0` SDK in enterprise mode and Gemini Interactions API:
  `ai.interactions.create({ model, input, store: false, system_instruction,
  response_format })`.
- Use exactly this model allowlist: `gemini-4-hydrogen`, `gemini-3.8-flash`.
- Reject empty, oversized, non-string prompts and text matching
  `AIza...`, `AQ...`, `sk-...`, or `Bearer ...` secret patterns.
- Apply per-IP rate limiting. Do not return stack traces, environment values, or
  raw provider exceptions.
- Validate the model's structured output: six Section 6 gates in order, evidence
  labels explicit, and `side_effects_authorized: false`. If `UNKNOWN` evidence or
  HOLD gate results are paired with `SIMULATION_READY`, reject the result.
- The only permitted outbound request is the user-triggered Gemini inference.
  It may consume Google API quota. No GitHub, NotebookLM, device, account, or
  third-party write/command actions are permitted.

## Section 6 governance
Apply these gates in order:
`SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD`.
Use `USER_PROVIDED != VERIFIED`, `UNKNOWN SOURCE = HOLD`,
`VERIFY BEFORE INTEGRATION`, and `ADD MORE, NEVER ERASE`.
A complete PQRST cycle, coordinate, timer, or model response never grants permission.

## Offline verification
Run `npm test` and `npm run build` from this project directory.
Tests must inject a mocked Gemini interaction function; they must not call Google,
spend API quota, or require a real API key.

## Do not do
- Do not deploy, publish, merge to `main`, connect devices, or activate live sync.
- Do not add autonomous actions, background jobs, external write permissions, or
  auto-approval.
- Do not claim clinical ECG measurement or real biological heartbeat data.
- Do not erase the archive or overwrite original canon; append new records only.

## Current status
Prototype source is stored on branch `n001-bridge-live`. GitHub, NotebookLM, and
hardware remain disconnected at runtime. Continue by editing the existing project
and keeping the security and governance boundaries intact.
