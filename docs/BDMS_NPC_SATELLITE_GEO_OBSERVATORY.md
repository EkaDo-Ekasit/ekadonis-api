<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.561042+07:00; TIMEZONE=Asia/Bangkok -->
# BDMS-NPC Satellite & Geospatial Observatory

**Root:** 1co-TGPSC-Hold  
**Project:** NEBULA_N-001  
**Module:** BDMS-NPC-SATELLITE-GEO-OBSERVATORY  
**Parent:** BDMS_HEART_NETWORK_OBSERVATORY / N001-BDMS-PHEROMONE-FLOW  
**Version policy:** NO_VERSION  
**Change rule:** ADD_MORE_NEVER_ERASE  
**Mode:** RESEARCH + SIMULATION_ONLY; connectors remain disconnected until separately authorized and verified

## 1. Purpose

Extend the BDMS facility-level heart observatory with two distinct but joinable evidence streams:
- CLINIC_DEMAND: approved, de-identified, aggregated service-demand counts by facility, service category and coarse time bucket.
- GEO_ENVIRONMENT: public geospatial and satellite-derived context such as land cover, built-up area, surface temperature, rainfall/flood extent, air-quality context and transport/accessibility layers.

The system studies relationships and service accessibility at facility or geographic-area level. It does not identify or track patients, physicians, clinic visitors, vehicles or individual movement paths.

## 2. Conceptual pheromone mapping

- Nest / node: a registered hospital facility, heart center or service unit.
- Trail / edge: an explicitly approved aggregate referral or service-flow relationship between facilities, if such a dataset is lawfully supplied.
- Pheromone signal: a computational score derived from validated aggregate demand or public facility changes.
- Reinforcement: repeated independent, validated observations across time buckets.
- Evaporation: decay of model relevance, not deletion of source history.
- Environment: satellite and geospatial context attached to a coarse geographic cell or facility catchment.
- Cycle: day/week/month/season, subject to data granularity and privacy thresholds.

These are computational analogies. No biological pheromone is measured, and no satellite image reveals a person's medical reason for visiting a clinic.

## 3. Research questions

1. Which facility-level cardiac service categories are publicly offered, and where is directory coverage incomplete?
2. How does approved aggregate service demand vary by category and coarse time bucket?
3. How does geographic access to facilities vary with population distribution, built-up areas, roads, terrain, flood exposure and environmental context?
4. Are aggregate demand changes associated with environmental or access indicators? Association is not causation.
5. How robust are the network signals to missing data, stale observations, seasonal effects, source gaps and changes in facility definitions?

## 4. Data planes and permitted grain

### A. Public facility/service plane
- Official hospital/facility pages, service catalogues, public service descriptions and published hours.
- Facility-level source URLs, publication dates and observation timestamps.
- Public directory coverage and confirmed/not-queried/hold status.
- Public physician profile pages may be used only to understand published service expertise when relevant; do not harvest personal schedules, infer current presence, or construct doctor-level patient-flow histories.

### B. Approved aggregate clinic-demand plane
- Facility ID + broad service category + coarse time bucket + aggregate count.
- Minimum aggregation threshold and suppression rule must be supplied/approved by the data controller or data-governance owner before ingestion.
- Small cells, rare diagnoses, free text, exact appointment times, exact visit timestamps and combinations that could re-identify people are rejected or held.
- No patient-level records, identifiers, medical record numbers, contact details, precise home locations or individual trajectories.
- No individual doctor-level counts or clinic rosters unless a separate lawful governance review establishes necessity and safeguards; default grain is facility/service category, not named clinician.

### C. Satellite/geospatial plane
- Use official/open data catalogues and documented product terms.
- Candidate sources include GISTDA Data Cube, GISTDA National Space Data Center (NSDC), GISTDA Open Data, GISTDA Portal/Sphere services, NASA GIBS/Worldview and Landsat/Earthdata products.
- Candidate layers: imagery/basemaps, land use/land cover, built-up/urban extent, elevation/terrain, flood extent, rainfall, surface temperature/heat, vegetation indices and air-quality layers where source metadata supports them.
- Each layer must record provider, product/collection, spatial resolution, temporal resolution, acquisition time, publication time, processing level, CRS, license, access conditions, coverage and known limitations.
- Satellite data provide environmental/geographic context, not actual clinic attendance, patient counts, diagnoses or physician presence.

### D. Network-flow plane
- Aggregate facility-to-facility referrals or transfers only when explicitly authorized and de-identified.
- If no approved edge dataset exists, model no real referral edges; synthetic edges remain SIMULATION_ONLY.

## 5. Spatial design

- Use a documented standard grid (for example H3 or an approved administrative-area grid) for environmental context.
- Keep facility coordinates in a restricted or appropriately governed facility registry; public repository outputs should use facility IDs and coarse catchments where possible.
- Never spatially join patient-level coordinates or device traces to clinic demand.
- Choose spatial cell size based on source resolution, governance approval and re-identification risk; do not select an overly fine cell merely because the imagery supports it.
- Use explicit CRS and transformation metadata. Preserve source geometry references and processing lineage.
- Separate raster pixels, administrative areas, facility points and catchment polygons; do not treat them as interchangeable units.

## 6. Temporal design

- Preserve source_acquired_at, source_published_at, observed_at, captured_at, received_at and reconciled_at separately.
- Demand time buckets should be coarse enough to meet the approved aggregation threshold; default research grain is week or month, not exact visit time.
- Satellite acquisition time and publication/availability time are different. Record both when available.
- Do not forward-fill cloud-obscured or missing imagery as if it were an observation.
- Mark stale, missing, cloud-covered, partial-coverage and delayed products explicitly.

## 7. Offline / online operation

OFFLINE_CAPTURE: preserve allowed public metadata, approved aggregate datasets and licensed geospatial metadata in a durable append-only local queue. Cache only data whose license/terms allow local retention.

RECONNECT_CHECK: verify provider identity, license, API permission, data terms, source availability, timestamps, CRS and last successful cursor.

BACKFILL: fetch deltas only when provider supports reliable change tracking. Otherwise perform bounded snapshots and record incomplete history/coverage.

RECONCILE: validate schema, normalize units/CRS/time, deduplicate idempotently, compare source versions and preserve original lineage.

COMMIT_OR_HOLD: append validated permitted observations; HOLD conflicts, restricted imagery, unclear license, fine-grained health data, small cells, missing provenance or unsupported inferences.

Current status: this workflow is specified, not deployed as an always-on connector. No BDMS EHR/EMR/EPMS, clinic booking, patient system, GISTDA authenticated API or NASA authenticated data pipeline is claimed connected.

## 8. Model layer

Illustrative simulation only:

`S_e(t) = rho * S_e(t-1) + alpha * D_e(t)`

where S_e is modeled signal strength, rho is decay retention, and D_e is a validated aggregate demand indicator or synthetic input. Geo-environment covariates may be evaluated separately in statistical models. Avoid combining incomparable units into one score without normalization, validation and sensitivity analysis.

Potential outputs: facility service coverage, aggregate demand trends, access-distance bands, area-level environmental exposure, network centrality (only where real approved edges exist), freshness, missingness and uncertainty intervals where statistically justified.

Do not label the score as a medical risk score, diagnosis, patient count, live occupancy, or clinical recommendation.

## 9. Evidence, privacy and governance

- Thailand PDPA treats health data as sensitive personal data; any processing of health data requires a documented lawful basis and safeguards. This research archive defaults to no patient-level health data.
- Publicly available information is not automatically unrestricted for every reuse; confirm source terms, licenses, purpose compatibility and data-controller permission.
- Before receiving any hospital-supplied aggregate dataset, require written authorization, data dictionary, aggregation/suppression method, minimum cell threshold, retention rule, permitted purposes, controller/processor roles and incident contact.
- De-identification is not assumed merely because names are removed; assess re-identification risk from rare categories, small counts, time and location combinations.
- No individual patient or clinician tracking, no face recognition, no device tracking, no inference of visits from satellite imagery, no scraping of private schedules or member-only bookings.
- Use SOURCE_VERIFIED, GITHUB_OBSERVED, USER_REPORTED, SIMULATION_ONLY, PENDING, NOT_QUERIED, NOT_AVAILABLE or HOLD as appropriate.
- Preserve original source and lineage. ADD_MORE_NEVER_ERASE. UNKNOWN_SOURCE = HOLD.

## 10. External source catalogue

1. GISTDA Data Cube / ODC STAC: https://datacube.gistda.or.th/ — geospatial data discovery and analysis platform.
2. GISTDA National Space Data Center: https://nsdc.gistda.or.th/ — Thai space-data and satellite imagery access platform; services and access terms vary.
3. GISTDA Open Data: https://opendata.gistda.or.th/en/ — public geospatial dataset catalogue.
4. GISTDA Portal: https://gistdaportal.gistda.or.th/ — map layers and geospatial services including satellite, land use, flood and transport layers.
5. GISTDA AWAGAD: https://awagad.gistda.or.th/ — satellite imagery ordering/download service; access and pricing/terms must be checked per product.
6. NASA GIBS / Open APIs: https://api.nasa.gov/ — imagery services and global visualization products.
7. NASA Landsat data overview: https://science.nasa.gov/mission/landsat/data-overview/ — public Landsat archive and access pathways.
8. NASA Harmonized Landsat Sentinel-2 access: https://hls.gsfc.nasa.gov/data-access-and-tools/ — HLS products, Earthdata access and product latency/limitations.
9. WHO GIS and Geolocated Health Facilities Data: https://www.who.int/data/GIS — geospatial health facility access and population context.
10. Thailand PDPA (Ministry of Digital Economy and Society): https://mdes.go.th/law/detail/3577-Personal-Data-Protection-Act-B-E2562-2019- — legal text; section 26 covers sensitive personal data including health data.

## 11. Internal repository dependencies

- `docs/BDMS_HEART_NETWORK_OBSERVATORY.md`
- `research/bdms/heart_centers.json`
- `docs/BDMS_HEART_NETWORK_NPC_PHEROMONE_RESEARCH.md`
- `research/bdms/pheromone_flow.schema.json`
- `npc/rooms/bdms-pheromone-network-room.json`
- `docs/BDMS_HEART_NPC_OFFLINE_ONLINE_RECONCILIATION.md`
- `simulator/npc_pheromone_simulator.py` and `simulator/npc_versionless_engine.py` (offline-only components)

## 12. Current state and next gates

- Internal BDMS Heart Observatory and NPC pheromone artifacts: GITHUB_OBSERVED on `n001-bridge-live`.
- External GISTDA, NASA, WHO and Thai PDPA source entry points: SOURCE_VERIFIED as public source pages; individual product licenses, exact datasets, API endpoints and update SLAs require per-product verification.
- Clinic-demand counts: NOT_PROVIDED; no real patient-volume estimate is inferred.
- Satellite imagery/data connectors: NOT_CONNECTED; catalogues are identified, not ingested.
- Geospatial processing pipeline: NOT_IMPLEMENTED.
- Cross-facility real referral edges: NOT_PROVIDED / HOLD.
- Offline/online sync runtime: SPECIFIED, NOT_IMPLEMENTED.

Next gates: (1) build facility/service catalogue coverage; (2) select exact GISTDA/NASA layers and verify product terms; (3) obtain written authorization for aggregate clinic-demand data; (4) approve spatial/time aggregation and suppression; (5) create synthetic fixtures; (6) validate GIS transforms and model sensitivity; (7) only then enable separately authorized connectors.

## 13. Governing sequence

`SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD`

END::BDMS_NPC_SATELLITE_GEO_OBSERVATORY