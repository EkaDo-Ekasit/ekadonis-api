# HIPPOCAMPUS — Account-Wide Integration Scope

Date: 2026-12-09
Status: PARTIAL DISCOVERY / CANONICAL DESIGN / NO ACCOUNT-WIDE FANOUT

## Canonical architecture
- Memory architecture: `docs/HIPPOCAMPUS_MEMORY_ARCHITECTURE_V1.md`
- Cross-provider contract: `connectors/hippocampus/CROSS_PROVIDER_CONNECTOR_CONTRACT.md`
- Ingest schema: `schemas/hippocampus-ingest-envelope.schema.json`
- Connector protocol research: `research/hippocampus/HIPPOCAMPUS_CONNECTOR_PROTOCOL_RESEARCH_2026-12-09.md`
- Room routing: `docs/HIPPOCAMPUS_ROOM_ROUTING_2026-12-09.json`
- Current connector refresh: `research/hippocampus/HIPPOCAMPUS_CONNECTOR_CAPABILITY_REFRESH_2026-12-09.json`

## Room routing
M01–M06 have conceptual references to the eight Hippocampus memory spaces. This is a routing map only. It does not write into every repository, activate biological processes, or imply a one-to-one correspondence between hippocampal anatomy and software components.

## Account-wide repository evidence
The private Update-Hub ledger records a reconciled historical inventory of 176 repositories (170 private, 6 public, 0 archived), with 16 initial root-tree inspection records and 160 repositories still requiring review. The current standard owner-affiliation listing returned 100 records and offset 100 returned zero. This connector-view discrepancy remains unresolved; the historical 176-row ledger is preserved rather than overwritten.

A root-tree or README check is not a complete source, dependency, security, workflow or deployment audit. Repository names alone do not establish project purpose or HIPPOCAMPUS applicability.

## Existing canonical pull requests
- [#83 Discovery and synthesis foundation](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/83)
- [#84 DESI research workspace](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/84)
- [#85 Hippocampus memory architecture](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/85)
- [#86 Hippocampus connector contract](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/86)

All four were observed open, draft, unmerged and mergeable at this refresh. CI must be verified against each exact current head before claiming validation.

## Discussion-board observation
The selected Vercel board identity and its `dev` and `general` channels are now readable. Historical NEBULA discussion threads were inspected. Slack search returned six NEBULA status messages and no Hippocampus-specific matches. Search results are not a complete inventory of every discussion.

## Provider boundaries
- Private email, calendar, direct messages, health and personal records remain source-local unless a specific private destination and retention policy are approved.
- Binance market data, flight searches and music libraries are not general memory stores.
- No provider credentials are copied into GitHub Actions.
- No persistent synchronization, webhook subscriptions, scheduled ingestion or account-wide background worker is active.

## Rollout gates
1. Reconcile the 100-versus-176 GitHub inventory discrepancy.
2. Review each repository root tree and identify actual project purpose and room path.
3. Research external standards relevant to that specific repository.
4. Record the gap analysis and applicability decision.
5. Add a scoped, append-only pointer or implementation only where evidence supports it.
6. Run tests and verify CI against the exact commit.
7. Publish a concise status to the matching discussion board.
8. Keep all PRs draft/unmerged until review and explicit merge authorization.

Governance: `ADD_MORE_NEVER_ERASE`; `VERIFY_BEFORE_INTEGRATION`; `USER_PROVIDED != VERIFIED`; `UNKNOWN_SOURCE = HOLD`; `SIMULATION_ONLY`.
