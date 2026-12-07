<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.560878+07:00; TIMEZONE=Asia/Bangkok -->
# BDMS / N Health / Cardiac Signal Public-Source Map
DATE=2026-12-07
ROOT=1co-TGPSC-Hold
PROJECT=NEBULA N-001
MODULE=INSPECTOR / HEART REAL-WORLD EVIDENCE
MODE=PUBLIC_SOURCE_RESEARCH_ONLY
VERSION=NO_VERSION
POLICY=ADD_MORE_NEVER_ERASE

## 1. Source family map
BDMS is registered as a multi-division healthcare network, not a single data source.
Public BDMS materials describe six hospital groups and supporting healthcare businesses including medical laboratories.
N Health / National Healthcare Systems is identified in BDMS materials as a medical laboratory services provider.
BDMS public materials also describe a Health Research Center and a research-and-innovation policy.

User-provided operational lead (not independently verified):
- BDMS headquarters at Soi Soonvijai.
- N Health laboratory location described by user as the dental building, floor 5.
- User reports that LIS reports are updated daily.
These details are preserved as USER_PROVIDED_OPERATIONAL_CONTEXT only. They are not proof of public availability, authorization, or permission to access any LIS.

## 2. Important distinction: ECG waveform vs LIS
LIS (Laboratory Information System) primarily records laboratory orders, specimens, test results, quality-control and reporting workflows. A routine LIS result such as troponin, CK-MB, BNP or NT-proBNP is a laboratory biomarker result; it is not itself a continuous electrical recording of the heartbeat.

For real recorded cardiac electrical activity, identify source modalities separately:
- 12-lead diagnostic ECG: sampled waveform and machine measurements.
- Holter / ambulatory ECG: continuous or prolonged beat-level waveform.
- Telemetry / bedside monitor: continuous ECG and associated vital-sign waveform, where available.
- Cardiac event monitor: event-triggered rhythm waveform.
- Echocardiography: ultrasound images and derived measurements; not ECG waveform, although ECG may be used for timing.
- LIS cardiac biomarkers: biochemical evidence related to cardiac injury or function, not electrical rhythm waveform.

Do not conflate heart rate values, ECG waveforms, cardiac biomarkers, and echocardiography.

## 3. BDMS / N Health public-source evidence
A. BDMS public policy on research and development of technology and innovation:
- Company policy document dated March 2025 describes BDMS Health Research Center (BHRC), research support for BDMS personnel, dissemination of research findings, external research collaboration, and ethical / international research standards.
- Source: https://www.bangkokhealth.com/wp-content/uploads/2025/03/009-%E0%B8%84%E0%B8%B3%E0%B8%AA%E0%B8%B1%E0%B9%88%E0%B8%87%E0%B8%81%E0%B8%A3%E0%B8%A3%E0%B8%A1%E0%B8%81%E0%B8%B2%E0%B8%A3%E0%B8%9C%E0%B8%B9%E0%B9%89%E0%B8%AD%E0%B8%B3%E0%B8%99%E0%B8%A7%E0%B8%A2%E0%B8%81%E0%B8%B2%E0%B8%A3%E0%B9%83%E0%B8%AB%E0%B8%8D%E0%B9%88-%E0%B9%80%E0%B8%A3%E0%B8%B7%E0%B9%88%E0%B8%AD%E0%B8%87-%E0%B8%99%E0%B9%82%E0%B8%A2%E0%B8%9A%E0%B8%B2%E0%B8%A2.pdf

B. BDMS public research data repository consent form:
- Public form describes prospective and retrospective collection/use of patient personal and health information for a research data repository, with informed-consent provisions and prior study approval requirements.
- This is evidence that formal research-governance routes exist; it is not permission for this project to access records or repository contents.
- Source: https://www.bangkokhealth.com/wp-content/uploads/2026/03/fm-03-bdms-007-en-rev01-bdms-patient-customer-infomation-and-broad-consent-1.pdf

C. N Health public quality/accreditation information:
- N Health publishes a public certificates/accreditation page. Each certificate must be checked for exact scope, issuing body, validity period and current status before any quality claim is made.
- Source: https://nhealth-asia.com/th/s/certificates

D. BDMS investor publications:
- Public annual reports, 56-1 One Reports, sustainability reports, BDMS Health Research Center annual reports and publications are listed on the BDMS investor website.
- Sources:
  https://investor.bdms.co.th/en/publications/annual-report
  https://investor.bdms.co.th/en/downloads/one-report

E. BDMS public materials identify N Health as a medical laboratory business within the wider healthcare ecosystem:
- Source: https://bdms.listedcompany.com/misc/PRESN/20250609-bdms-investor-presentation-1q2025.pdf

## 4. Public cardiac waveform datasets — immediate research route
A. MIT-BIH Arrhythmia Database (PhysioNet):
- 48 approximately half-hour, two-channel ambulatory ECG recordings from 47 subjects.
- Expert-reviewed beat annotations; open access under the listed license.
- Source: https://physionet.org/content/mitdb/1.0.0/
- DOI: 10.13026/C2F305

B. MIMIC-IV-ECG:
- Diagnostic ECG waveform collection with associated machine measurements and linkage metadata.
- PhysioNet states that v1.0 is open access under its license and deidentified; read the data-use and license terms before reuse.
- Source: https://physionet.org/content/mimic-iv-ecg/1.0/

C. PhysioNet access policy:
- Dataset access classes include Open, Restricted and Credentialed. Check each dataset's individual access policy and license; do not assume every PhysioNet resource is open.
- Source: https://physionet.org/about/database/

## 5. Evidence and privacy gates
- Public report != permission to access source LIS.
- Daily LIS update (user-reported) != public dataset availability.
- No credentials, hospital accounts, LIS logins, internal dashboards, or patient-level data are requested or used.
- Do not copy, export, scrape, or upload patient identifiers, dates of birth, contact details, accession numbers, medical record numbers, free-text reports, or identifiable waveforms.
- Only use a dataset if its public license explicitly permits the intended use, or the data owner has provided written authorization and the required ethics / consent / DPO approvals.
- For aggregate public reporting, preserve only published aggregate values and source citations; check small-cell disclosure risk.
- For a BDMS/N Health research collaboration, use the formal research office / PI / IRB-EC / DPO / data-controller pathway. Ask for an approved de-identified dataset or aggregate report with a documented data dictionary and permitted-use statement.
- No direct access to BDMS/N Health LIS has been performed or claimed.

## 6. Suggested research architecture
HEART_SIGNAL:
  ECG_WAVEFORM:
    - 12_LEAD_ECG
    - HOLTER
    - TELEMETRY
    - EVENT_MONITOR
  CARDIAC_BIOMARKERS:
    - TROPONIN
    - CK_MB
    - BNP
    - NT_PROBNP
  CARDIAC_IMAGING:
    - ECHOCARDIOGRAPHY
  LAB_SYSTEM:
    - LIS_PUBLIC_AGGREGATE_REPORTS_ONLY
Each modality remains a separate evidence table with source, time basis, units, sampling rate (if waveform), device/protocol, annotations, population, missingness, QC, access terms and limitations.

## 7. Status
BDMS_SOURCE_FAMILY=REGISTERED
N_HEALTH_PUBLIC_SOURCE=FOUND
BDMS_RESEARCH_POLICY=PUBLIC_SOURCE_FOUND
BDMS_RESEARCH_CONSENT_FORM=PUBLIC_SOURCE_FOUND
PUBLIC_ECG_DATASETS=FOUND
MIT_BIH_ACCESS=OPEN_LICENSE_CHECK_REQUIRED
MIMIC_IV_ECG_ACCESS=OPEN_LICENSE_CHECK_REQUIRED
BDMS_LIS_ACCESS=NOT_REQUESTED_NOT_PERFORMED
N_HEALTH_LIS_ACCESS=NOT_REQUESTED_NOT_PERFORMED
USER_REPORTED_DAILY_LIS_REPORTS=UNVERIFIED
PATIENT_LEVEL_DATA_INGESTION=PROHIBITED_WITHOUT_FORMAL_AUTHORIZATION
NEXT_STEP=PUBLIC_REPORT_AND_DATASET_ANALYSIS_ONLY

END BDMS / N HEALTH / HEART SIGNAL SOURCE MAP.
