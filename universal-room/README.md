# NEBULA Universal Room Contract

**Project:** NEBULA N-001  
**Root:** 1co-TGPSC-Hold  
**Version:** NO_VERSION  
**Mode:** SIMULATION_ONLY  
**Branch:** n001-universal-room-contract-20261209  
**Status:** additive implementation scaffold; not a live connector or account-wide deployment.

## What this adds

A reusable, machine-checkable contract for declaring a room's identity, repository and branch scope, state, authorization, source provenance and connector allow-list. The validator is deliberately offline and uses only Python's standard library.

It does **not** connect to GitHub, Slack, Vercel, Gmail, Outlook, Supabase or any other provider. It does not copy content between rooms, infer membership, inherit permissions, broadcast updates, deploy software, or change external resources.

## Six gates

`SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD`

A room must have an explicit repository and branch, stable room ID, owner/source references, declared read/write permissions and an explicit state. Unknown sources, missing permission, unverified destinations and invalid contracts remain HOLD.

## Room states

- `REGISTERED`: room identity is recorded; no access implied.
- `READ_ONLY_AUDITED`: scoped read-only inspection has been evidenced.
- `WRITE_APPROVED`: an explicit write authorization exists for the stated repository/branch/room.
- `HOLD`: unresolved source, permission, integrity or sensitivity issue.
- `DISCONNECTED`: no active connection is asserted.

## Files

- `schema/room-manifest.schema.json`: JSON Schema contract.
- `room_manifest.py`: dependency-free validator and CLI.
- `tests/test_room_manifest.py`: positive and negative unit tests.
- `examples/room-manifest.template.json`: intentionally non-operational template.

## Run locally

```bash
python universal-room/room_manifest.py universal-room/examples/room-manifest.template.json
python -m unittest discover -s universal-room/tests -v
```

The example contains placeholder values and is marked `HOLD`; replace them only with verified data and explicit authorization. Do not add secrets, tokens, mailbox contents, patient data or private message bodies.

## Rollout contract

1. Inventory exact repository ID and default branch.
2. Inspect repository purpose and room registry read-only.
3. Create a repository-specific manifest and map source lineage.
4. Validate permission independently for every room and destination.
5. Implement through a non-default branch and PR.
6. Merge only after exact-head CI and explicit owner approval.
7. Record the commit and verification receipt append-only.

Never perform account-wide fanout based solely on account membership or connector installation.

## External security references

- Slack conversation visibility is filtered by the scopes granted to the app; private channel access requires the appropriate scope: https://docs.slack.dev/apis/web-api/using-the-conversations-api/
- Vercel distinguishes team-level and project-level roles: https://vercel.com/docs/rbac/access-roles
- Supabase secret keys bypass Row Level Security and must remain server-side: https://supabase.com/docs/guides/getting-started/api-keys
- NIST Zero Trust Architecture: https://www.nist.gov/publications/zero-trust-architecture

## Governance

`ADD_MORE_NEVER_ERASE` · `VERIFY_BEFORE_INTEGRATION` · `USER_PROVIDED != VERIFIED` · `UNKNOWN_SOURCE = HOLD` · `PDPA_ZERO_STORE`.
