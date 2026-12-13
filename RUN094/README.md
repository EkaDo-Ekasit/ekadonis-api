# RUN094 — NEBULA Distributed Repository Map

- Master: `NS-TC-000001`
- Engine label: `PULSAR`
- Layout: distributed repositories, one master identity
- Change scope: pull requests only; no merge or deployment
- Evidence rule: append-only, preserve originals, no fabricated data

## Repository responsibilities

| Repository | Responsibility |
|---|---|
| `ekadonis-api` | Master index, API contracts, validation tools |
| `Umbilical-Nexus-Control-Plane` | Governance, research routing, safety policy |
| `Cancer` | R05 Organ–Signal Network research workspace (proposed) |
| `Era-Cancer` | R01 Genome & Epigenome research workspace (proposed) |
| `Era-mitrochondial` | R02 mitochondrial peptide and R03 energy/ion research workspaces (proposed) |
| `NS-TC-000001-Unified-Digital-Time-Cell` | R04 organelle/vesicle and R06 cell-time/aging workspaces |
| `Update-Hub` | Connector policy and adapter boundaries |

## Room routing

- **R01 — Genome & Epigenome:** `Era-Cancer/NEBULA/` — proposed routing only; this does not assert that the destination already contains validated research.
- **R02 — Mitochondrial Peptide Atlas:** `Era-mitrochondial/NEBULA/` — proposed routing only; this does not assert that the destination already contains validated research.
- **R03 — Energy & Ion Homeostasis:** `Era-mitrochondial/NEBULA/` — proposed routing only; this does not assert that the destination already contains validated research.
- **R04 — Organelle & Vesicle Network:** `NS-TC-000001-Unified-Digital-Time-Cell/ROOMS/` — proposed routing only; this does not assert that the destination already contains validated research.
- **R05 — Organ–Signal Network:** `Cancer/NEBULA/` — proposed routing only; this does not assert that the destination already contains validated research.
- **R06 — Cell Time & Aging:** `NS-TC-000001-Unified-Digital-Time-Cell/ROOMS/` — proposed routing only; this does not assert that the destination already contains validated research.

## Research workflow

1. Discover public sources or retrieve explicitly authorized internal records.
2. Record source URL, publisher, publication date, retrieval timestamp, access tier, and exact claim supported.
3. Preserve source material and conflicts; do not silently overwrite.
4. Separate observations, hypotheses, simulations, and conclusions.
5. Run validation and tests before opening a PR.
6. Human review is required before merge, deployment, provider writes, or public discussion posts.

## Limits

- RUN087 remains an abstract, deterministic digital simulation, not a biological cancer-cell model.
- No wet-lab procedures, biological release, patient-level inference, or clinical decision support.
- No automatic crawling, account-wide fan-out, or external provider connection is enabled by this map.
- GitHub Issues/PRs are not GitHub Discussions. Discussions require a separately authorized API capability and must not be represented as inspected or posted when unavailable.
- Repository room assignments are proposed routing labels, not evidence of repository contents or collaborator consent.
