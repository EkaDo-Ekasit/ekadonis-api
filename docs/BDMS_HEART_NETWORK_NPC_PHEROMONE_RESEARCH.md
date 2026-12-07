<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.560407+07:00; TIMEZONE=Asia/Bangkok -->
# BDMS Heart Network × NPC Pheromone Flow Research

Root: 1co-TGPSC-Hold
Project: NEBULA_N-001
Module: BDMS_HEART_NETWORK_OBSERVATORY
Submodule: N001-BDMS-PHEROMONE-FLOW
Version policy: NO_VERSION
Mode: RESEARCH + SIMULATION_ONLY
Change rule: ADD_MORE_NEVER_ERASE

## Purpose
Study the BDMS hospital network as a facility-level information and service-flow graph. Use ant-inspired stigmergy as a computational analogy for how observations, service referrals, handoff processes and aggregate capacity signals can form, reinforce, decay and be corrected across network nodes.

This is not a claim that physicians exchange biological pheromones. "Pheromone" is a model variable representing an abstract, non-personal information signal.

## Internal evidence inspected
- `docs/BDMS_HEART_NETWORK_OBSERVATORY.md`: network-wide public-source baseline and its known coverage gaps.
- `research/bdms/heart_centers.json`: facility-level public service registry; it explicitly excludes private staff schedules, patient data, individual movement histories and inferred whereabouts.
- `npc/rooms/bdms-heart-observatory-room.json`: existing BDMS intake, registry, snapshot, change, HOLD and analytics room labels.
- `docs/N001_NEBULA_PHEROMONE_COMMUNICATION_NETWORK_2026-12-07.md`: stigmergy design, local-first routing, TTL, deduplication, evidence gates and offline simulator lineage.
- `simulator/npc_pheromone_simulator.py` and `simulator/npc_versionless_engine.py`: offline deterministic processing only; no live BDMS connection or always-on agent network.

## External evidence
1. BDMS investor network page reports 60 hospitals and 9,360 structured beds as of August 2026, across Bangkok Hospital (32), Samitivej (7), Phyathai (8), Paolo (7), BNH (1), Royal International (2), and Local hospitals (3): https://investor.bdms.co.th/en/general/bdms-network
2. BDMS hospital finder provides public network facility discovery: https://www.bdms.co.th/find-hospital/
3. An ant-inspired stigmergy IoT network describes agents exchanging information indirectly through pheromone-like traces for routing: https://onlinelibrary.wiley.com/doi/10.1155/2017/1328127
4. A 2026 JAMIA study examines interdependent physician EHR work across inpatient shifts using patient-day observations and mixed-effects analysis. It supports handoff-work as a research topic, not staff tracking: https://academic.oup.com/jamia/article/33/3/603/8424287
5. A 2025/2026 open study examines nurses' shift-change handoff experiences and communication quality: https://link.springer.com/article/10.1186/s12912-025-03802-6

## Model
- Node: hospital facility, heart center, or authorized service unit.
- Signal: abstract service-information event, public service update, or approved aggregate handoff metric.
- Flow: aggregate service referral / transfer count between facility nodes within a defined time bucket.
- Pheromone intensity: synthetic model score calculated from verified aggregate signals; never a measured chemical concentration.
- Evaporation: modelled time decay / TTL for operational relevance; source records remain archived.
- Reinforcement: independent, verified aggregate observations, not repeated copies of one source.
- Nest / hub: facility or service node with high graph centrality under a declared metric.
- Cycle: time-bucketed changes in aggregate network flows.

## Allowed data
- Official public facility and department directories.
- Publicly disclosed service descriptions and facility-level operating information.
- Approved, de-identified, aggregated referral / transfer / handoff statistics.
- Synthetic fixtures generated solely for simulation.
- Provenance, source publication time, observation time, evidence and permission status.

## Excluded data
- Patient-identifiable or medical-record data.
- Private or member-only staff rosters and schedules.
- Individual physician location, travel routes, shift-by-shift movements or inferred physical presence.
- Personal contact details or cross-facility individual movement histories.
- Any scraping, access or use that bypasses authorization.

Publicly listed physician names or clinic rosters must not be repurposed to infer where a person is at a given time. A facility's published service availability does not establish an individual clinician's presence.

## Required event fields
`event_id`, `source_ref`, `facility_from`, `facility_to`, `service_type`, `time_bucket`, `aggregate_count`, `aggregation_threshold`, `observed_at`, `source_published_at`, `evidence_status`, `permission_status`, `data_class`, `model_intensity`, `model_decay`, `lineage_ids`.

Do not populate unavailable values by inference. Unknown source, permission or aggregation threshold => HOLD.

## Research questions
1. How complete is public heart-service coverage across the 60-hospital denominator?
2. Which facilities have publicly documented cardiac service categories?
3. When approved aggregate flow data exists, what are the network's degree, weighted degree, betweenness and community structure?
4. How do aggregate handoff volumes and information completeness vary by time bucket?
5. How sensitive are simulated pheromone trails to decay, reinforcement, missing data and incorrect signals?
6. Can explicit supersession and retraction prevent stale trails from persisting?

## Metrics (only when data exists)
- Facility coverage = facilities with verified public cardiac evidence / verified facility roster.
- Edge weight = approved aggregate transfers in a time bucket.
- Degree / weighted degree = number / weighted volume of documented facility connections.
- Betweenness = shortest-path brokerage under a declared graph definition.
- Handoff completeness = complete required aggregate fields / eligible handoff records.
- Synthetic pheromone intensity = model output, with formula and parameters stored alongside each run.

No metric is to be presented as observed if it is based only on synthetic fixtures.

## Simulation formula (proposed, not calibrated)
For edge e and time step t:
I_e(t) = rho * I_e(t-1) + alpha * V_e(t)
where 0 <= rho <= 1 is model retention, alpha >= 0 is a declared reinforcement coefficient, and V_e(t) is a normalized, permission-cleared aggregate signal.
This is a software hypothesis only. Parameters require sensitivity analysis and must not be copied from biological pheromone concentrations.

## Validation and governance
- SOURCE -> PERMISSION -> KNOWLEDGE -> EXCHANGE -> INTEGRITY -> HOLD.
- ADD_MORE_NEVER_ERASE; preserve original snapshots and lineage.
- Deduplicate source/event IDs; repeated mirrors do not count as independent evidence.
- Explicitly supersede or retract incorrect signals; never silently rewrite history.
- LOCAL_FIRST; global propagation requires separate approval.
- No signal payload can authorize an external action.
- Simulation output != biological evidence != clinical evidence.
- Facility-level public data only unless a separate lawful, ethics-approved, data-governed aggregate dataset is supplied.

## Status
- Internal repository artifacts: GITHUB_OBSERVED on `n001-bridge-live`.
- External literature and BDMS public network denominator: SOURCE_VERIFIED for the specific cited pages/articles.
- Facility-level heart registry: partial; 60 is the denominator, not 60 verified heart centers.
- Approved aggregate cross-facility handoff/referral dataset: NOT PROVIDED / HOLD.
- Live BDMS API or authenticated EPMS: NOT CONNECTED.
- Live pheromone network: NOT IMPLEMENTED.
- NPC local simulator: OFFLINE ONLY.
- No individual physician movement or shift tracking is implemented or authorized.

## Next steps
1. Reconcile the official 60-facility roster and mark each facility's cardiac evidence status.
2. Add public facility-level cardiac service observations in parallel, preserving provenance.
3. Seek only authorized, de-identified aggregate referral/handoff datasets with documented governance.
4. Build synthetic graph fixtures and run sensitivity tests for decay, reinforcement, missing edges and stale trails.
5. Add network metrics only after data grain, denominator, time bucket and coverage are validated.
6. Inspect the relevant GitHub Actions run before reporting test or CI success.

END::BDMS_HEART_NETWORK_NPC_RESEARCH
