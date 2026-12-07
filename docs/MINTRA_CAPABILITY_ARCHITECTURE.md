<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.564876+07:00; TIMEZONE=Asia/Bangkok -->
# MINTRA Capability Architecture
Protocol: ARAYA-CAPABILITY-ROOM-A
Target branch: n001-bridge-live
Mode: DOCUMENTATION + SIMULATION ONLY

## Purpose

Build a versioned capability archive around the hosted Mintra/ChatGPT
assistant. The archive preserves capability descriptions, adapter contracts,
schemas, test results and operational Echo records so the project can evolve
without pretending that the hosted assistant itself has been copied.

## Architecture

```text
                  USER / CHAT BOARD
                         |
              authorized request / query
                         |
               MINTRA / CHATGPT HOST
              (hosted model and tools)
                         |
            capability discovery + policy
                         |
               CONNECTOR / ADAPTERS
          /           |           \
       GitHub       Files      Other APIs
          |           |           |
          +------ ARAYA ECHO ROOM-+
                         |
                append-only records
                         |
                 registry + audit
                         |
                status / report back
```

GitHub stores the archive and can run bounded GitHub Actions jobs. It is not
a general-purpose always-on broker and does not host the private ChatGPT
model runtime. A conversation does not automatically poll the repository;
a supported connector or explicit retrieval step is needed.

## Capability groups

1. Language and conversation
2. Research and source retrieval
3. File and knowledge management
4. Software development and GitHub operations
5. Email and calendar productivity
6. Data analysis, calculation and reporting
7. Image and design production
8. Shopping, travel and reservations
9. Device and edge connectivity
10. Scheduled and event-driven automation

The registry lists families, not guaranteed account entitlements. Every
session must discover which tools are actually available and authorized.
Do not infer access from a product name or a historical session.

## Adapter contract

Every adapter must document:
- stable adapter and capability IDs;
- source and destination;
- read/write direction;
- data classes and retention;
- required scopes and user authorization;
- side effects and confirmation gates;
- timeout, retry and idempotency behavior;
- audit event schema;
- verification evidence and last-tested date.

Read-only is the default. Sending messages, changing files, creating events,
purchases, bookings, financial transactions and physical device control are
write actions. Require explicit authorization for the particular action.
A prior authorization must not be treated as unlimited future consent.

## Echo record lifecycle

DISCOVER -> REGISTER -> AUTHORIZE -> CONNECT -> VERIFY -> MONITOR

Only observed facts become VERIFIED. Use HOLD for unknown source, missing
permission, stale status, unsupported protocol or failed tests. Corrections
are new append-only events; do not rewrite the historical record.

## Always-on meaning

A GitHub Actions schedule can execute a workflow while enabled, subject to
GitHub's scheduling and repository rules. It does not mean ChatGPT is
continuously running. A scheduled pulse records only that the workflow
executed. It cannot prove that a person, assistant conversation, device,
network route or downstream API was online.

GitHub scheduled workflows are controlled by the repository's default-branch
rules. The current project policy keeps work on n001-bridge-live and does not
authorize changes to main. Therefore any schedule staged only on the feature
branch must be treated as DORMANT until separately enabled through an
approved default-branch change or another explicitly configured scheduler.

## Privacy and security

- Never store credentials, tokens, private keys or personal records in this
  public repository.
- Use GitHub Actions secrets only for narrowly scoped credentials when a
  real integration is approved.
- Do not put private conversation transcripts into public Echo events.
- Publish only minimal, non-sensitive operational metadata.
- SHA-256 can detect content changes; by itself it does not authenticate
  who produced an event.
- Fail closed: missing permission or invalid signature means HOLD.

## Verification boundary

Repository tests validate local schemas and policy checks only. They do not
validate live ChatGPT behavior, provider APIs, account permissions, physical
hardware, Bluetooth pairing, internet availability or end-to-end delivery.
Each of those requires a separate test with evidence.
