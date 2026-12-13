# RUN093 Integrated Plan

## Objective
Provide a bounded research workflow: collect traceable source records, validate provenance, compare evidence internally, synthesize across six research rooms, and publish review artifacts. The system must distinguish proposed architecture, verified integration, and executed work.

## Repository scope
Initial implementation target: `EkaDo-Ekasit/ekadonis-api` only. This PR does not claim account-wide coverage across every repository or GitHub Discussion. The six rooms below are logical research domains; room-specific repository write permissions remain disabled until each room's path and owner are confirmed.

## Six research rooms
1. Genome & Epigenome
2. Mitochondrial Peptide Atlas
3. Energy & Ion Homeostasis
4. Organelle & Vesicle Network
5. Organ–Signal Network
6. Cell Time & Aging

## Pipeline
1. Capture a source reference and retrieval timestamp.
2. Store evidence metadata with source URL, author/publisher, publication date, evidence class, limitations and content digest when bytes are actually available.
3. Validate required fields and mark missing/uncertain items HOLD.
4. Compare claims across rooms; preserve disagreement and null findings.
5. Draft synthesis with claim-to-source traceability.
6. Human review before any publication or external write.

## Runtime and bridge
The included Python service is a local, authenticated append-only intake endpoint. It is not a general-purpose agent, browser crawler, remote command runner, or provider connector. Provider adapters are intentionally disabled. A future adapter must be separately implemented with least-privilege credentials, explicit user consent, rate limits, timeouts, redaction, audit logs and a live health check.

## RUN087 simulation
The cancer-cell propagation extract is represented only as a synthetic count/grid exercise. It must not be interpreted as tumor biology, a clinical forecast, or an experimental protocol. Maximum population and generation limits are enforced; STOP_ON_LIMIT is true.

## Existing work reuse
Coordinate with open PRs #124 (runtime contract), #130 (portable room capsules), #132 (plugin bridge), #135/#137 (MDP/SHLP research), #141 (six-room exchange), and #142 (master manifest). This PR does not merge, supersede, or assert that those PRs have passed review.

## Rollout gates
- Gate A: review this code and schema.
- Gate B: exact-head CI and security review.
- Gate C: merge only by repository maintainer decision.
- Gate D: configure one provider at a time and verify health check.
- Gate E: add additional repositories/rooms only after inventory, path mapping and per-repository authorization.

## Non-goals
No private ChatGPT account access; no contact with Woranuch Bhirombhakdi's private account; no unattended account-wide fan-out; no disruption or excessive traffic; no financial trades, bookings, purchases, email sends or calendar changes; no health-record ingestion.
