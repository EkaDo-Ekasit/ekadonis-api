# BDMS network roster and missing-data build — 2026-12-07

**Project:** NEBULA_N-001  
**Root:** 1co-TGPSC-Hold  
**Branch:** n001-bridge-live  
**Policy:** NO_VERSION · ADD_MORE_NEVER_ERASE

## Internal baseline

Read back the existing repository artifacts:
- `research/bdms/heart_centers.json`
- `npc/rooms/bdms-heart-observatory-room.json`
- `research/bdms/README.md`
- `docs/BDMS_HEART_NETWORK_OBSERVATORY.md`
- `research/bdms/satellite_sources.json`
- `npc/rooms/bdms-satellite-geo-observatory-room.json`

The existing heart registry contains a partial set of facility-specific public heart-service records. It did not contain a normalized, full 60-entry portfolio roster, a complete 60-facility cardiac coverage worklist, or a geospatial coordinate-verification queue. Those structures are now created as separate additive artifacts; the earlier registry is preserved.

## External evidence

1. BDMS 3Q26 & 9M26 Analyst Presentation, published 18 Nov 2026, Appendix 1:
   https://bdms.listedcompany.com/misc/PRESN/20261118-bdms-analyst-presentation-3q2026.pdf
   - Numbered hospital portfolio entries 1–60, with ownership and structured beds.
   - Appendix also contains an unnumbered Samitivej International Children's row. It is not silently added to the 60 numbered entries.
   - Group 7 (non-hospital) and Group 8 (wellness) are outside the 60 numbered hospital roster.
2. BDMS Investor Relations Network page:
   https://investor.bdms.co.th/en/general/bdms-network
   - Network summary as of July 2026 reports 60 hospitals and brand totals: Bangkok 32, Samitivej 8, Phyathai 7, Paolo 7, BNH 1, Royal International 2, Local 3.
3. GISTDA Disaster Platform:
   https://disaster.gistda.or.th/landing/services
   - Public-facing service describes satellite downloads, open API services for flood/fire/drought information and a STAC catalogue. Product-level access terms, schemas, update cadence and API permissions still require inspection.
4. GISTDA Data Cube / NSDC / Open Data and NASA Landsat/HLS sources remain catalogued in `satellite_sources.json`; no imagery has been ingested by this commit.

## Reconciliation finding — HOLD

The July 2026 investor page's brand-level totals do not exactly match the group-by-brand count obtained by naïvely classifying the numbered rows in the November appendix. The appendix includes an unnumbered Samitivej International Children's row and lists 8 Phyathai entries, while the July network summary reports 8 Samitivej and 7 Phyathai. Preserve both source statements and HOLD the mapping for reconciliation. Do not edit either source or force the arithmetic to match.

The 60 numbered entries are a reported portfolio roster, not a verified legal-entity hierarchy or proof that each entry represents a distinct clinical site. The reported structured beds and ownership are transcribed as published.

## New artifacts

- `research/bdms/bdms_network_facilities_3q2026.json`: 60-entry numbered portfolio roster, ownership, structured beds, source provenance, heart status and geospatial placeholders.
- `research/bdms/heart_center_coverage_60.json`: 60-facility cardiac-service verification worklist. Existing public heart-service evidence is linked to the prior registry; all other entries remain NOT_ASSESSED, not “no heart service.”
- `research/bdms/facility_geospatial_queue.json`: 60-facility geospatial queue with null coordinates pending verified address/geocode.
- `research/bdms/clinic_demand_synthetic_fixture.jsonl`: synthetic-only test rows, explicitly not real BDMS patient or clinic counts.

## What is created versus what is still unknown

Created locally in GitHub:
- complete numbered portfolio data structure from the issuer appendix;
- per-facility cardiac service verification worklist;
- per-facility coordinate/geospatial enrichment queue;
- synthetic test data for the aggregate-demand schema;
- explicit source discrepancy HOLD.

Still not available as real observations:
- verified exact addresses and coordinates for every entry;
- all 60 heart-center service descriptions;
- clinic attendance counts, diagnosis mix, and time-series demand;
- approved referral/transfer edges;
- satellite scenes and processed area-level environmental covariates.

No missing service is inferred to be absent. No missing clinic counts are invented as actual data. Synthetic fixture values are only for software tests and model prototyping.
