# N001 National Water Resources System — ONWR / สทนช.

- Record: N001-ONWR-WATER-001
- Parent: NEBULA N-001 / 1co-TGPSC-Hold
- Canon: NO_VERSION
- Mode: SIMULATION_ONLY / PUBLIC_WATER_INFORMATION_RESEARCH
- State: DESIGN_REFERENCE_ONLY
- Acronym note: user typed "สนทช."; this record provisionally interprets it as "สทนช." = สำนักงานทรัพยากรน้ำแห่งชาติ (Office of the National Water Resources, ONWR). Confirm if a different agency was intended.
- Governance: ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; UNKNOWN_SOURCE=HOLD.

## Purpose and institutional boundary

A neutral, source-linked public-information and analysis architecture for Thailand's Office of the National Water Resources (สทนช./ONWR). It is an independent NEBULA research reference, not an official ONWR system, not an ONWR-operated service, and has no agency authorization, privileged access, endorsement or operational control.

Official materials describe national water-resource integration, policy and master planning, basin coordination, water-information systems, and monitoring/early-warning support. The architecture below separates source observations, analysis, forecasts, decisions and verified outcomes.

## Functional rooms

1. NATIONAL_WATER_SITUATION — rainfall, river levels, reservoir status, flood/drought conditions, water quality, salinity, storms and wave forecasts.
2. BASIN_AND_SUBBASIN_ATLAS — basin boundaries, basin plans, upstream/midstream/downstream context, stakeholders and source lineage.
3. FLOOD_AND_FLASH_FLOOD — observed water levels, forecast horizons, exposure and official warning references; no independent public alert issuance.
4. DROUGHT_AND_WATER_SECURITY — rainfall deficits, storage, demand/supply context, seasonal outlook and drought plans.
5. RESERVOIR_AND_ALLOCATION — storage, inflow/outflow, release notices and allocation plans; never recommend or issue dam-gate operations.
6. WATER_QUALITY_AND_ECOSYSTEM — official monitoring observations, pollution events, salinity and ecosystem restoration references.
7. THAI_WATER_PLAN_AND_PROJECTS — project proposals, planning status, budget year, approval state, implementation progress and outcome evidence.
8. WATER_USER_ORGANIZATIONS — public registration rules, aggregate counts and public notices only; no identity numbers or private applicant records.
9. CLIMATE_WEATHER_AND_COASTAL — meteorological provenance, storm tracks, coastal wave forecasts and model horizon.
10. GOVERNANCE_LEGAL_AND_PARTICIPATION — Water Resources Act, national/basin committees, public consultation, legal references and audit trail.

## Evidence and data model

Every observation must preserve: source_id, publisher, source URL, dataset/product name, location/basin/station identifier when public, observation time, publication time, retrieval time with timezone, unit, value, quality flag, model/forecast horizon if applicable, license/access terms, evidence state and reviewer note.

Evidence states:
- SOURCE_VERIFIED: source is an identified official publisher and the exact record is directly available.
- CORROBORATED: independently supported by other reliable sources.
- USER_REPORTED: supplied by user, not independently verified.
- MODEL_OUTPUT: forecast/model estimate, not an observation.
- DISPUTED: reliable sources conflict.
- UNKNOWN_SOURCE / HOLD: provenance, timestamp, unit or meaning is unclear.
- SUPERSEDED: a newer record exists; preserve previous record and lineage.

Never conflate observation with forecast, forecast with warning, warning with decision, project approval with funding, funding with completion, or completion with independently verified outcome. Missing data is not zero. All time series must retain timezone, station, units, quality flags and missingness.

## Analysis pipeline

DISCOVER → SOURCE_CAPTURE → AUTHENTICITY_AND_LICENSE_CHECK → SCHEMA_NORMALIZATION → UNIT_AND_TIME_VALIDATION → SPATIAL/BASIN_ALIGNMENT → QUALITY_CONTROL → CROSS_SOURCE_COMPARISON → UNCERTAINTY_AND_HORIZON_LABEL → HUMAN_REVIEW → PUBLISH_REFERENCE → CHANGE_MONITOR → ARCHIVE_LINEAGE.

Synthetic fixtures must be explicitly labeled SYNTHETIC and never mixed into operational observations. No fabricated sensor readings, forecast values, basin status, risk classifications or project progress.

## Safety and decision boundaries

- No control of dams, gates, pumps, canals, water treatment, irrigation or other physical infrastructure.
- No autonomous warning, emergency dispatch, evacuation instruction, public risk classification or official statement.
- Display official warnings only with source, issuing authority, issue/expiry time and geographic scope. Link to official channels for action.
- No scraping authenticated portals, bypassing rate limits, or reusing restricted datasets.
- No personal data, national ID, household-level water-use records, private applicant data, credentials or private correspondence.
- No ranking or blame of named communities, officials or agencies from incomplete data.
- All forecasts and model outputs must disclose model, input source, issue time, horizon, uncertainty and limitations.
- Project and budget status must be separately evidenced; no unsupported claim of completion or benefit.

## External official source seed

- ONWR official portal: https://www.onwr.go.th/
- National Thai Water Situation: https://nationalthaiwater.onwr.go.th/main
- Risk Map / disaster monitoring: https://waterrisk.onwr.go.th/sos/overview
- Basin situation infographics: https://nationalthaiwater.onwr.go.th/infographic-basin-situation
- Water User Organization information system: https://twuo.onwr.go.th/
- Official water-user portal public/officer interface: https://twuo.onwr.go.th/officer
- Thai Water Plan procedural guide (official ONWR subdomain): https://onwr4.onwr.go.th/wp-content/uploads/2025/04/TWP-%E0%B8%84%E0%B8%B9%E0%B9%88%E0%B8%A1%E0%B8%B7%E0%B8%AD%E0%B8%81%E0%B8%B2%E0%B8%A3%E0%B8%88%E0%B8%B1%E0%B8%94%E0%B8%97%E0%B8%B3%E0%B9%81%E0%B8%9C%E0%B8%99%E0%B8%9B%E0%B8%8F%E0%B8%B4%E0%B8%9A%E0%B8%B1%E0%B8%95%E0%B8%B4%E0%B8%81%E0%B8%B2%E0%B8%A3%E0%B8%94%E0%B9%89%E0%B8%B2%E0%B8%99%E0%B8%97%E0%B8%A3%E0%B8%B1%E0%B8%9E%E0%B8%A2%E0%B8%B2-2.pdf
- Water Resources Act B.E. 2561 reference and planning roles: https://onwr1.onwr.go.th/wp-content/uploads/2025/03/WORKSHOP-TWP.pdf

## Release gates

All remain HOLD: confirmation of intended acronym, ONWR written authorization, dataset/API permission and license review, data quality validation, privacy/security review, public-warning governance, legal review, human review, retention/audit policy, and deployment approval. This PR contains documentation, schemas and synthetic tests only. No live data pipeline, agency integration, operational warning or account-wide rollout is created.
