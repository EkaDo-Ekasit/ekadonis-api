<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.558634+07:00; TIMEZONE=Asia/Bangkok -->
# ARAYA Chat Board Command Bridge A

Status: IMPLEMENTED AS A WORKFLOW CONTRACT; ASSISTANT-OPERATED; NOT A 24/7 DAEMON

## Purpose

A request written in the ChatGPT conversation is the human-facing command input.
The assistant interprets it, scopes the work, and uses an available authorized
GitHub connector to create or update repository artifacts. GitHub Actions then
runs repository checks when the configured workflow triggers. The assistant
reads the real result and reports it back in the same conversation.

## Operating loop

1. BOARD INTAKE — understand the current request.
2. SCOPE AND GUARD — confirm repository, branch, files, data class, and permissions.
3. CAPABILITY ROUTE — use only tools available and authorized in this session.
4. GITHUB BUILD — make additive changes on `n001-bridge-live`.
5. CI VERIFY — inspect the actual workflow run, conclusion, and job steps.
6. BOARD REPORT — return commit, changed files, test result, and limitations.

## Fixed project boundaries

- Repository: `EkaDo-Ekasit/ekadonis-api`
- Working branch: `n001-bridge-live`
- Protected target: `main` — do not merge or write without explicit approval.
- Policy: ADD MORE, NEVER ERASE.
- Unknown source or missing permission: HOLD.
- No claim of execution without observable evidence.
- No secrets or personal data in this public repository.
- External actions, purchases, bookings, messages, and device commands require
  action-specific authorization.
- GitHub stores code, schemas, documentation, tests, and Echo records; it does
  not host or export the ChatGPT model and does not automatically wake this chat.

## What “run from the board” means

It means the assistant can receive a request here and, when the relevant
connector and permissions are available, carry out a scoped repository action.
It does not mean the ChatGPT interface is directly wired to a permanent webhook,
or that a background Mintra process is continuously alive.

## Evidence discipline

A repository write is reported only with its commit SHA and branch.
A CI pass is reported only after reading the workflow run and job steps.
A device connection is reported only after an end-to-end test on identified
physical hardware. Design files and simulation are not hardware verification.

## Canonical contract

See `capabilities/board-command-contract.json` for machine-readable stages,
defaults, boundaries, and evidence requirements.
