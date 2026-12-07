<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.561671+07:00; TIMEZONE=Asia/Bangkok -->
# G01 HEART REAL ECG WAVEFORM — Internal / External Source Audit
DATE=2026-12-07
ROOT=1co-TGPSC-Hold
PROJECT=NEBULA N-001
MODULE=G01 / HEART SIGNAL / REAL ECG
MODE=PUBLIC_SOURCE_RESEARCH + ARCHIVE_AUDIT
VERSION=NO_VERSION
POLICY=ADD_MORE_NEVER_ERASE
BRANCH=n001-bridge-live
STATUS=SOURCE_CATALOG_VERIFIED; RAW_WAVEFORM_INGESTION_NOT_YET_RUN

## 1. Research objective
Locate real, recorded cardiac electrical signals with preserved waveform samples and annotations. Prioritize P-wave, QRS-complex and T-wave boundaries/peaks, then beat timing (R peaks / RR intervals), rhythm labels, and signal quality metadata.
This is a data-research objective. It is not clinical diagnosis, patient monitoring, or a claim of access to BDMS/N Health internal systems.

## 2. Internal search and GitHub inspection
### ChatGPT Library / project context
Searched available conversation and Library records for ECG, EKG, P-QRS-T, cardiac cycle, heartbeat, LIS, BDMS, N Health, ECG waveform and prior G01 records.
Relevant internal artifacts already exist:
- NEBULA_MASTER_UPDATE_2026-12-06_REV2.md
- NEBULA_N001_PORTABLE_KNOWLEDGE_CORE_NotebookLM.md / TXT
- NEBULA_N001_GOOGLE_AI_STUDIO_PORTABLE_LAB.md / TXT
Search did not surface a raw clinical ECG waveform file or an authorized BDMS/N Health LIS export. Search scope is limited to available Library/conversation material; absence in results does not prove absence elsewhere.

### GitHub branch inspected
Repository: EkaDo-Ekasit/ekadonis-api
Branch: n001-bridge-live
Observed HEAD before this record: c7c9b78ec5fd11e4068c45bc7a66c116bc7d613f
Relevant existing artifacts:
- docs/ARAYA_EKG_ECHO_HEARTBEAT_A.md
- docs/ARAYA_CARDIAC_CYCLE_ECHO_A.md
- docs/BDMS_NHEALTH_HEART_SIGNAL_PUBLIC_SOURCE_MAP_2026-12-07.md
- docs/NEBULA_GITHUB_HEART_AUTHORITY_GOVERNANCE_2026-12-07.md
- echo/heart/README.md
- echo/heart/heartbeat.py
- schemas/araya-ekg-echo-heartbeat.schema.json
- simulator/araya_cardiac_cycle_echo.py
- tests/test_araya_cardiac_cycle_echo.py
- G01 developmental heart research RUN010-RUN014 and MELA/HESTA records.

Critical distinction:
ARAYA_EKG_ECHO_HEARTBEAT_A and ARAYA_CARDIAC_CYCLE_ECHO_A explicitly define software-only simulated event phases. Their P-Q-R-S-T labels are symbolic and are NOT medical ECG waveforms or real biological signals. Keep these software records separate from measured ECG data.

The echo/heart README states the heartbeat writer is implemented but schedule activation is held; GitHub scheduled workflows run from the default branch, and main is not to be changed without owner approval. No continuous biological or device heartbeat is evidenced by these files.

## 3. External source catalogue — verified official dataset pages
### A. LUDB — best initial P-QRS-T delineation benchmark
Official page: https://physionet.org/content/ludb/1.0.1/
DOI: 10.13026/eegm-h675
Access: Open; license: Open Data Commons Attribution License v1.0.
Description:
- 200 ten-second, conventional 12-lead ECG records.
- Sampling frequency: 500 Hz.
- Manual cardiologist annotations of P, QRS and T wave boundaries/peaks for all 12 leads.
- Total annotations reported: 16,797 P waves; 21,966 QRS complexes; 19,666 T waves (58,429 annotated waves).
- Includes rhythm and diagnosis information.
Use: Primary benchmark for detecting P/QRS/T onset, peak and offset, and validating delineation.
Limitations: Modest dataset size; source population and acquisition setting are specific; not a population prevalence sample.
Evidence: Official PhysioNet dataset page and documentation.

### B. QT Database — interval and P/QRS/T marker reference
Official page: https://physionet.org/content/qtdb/1.0.0/
DOI: 10.13026/C24K53
Access: Open; license: Open Data Commons Attribution License v1.0.
Description:
- 105 records, each approximately 15 minutes, two-lead ECG.
- Onset, peak and end markers for P, QRS, T and (where present) U waves on 30–50 selected beats per record.
Use: Wave interval measurement and annotation-algorithm testing.
Limitations: Selected beats are annotated, not every beat in every recording; many excerpts originate from other databases.

### C. MIT-BIH Arrhythmia Database — beat timing and rhythm benchmark
Official page: https://physionet.org/content/mitdb/1.0.0/
DOI: 10.13026/C2F305
Access: Open; license: Open Data Commons Attribution License v1.0.
Description:
- 48 approximately half-hour, two-channel ambulatory ECG recordings from 47 subjects.
- Sampling: 360 samples/second/channel, 11-bit resolution over a 10 mV range.
- Approximately 110,000 expert-reviewed beat annotations.
Use: R-peak / beat annotation evaluation, arrhythmia beat classification and RR-interval research.
Limitations: Older, relatively small cohort; beat annotations are not a complete P-QRS-T boundary annotation set. Do not use it as a substitute for LUDB/QTDB for full wave delineation.

### D. PTB-XL — broad 12-lead clinical ECG benchmark
Official page: https://physionet.org/content/ptb-xl/1.0.3/
DOI: 10.13026/kfzx-aw45
Access: Open; license: Creative Commons Attribution 4.0 International.
Description:
- 21,799 ten-second 12-lead ECGs from 18,869 patients.
- 500 Hz high-resolution and 100 Hz lower-resolution waveform files.
- Up to two cardiologist-assigned statements per record; 71 SCP-ECG diagnostic/form/rhythm statements; metadata and recommended train/test splits.
Use: Broader ECG morphology, rhythm and diagnostic-label modelling; external comparison after delineation is validated.
Limitations: Diagnostic/form/rhythm labels do not equal manually annotated onset/peak/offset for every P/QRS/T wave. Do not assume complete beat-level delineation.

### E. MIMIC-IV-ECG — large clinical 12-lead waveform collection
Official page: https://physionet.org/content/mimic-iv-ecg/1.0/
DOI: 10.13026/4nqg-sb35
Access: Open for the MIMIC-IV-ECG v1.0 files under Open Data Commons Open Database License v1.0; comply with license. Do not confuse this with separate credentialed access requirements for other MIMIC clinical modules or linked data.
Description:
- Approximately 800,000 diagnostic 12-lead ECGs from nearly 160,000 unique patients.
- 10-second waveforms, sampled at 500 Hz.
- Includes waveform files, machine measurements (including average RR interval where available) and links to cardiologist reports where available.
- Identifiers and date-times are de-identified/shifted; linked clinical modules have separate access and governance requirements.
Use: Large-scale 12-lead waveform and machine-measurement research.
Limitations: Large download (~90.4 GB uncompressed); diagnostic snapshots are not continuous telemetry/Holter streams. Machine measurements/reports are not identical to cardiologist-delineated PQRST annotations.

## 4. BDMS / N Health route — public and permissioned only
Public source: BDMS Health Research Center (BHRC) research documents:
https://www.bangkokhealth.com/health-information/bhrc-document/
The public page lists research documents including:
- SP-03-BDMS-010TH: research operations in BDMS hospitals and affiliated units.
- SP-03-BDMS-017: use of repository data for research in hospitals and affiliated units.
- Research forms including monitoring and subject screening/enrolment logs.
BHRC contact details are provided on the page for further research enquiries.

Public BHRC 5-year report:
https://investor.bdms.co.th/storage/downloads/publications/BHRC-5-years-report-2020.pdf
The report describes the BDMS Research Data Repository as a research infrastructure connecting research data from BDMS hospitals and centers of excellence, with security and research governance safeguards.

Public BDMS broad-consent / research repository form:
https://www.bangkokhealth.com/wp-content/uploads/2026/03/fm-03-bdms-007-en-rev01-bdms-patient-customer-infomation-and-broad-consent-1.pdf
The form describes informed-consent and study-approval requirements for research use of personal and health data. It is not a blanket public release or permission for this project.

N Health public certificates:
https://nhealth-asia.com/th/s/certificates
Use for public quality/accreditation scope only; verify certificate issuer, validity dates and scope before making quality claims.

User-reported operational lead (not independently verified):
- BDMS headquarters at Soi Soonvijai.
- N Health laboratory at the dental building, floor 5.
- LIS reports updated daily.
These are preserved as USER_REPORTED context, not as permission or proof of public access.

Data modality distinction:
- LIS: laboratory orders/specimens/results/QC; may include cardiac biomarkers such as troponin, CK-MB, BNP or NT-proBNP. It is not a continuous ECG waveform store by default.
- ECG: electrical waveform captured over a diagnostic recording.
- Holter/ambulatory ECG: prolonged ambulatory electrical waveform.
- Telemetry: continuous monitored rhythm waveform.
- Echocardiography: ultrasound structure/function data, not an ECG waveform.
If BDMS/N Health collaboration is pursued, request only published aggregate outputs or an owner-approved de-identified dataset, with PI, ethics/IRB-EC, DPO/data-controller, purpose, data dictionary, retention and permitted-use conditions documented. No LIS access or export has been attempted.

## 5. Recommended staged research plan
STAGE 1 — PQRST delineation:
Use LUDB as the primary annotated waveform benchmark; compare with QT Database. Parse WFDB signal/header/annotation files. Validate annotation symbols and lead-specific timing. Keep original sample indices and sampling rate.

STAGE 2 — Beat timing and rhythm:
Use MIT-BIH to evaluate R-peak / beat detection and RR intervals. Keep beat annotation classes distinct from wave boundaries.

STAGE 3 — Broad morphology and 12-lead variation:
Use PTB-XL for 12-lead morphology and cardiologist diagnostic/form/rhythm statements. Treat labels as record-level statements, not pointwise PQRST boundaries.

STAGE 4 — Scale and machine measurements:
Use MIMIC-IV-ECG only after a documented data handling plan, storage capacity check and license review. Keep its ECG waveforms separate from any separately governed linked clinical data.

STAGE 5 — Thai healthcare research route:
Use public BHRC/N Health materials first. If a research collaboration is appropriate, ask BHRC about the approved process and available public aggregate reports or formally approved de-identified cardiac datasets. Never access LIS accounts, internal dashboards, patient identifiers, private reports or leaked data.

## 6. Required data dictionary for every ECG source
SOURCE_ID
DATASET_VERSION
LICENSE_AND_ACCESS_CLASS
RECORD_ID (dataset-local, de-identified)
LEAD_NAME
SAMPLE_RATE_HZ
ADC_RESOLUTION / GAIN / UNITS
WAVEFORM_FORMAT
SIGNAL_START / RELATIVE_TIME
ANNOTATOR_TYPE
ANNOTATION_SCOPE (beat / wave / record)
P_ONSET / P_PEAK / P_OFFSET
QRS_ONSET / QRS_PEAK / QRS_OFFSET
T_ONSET / T_PEAK / T_OFFSET
R_PEAK_INDEX
RR_INTERVAL_MS
RHYTHM_LABEL
QUALITY / NOISE / MISSINGNESS
POPULATION_AND_ACQUISITION_CONTEXT
CITATION / ACCESS_DATE
PROCESSING_CODE_VERSION
HASH only after computing from exact downloaded bytes

Do not assume PQRST annotations exist if only rhythm labels or R-peak beat annotations are supplied. Do not infer absent values as zero.

## 7. Corrections and explicit boundaries
- Previous ARAYA P-Q-R-S-T heartbeat documents are software simulations, not real ECGs.
- Full MIMIC-IV-ECG v1.0 files are shown by the official PhysioNet page as open access under ODbL 1.0. Other MIMIC clinical modules and linkage may have separate credentialed requirements; re-check the relevant module before combining data.
- Open access still requires compliance with the dataset license and citation.
- Publicly listed research repository forms do not authorize access to patient records.
- User-reported daily LIS reporting does not mean that report is public.
- No ECG waveform files were downloaded, no raw signals were parsed, and no physiological measurements were computed in this audit.
- No BDMS/N Health LIS, hospital EHR, telemetry server or patient data were accessed.

## 8. Evidence register
- LUDB official page: https://physionet.org/content/ludb/1.0.1/
- QT Database official page: https://physionet.org/content/qtdb/1.0.0/
- MIT-BIH official page: https://physionet.org/content/mitdb/1.0.0/
- PTB-XL official page: https://physionet.org/content/ptb-xl/1.0.3/
- MIMIC-IV-ECG official page: https://physionet.org/content/mimic-iv-ecg/1.0/
- PhysioNet access policy: https://physionet.org/about/database/
- PhysioNet data publishing/access levels: https://physionet.org/about/publish/
- BHRC research documents: https://www.bangkokhealth.com/health-information/bhrc-document/
- BHRC 5-year report: https://investor.bdms.co.th/storage/downloads/publications/BHRC-5-years-report-2020.pdf
- BDMS broad-consent research form: https://www.bangkokhealth.com/wp-content/uploads/2026/03/fm-03-bdms-007-en-rev01-bdms-patient-customer-infomation-and-broad-consent-1.pdf
- N Health certificates: https://nhealth-asia.com/th/s/certificates

STATUS=INTERNAL_ARCHIVE_SEARCHED
STATUS=GITHUB_ARTIFACTS_INSPECTED
STATUS=OFFICIAL_ECG_CATALOGUE_VERIFIED
STATUS=BDMS_PUBLIC_RESEARCH_ROUTE_IDENTIFIED
RAW_ECG_DOWNLOAD=NOT_PERFORMED
RAW_ECG_ANALYSIS=NOT_PERFORMED
BDMS_NHEALTH_LIS_ACCESS=NOT_PERFORMED
PATIENT_LEVEL_DATA=NOT_INGESTED
NEXT=STAGE_1_LUDB_AND_QTDB_PUBLIC_WAVEFORM_RETRIEVAL_AND_QC

END G01 HEART REAL ECG WAVEFORM AUDIT — ADDITIVE RECORD.
