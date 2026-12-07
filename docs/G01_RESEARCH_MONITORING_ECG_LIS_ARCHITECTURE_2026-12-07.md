<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.562053+07:00; TIMEZONE=Asia/Bangkok -->
# G01 Research + Monitoring Architecture — ECG and Laboratory Data
DATE=2026-12-07
ROOT=1co-TGPSC-Hold
PROJECT=NEBULA N-001
MODULE=G01 / HEART SIGNAL ATLAS / MONITORING ENGINE
MODE=ARCHITECTURE_RESEARCH
VERSION=NO_VERSION
POLICY=ADD_MORE_NEVER_ERASE
REPOSITORY=EkaDo-Ekasit/ekadonis-api
BRANCH=n001-bridge-live
STATUS=DESIGN_AND_SOURCE_REVIEW; NO_LIVE_FEED_CONNECTED

## 1. Purpose
Design two cooperating but independently governed data paths:
A. RESEARCH_ENGINE: retrospective analysis of licensed/public ECG waveforms and authorized research datasets.
B. MONITORING_ENGINE: time-series ingestion from an explicitly authorized ECG device/gateway and separately authorized LIS/Lab feed.
The two paths may be joined only for an approved research question, with lawful basis, ethics/data-controller approval, pseudonymization, and a documented linkage key held outside this public repository.

This is an architecture specification, not a deployed clinical monitoring service. No BDMS/N Health LIS, EHR, ECG monitor, Holter, telemetry system, or patient feed was accessed or connected.

## 2. Internal evidence inspected
- echo/heart/README.md: heartbeat writer exists; schedule activation held; GitHub scheduled workflows run only from the default branch; project intentionally does not modify main without owner approval. Its pulse is a software workflow event, not a physiological heartbeat or device-online proof.
- research/ecg/inspect_ludb_public_dataset.py and LUDB Stage 1 execution pack: public dataset retrieval/QC tooling committed, but local waveform download/analysis remains pending.
- docs/G01_HEART_REAL_ECG_WAVEFORM_SOURCE_AUDIT_2026-12-07.md: separates measured ECG from ARAYA simulation and records BDMS/N Health access boundaries.
- Internal Library search: no raw ECG waveform file or authorized LIS export was returned within searched conversation/Library scope. This does not prove absence from all storage.

## 3. External standards and evidence
### 3.1 Continuous waveform representation
IHE Patient Care Devices Waveform Content Module (WCM) describes continuous real-time waveform data and fields including waveform type, sampling rate, start/event time, scaling, annotations, status (e.g. lead-off/out-of-range/test mode), filter status, sample count, units, patient identification and clinician notes. It emphasizes structured sample values, not screenshots/PDFs, and uses IEEE 11073 information modelling.
Source: https://www.ihe.net/Technical_Framework/upload/IHE_PCD_Suppl_WCM.pdf

For this project's privacy-minimized public archive, patient identity and clinician notes must not be exported. Keep any subject linkage in a separately controlled system.

### 3.2 Device and metric interoperability
HL7 Point-of-Care Device Implementation Guide describes an IEEE 11073 hierarchy (MDS → VMD → Channel → Metric) and FHIR mappings to Device, DeviceMetric and Observation, including numeric, enumeration and sample-array observations. It supports RESTful and message-bundle exchange patterns.
Source: https://hl7.org/fhir/uv/pocd/1.0.0-202609-ballot3/en/index.html
Status note: ballot implementation guide; validate maturity/version and device vendor conformance before implementation.

### 3.3 Laboratory reporting
HL7 Laboratory Report Implementation Guide describes a FHIR Bundle with Composition, DiagnosticReport, one or more Observation resources and relevant Patient/Specimen resources for laboratory reporting.
Source: https://www.hl7.org/fhir/uv/lab/
A 2024 systematic review of LIS integration identified HL7/FHIR interoperability approaches and persistent challenges including security, data incompatibility, validation and post-implementation changes.
Source: https://www.sciencedirect.com/science/article/pii/S2352914824001229
Thai health information standards material depicts an interoperability layer including HL7 FHIR, IHE and HL7 CDA, with terminology resources including LOINC/SNOMED.
Source: https://infocenter.nationalhealth.or.th/sites/default/files/EhealthAsean.pdf

### 3.4 High-frequency signal storage pattern
A 2026 JMIR methodological paper on high-frequency monitoring data describes separating queryable FHIR metadata/analytical summaries from high-volume raw waveform storage referenced through endpoints. This is a relevant design pattern, not a deployed standard or a clinical validation claim.
Source: https://medinform.jmir.org/2026/1/e94282/
PhysioNet WFDB documentation explains that records combine headers, signal samples and annotations; samples must be interpreted with their matching header and annotations.
Source: https://physionet.org/content/wfdb/10.7.0/doc/

## 4. Proposed architecture
SOURCE ADAPTERS
  - Public research datasets: LUDB, QTDB, MIT-BIH, PTB-XL, MIMIC-IV-ECG under their own access/license terms.
  - Authorized ECG device gateway: diagnostic ECG, Holter, telemetry or wearable feed, only where device owner/controller grants access.
  - Authorized LIS adapter: published aggregate report or approved de-identified/research feed; never scrape or use personal LIS credentials.
        |
        v
INGESTION GATE
  SOURCE -> PERMISSION -> KNOWLEDGE -> EXCHANGE -> INTEGRITY -> HOLD
  - Authenticate device/service identity.
  - Check consent/legal basis, ethics approval and data-controller authorization.
  - Validate schema, units, code system, timestamps, sequence numbers and payload size.
  - Reject or quarantine malformed, stale, duplicated or unauthorized events.
        |
        +-----------------------------+
        |                             |
        v                             v
RESEARCH ENGINE                 MONITORING ENGINE
- Immutable raw dataset         - Time-series event stream
- Dataset version/license       - Latest value + timestamp
- WFDB/header/annotation        - Device/source heartbeat
- Reproducible QC               - Freshness/latency/sequence gap
- Offline analysis              - Signal quality/status
        |                             |
        v                             v
RESEARCH STORE                  TIME-SERIES STORE
Raw waveform remains             Raw high-rate waveform in
in controlled storage;           access-controlled waveform
public GitHub stores code,        storage; metadata index
schema, citations, aggregates.    separated from raw samples.
        |                             |
        +-------------+---------------+
                      v
              G01 HEART SIGNAL ATLAS
              - Historical research views
              - Current feed status (only if live)
              - Trend views and quality flags
              - Source and data lineage
              - Separate research vs operational labels

## 5. Monitoring measures and interpretation
### ECG-derived
- HR: beats/min, with algorithm and averaging window stated.
- RR: milliseconds between detected R peaks; retain source sample indices and sample rate.
- PR: milliseconds from P onset to QRS onset, only where boundaries are valid.
- QRS duration: milliseconds between QRS onset and offset.
- QT: milliseconds from QRS onset to T offset.
- QTc: only when correction formula is specified and source rhythm/beat selection is suitable.
- HRV: name the exact metric (e.g. SDNN or RMSSD), window length, artifact/ectopic-beat policy and minimum valid beat count. HRV is not a generic single value.
- Signal quality: lead-off, clipping, baseline drift, noise and missing samples; do not treat a bad signal as a physiological abnormality.

### Laboratory-derived
- Each analyte is a separate result with local test code, mapped LOINC where validated, specimen type, unit, reference interval, method/platform, collection time, result time, status and lab/source identity.
- Cardiac biomarkers (e.g. troponin, BNP/NT-proBNP, CK-MB) are not ECG measurements and must not be merged into a single "heart score".
- Preserve assay-specific units, reference intervals and method changes. Do not compare values across assays without validated harmonization.
- Results are discrete laboratory events, not continuous streams. Display their collection/result timestamps and reporting delay.

## 6. Event envelope — required metadata
Every event should contain:
- event_id (unique, idempotency key)
- source_id and source_type
- subject_ref (pseudonymous token only in approved private environment; absent in public GitHub)
- device_id / device_model / firmware when applicable
- modality (ECG_WAVEFORM, ECG_METRIC, LAB_RESULT, DEVICE_STATUS)
- observed_at (source measurement time, ISO 8601 with timezone)
- received_at (ingestion time, ISO 8601 UTC)
- sequence_number / record_id
- sampling_rate_hz, channel/lead, units, gain/scaling for waveform samples
- code, value, unit, reference_range and specimen for lab results
- quality/status flags, missingness and processing version
- provenance URI, license/permission class and transformation lineage

Never substitute received_at for observed_at. Preserve source timezone and clock uncertainty where known. Record late arrivals and corrections as new immutable events.

## 7. Freshness, continuity and alerting
Freshness is source-specific and configured from the actual device/feed contract; there is no universal "live" interval.
- Show LAST_OBSERVED_AT and LAST_RECEIVED_AT separately.
- Show data age and expected reporting cadence.
- Mark STALE when source-specific freshness SLA is exceeded.
- Mark GAP when sequence numbers or sample time indicate missing intervals.
- Mark DISCONNECTED only when the transport/device status supports it; absence of a recent event alone is not proof of device failure.
- Distinguish feed health alerts from clinical alarms.
- Clinical alarms, thresholds and escalation must come from validated device/manufacturer/clinical governance and are outside this research prototype.
- Do not infer an arrhythmia, ischemia or diagnosis from an unvalidated research pipeline.

## 8. Research and monitoring separation
- Historical open datasets support algorithm research and reproducible benchmarking, not live monitoring.
- Live device feeds require explicit device/vendor/gateway authorization and a tested interface.
- LIS results require data-controller authorization, purpose limitation, ethics review where applicable, and a documented de-identification/pseudonymization process.
- Cross-link ECG and LIS only under an approved protocol with time alignment and explicit confounder/assay handling.
- Public GitHub stores only schemas, code, documentation, source links and synthetic test fixtures clearly labelled SIMULATION_ONLY. Never store raw ECG, patient-level records, identifiers, access tokens, LIS exports or clinical screenshots.

## 9. Validation gates before any live use
G01-M01: Source and permission documented.
G01-M02: Device/LIS interface specification received from owner.
G01-M03: Schema and terminology mapping reviewed.
G01-M04: Clock synchronization and timestamp semantics tested.
G01-M05: Duplicate, late, out-of-order, missing and corrupted events tested.
G01-M06: Sampling rate, gain, lead identity and units validated against device documentation.
G01-M07: Signal quality checks independently tested.
G01-M08: FHIR/HL7 conformance and security review completed where used.
G01-M09: Privacy, ethics, DPO/data-controller and retention approval completed.
G01-M10: Clinical safety review and validation completed before any clinical workflow.
Until then: RESEARCH_ONLY / PROTOTYPE / NO_LIVE_FEED.

## 10. Current status
PUBLIC_RESEARCH_SOURCE_REVIEW=COMPLETE
INTERNAL_GITHUB_AND_LIBRARY_REVIEW=COMPLETE_WITHIN_SEARCH_SCOPE
ARCHITECTURE_SPEC=PROPOSED
FHIR_DEVICE_MAPPING=RESEARCHED_NOT_IMPLEMENTED
FHIR_LAB_MAPPING=RESEARCHED_NOT_IMPLEMENTED
ECG_DEVICE_CONNECTION=NOT_CONNECTED
LIS_CONNECTION=NOT_CONNECTED
LIVE_NUMBERS=NOT_AVAILABLE
LIVE_ALERTS=NOT_ENABLED
CLINICAL_USE=NOT_AUTHORIZED
PATIENT_DATA=NOT_ACCESSED
NEXT=DEFINE_NONIDENTIFYING_TEST_EVENT_SCHEMA_AND_TEST_WITH_PUBLIC_DATA_ONLY

## 11. Source register
- IHE PCD Waveform Content Module: https://www.ihe.net/Technical_Framework/upload/IHE_PCD_Suppl_WCM.pdf
- HL7 Point-of-Care Device IG (ballot): https://hl7.org/fhir/uv/pocd/1.0.0-202609-ballot3/en/index.html
- HL7 Laboratory Report IG: https://www.hl7.org/fhir/uv/lab/
- Thai eHealth data standards overview: https://infocenter.nationalhealth.or.th/sites/default/files/EhealthAsean.pdf
- LIS integration systematic review (2024): https://www.sciencedirect.com/science/article/pii/S2352914824001229
- High-frequency FHIR monitoring methodology (2026): https://medinform.jmir.org/2026/1/e94282/
- PhysioNet WFDB documentation: https://physionet.org/content/wfdb/10.7.0/doc/

END G01 RESEARCH + MONITORING ARCHITECTURE.
