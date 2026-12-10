# Room Bus provider addendum — Canva and Health (2026-12-10)

Status: Draft branch update; review required; not merged or activated.
Rule: ADD_MORE_NEVER_ERASE.

## Canva
- Added as provider ID `canva` and included in the eligible room-provider list.
- Connector availability is observed in the ChatGPT session; this does not prove a server-side OAuth adapter, account identity, workspace permission, or persistent synchronization.
- Design reads and artifact creation remain limited to the actual connector capabilities. External publishing and sharing remain action-gated.

## Health
- Added as provider ID `health` with domain `restricted_health`.
- Registered for user-directed Health workflows only; deliberately excluded from all general Atlas room grants.
- No Health records were queried for this integration task.
- No identifiable medical records, lab results, medications, clinical notes, wearable records, or raw exports may be copied into GitHub or general rooms.
- Only a purpose-limited, non-identifying derived result may be proposed for a room after separate explicit approval.

## Registry effect
- Provider catalog: 19 registered provider IDs.
- General room grants: 18 eligible providers, excluding Health.
- Health: separate restricted lane; no room-wide inherited access.
- This changes the feature-branch registry contract only. It does not connect accounts, add OAuth scopes, configure webhooks, or activate adapters.
