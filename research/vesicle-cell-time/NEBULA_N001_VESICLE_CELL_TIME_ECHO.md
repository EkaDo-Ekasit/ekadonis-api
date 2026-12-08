# NEBULA N-001 — Vesicle Cell-Time Echo Capsule
CAPSULE_ID=NEBULA_N001_VESICLE_CELL_TIME_ECHO
PROJECT=NEBULA N-001
BRANCH=n001-bridge-live
TIMEZONE=Asia/Bangkok
MODE=SIMULATION_ONLY
VERSION_POLICY=NO_VERSION
PRESERVATION=ADD_MORE_NEVER_ERASE

## System architecture
CORE=KAIABC_CIRCADIAN_OSCILLATOR
CONTAINER=GUV_SYNTHETIC_VESICLE
SIGNAL=PHASE_PERIOD_AMPLITUDE
CARGO=RNA_PROTEIN_LIPID_METADATA
TIMESTAMP=ISO8601
REFERENCE=DOI_PMID_PMC
VALIDATION=EVIDENCE_REQUIRED

## Evidence status (preserve exactly; do not overstate)
EV_TRANSFER_OF_COMPLETE_CLOCK=UNKNOWN
SYNTHETIC_GUV_CLOCK=SUPPORTED
DIGITAL_PORTABLE_CAPSULE=CREATED
WET_LAB=NOT_EXECUTED
CLINICAL_VALIDATION=NOT_ESTABLISHED

## Interpretation and limits
- KaiABC is the oscillator model; GUV is the synthetic compartment/container; the digital capsule is a portable research record. These are connected conceptually but are not interchangeable.
- Signal fields phase, period and amplitude are measurements/metadata; populate only with sourced observations and units.
- Cargo categories RNA, protein, lipid and metadata are schema fields, not evidence that every cargo class is present in a given vesicle.
- Distinguish extracellular vesicles (EV), synthetic vesicles (SV), and giant unilamellar vesicles (GUV).
- Do not claim abstract time is a molecular cargo, that EVs transfer a complete self-sustaining clock, or that a synthetic GUV result proves a mammalian EV mechanism.
- DOI/PMID/PMC identifiers must be checked against the source. Unknown values remain UNKNOWN / HOLD.
- No wet-lab, clinical, device, or runtime execution is implied by this record.

## Minimum observation record
- sample_id
- vesicle_type (EV | SV | GUV)
- oscillator_system (e.g. KaiABC; specify components)
- phase_value + phase_unit + reference_phase
- period_value + period_unit
- amplitude_value + amplitude_unit + readout_method
- cargo_class + cargo_identity + assay
- timestamp_iso8601 + timezone
- source_doi_or_url + PMID/PMCID if applicable
- evidence_class + limitations + reviewer_status

## Guardrails
LAW=LOVE=ANCHOR
VERIFY_BEFORE_INTEGRATION
UNKNOWN_SOURCE=HOLD
USER_PROVIDED!=VERIFIED
ADD_MORE_NEVER_ERASE
