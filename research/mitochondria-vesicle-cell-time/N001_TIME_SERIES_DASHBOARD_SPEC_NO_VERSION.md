# N001 — TIME-SERIES DATA SCHEMA + FOUR-SYSTEM RESPONSE DASHBOARD
Date: 2026-12-09
Mode: SIMULATION_ONLY
Version: NO_VERSION
Branch: n001-bridge-live
Rule: ADD_MORE_NEVER_ERASE

## Parent lineage
- N001_PERTURBATION_RESPONSE_MATRIX_NO_VERSION.md
- N001_PERTURBATION_RESPONSE_MATRIX.json
- N001_ATP_DEMAND_SUPPLY_COUPLING_MATRIX_NO_VERSION.md
- N001_CELLULAR_WORKLOAD_ATP_DEMAND_SYMPHONY_NO_VERSION.md
- N001_COMPLEX_I_IV_ATP_SYNTHASE_TISSUE_RHYTHM_MAP_NO_VERSION.md

## Purpose
Provide one event-based time axis for HEART, BRAIN, KIDNEY and LYMPHATIC arms. Each observation is an immutable event, not an overwritten row. The dashboard renders supplied records only; it does not create observations or infer missing values.

## Shared timeline
BASELINE -> PERTURBATION -> RESPONSE -> WASHOUT_STOP -> RECOVERY

Each event carries event_time (ISO-8601 with offset), recorded_at, timezone, relative_time_seconds and time_origin; study/sample/replicate/condition identifiers; system and resolved cell context; perturbation identity/level/unit/exposure/status; workload proxy; measurement array; environment; viability/cell-identity/data-quality status; provenance and parent record identifiers; cross-review entries.

Never align samples solely by row number. Align by study/condition and a declared time origin. Preserve both event time and recorded time. Do not silently interpolate missing timepoints or normalize unlike units.

## Four-system reciprocal review
There are 12 directed reviews: each system reviews the other three; self-review is not counted. PENDING means no review recorded; APPROVE means timeline/data compatibility accepted within stated limits; REVISE means metadata, timing, units or comparability needs correction; HOLD means source, identity, quality or interpretation is unresolved.

APPROVE is limited to TIMELINE_AND_DATA_COMPATIBILITY_ONLY. It does not validate a biological mechanism, establish causality, certify an assay, or authorize clinical use. A system-level reciprocal gate is complete only when all three incoming reviews are APPROVE and its own outgoing reviews have been submitted. Any HOLD blocks cross-system synthesis; REVISE returns only the affected record for append-only correction. Preserve the original event and add a corrective event linked through parent_record_ids.

## Tissue-specific workload anchors
- HEART: beat rate, Ca2+ transient, force/shortening, relaxation; ATP turnover, ATP/ADP, PCr/ATP, OCR, corrected glycoPER, lactate, mitochondrial Ca2+.
- BRAIN: neuron firing/synaptic output/vesicle cycling and astrocyte K+ clearance or glutamate uptake; keep neuron and astrocyte measurements cell-resolved.
- KIDNEY: segment-specific Na+ transport and Na+/K+-ATPase workload; retain nephron segment identity, oxygen gradient and transport context.
- LYMPHATIC: LEC migration speed/persistence/directionality/protrusion/adhesion; separate migration from proliferation and retain LEC identity.

## Interpretation guardrails
- ATP concentration/pool is not ATP turnover or flux.
- OCR is not ATP synthesis rate by itself.
- ECAR is not glycolysis-specific; prefer corrected PER/glycoPER and orthogonal lactate/glucose flux or isotope-tracing evidence.
- ADP-stimulated respiration in permeabilized cells/isolated mitochondria is a capacity assay, not automatically intact-cell physiological demand.
- Compare matched cell types, segments, conditions, temperature, oxygen, substrates, normalization and assay methods.
- A single timepoint cannot establish a rhythm or recovery trajectory.
- Missing data remain missing; simulated values remain explicitly SIMULATED.
- No wet-lab experiment or live measurement is represented by this framework.

## Dashboard
Open N001_RESPONSE_DASHBOARD.html locally in a modern browser. Import a JSON array of event records matching N001_TIME_SERIES_DATA_SCHEMA.json. The dashboard shows four synchronized lanes, phase/timepoint filters, record details, and a 4x4 reciprocal review matrix. It starts empty and makes no network requests.

This is a local viewer, not a data collection server or multi-user approval service; reviewer decisions must be written into the source records and committed through an authorized workflow.

## State
DESIGN_ARTIFACT_ONLY; NO EXPERIMENT; NO MEASURED DATA; NO CLINICAL VALIDATION. Six Atlas room files are not modified by this addition.
