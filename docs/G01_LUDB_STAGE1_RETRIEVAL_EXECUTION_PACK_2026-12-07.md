<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.561888+07:00; TIMEZONE=Asia/Bangkok -->
# G01 LUDB Public Waveform Retrieval — Stage 1 Execution Pack
DATE=2026-12-07
ROOT=1co-TGPSC-Hold
PROJECT=NEBULA N-001
MODULE=G01 / HEART SIGNAL / REAL ECG
MODE=PUBLIC_DATA_RESEARCH
VERSION=NO_VERSION
POLICY=ADD_MORE_NEVER_ERASE
BRANCH=n001-bridge-live
STATUS=RETRIEVAL_TOOL_COMMITTED; LOCAL_DATA_RUN_PENDING

## 1. Internal search result
Available ChatGPT conversation and Library scope was searched for LUDB, QTDB, raw ECG, PQRST, annotation and prior G01 heart-signal records.
Found project context and prior source maps, including:
- NEBULA_N001_PORTABLE_KNOWLEDGE_CORE_NotebookLM.md
- NEBULA_N001_GOOGLE_AI_STUDIO_PORTABLE_LAB.md
- existing ARAYA heartbeat and cardiac-cycle simulation specifications
- G01 heart developmental and source-audit notes

No raw LUDB/QTDB ECG waveform files or authorized BDMS/N Health LIS export were returned by this search. This is a scoped search result, not proof that no copies exist elsewhere.

## 2. External source facts — LUDB v1.0.1
Official source: https://physionet.org/content/ludb/1.0.1/
DOI: 10.13026/eegm-h675
License: Open Data Commons Attribution License v1.0
Access policy: Anyone may access the files subject to the license.
Archive size: 13.8 MB ZIP; 23.6 MB uncompressed.
Dataset:
- 200 ten-second ECG records.
- Conventional 12 leads: I, II, III, aVR, aVL, aVF, V1-V6.
- Sampling frequency: 500 samples/second.
- Waveform boundaries and peaks for P, QRS and T were manually annotated by cardiologists independently for all 12 leads.
- Dataset reports 16,797 P waves, 21,966 QRS complexes and 19,666 T waves; total 58,429 annotated waves.
- Includes a RECORDS list, README, ANNOTATORS, LICENSE.txt, SHA256SUMS.txt and ludb.csv.
- The source reports the study had written informed consent and institutional ethics approval.

Interpretation: LUDB is suitable for a first-stage ECG delineation validation benchmark. It is not a population prevalence sample and does not establish diagnostic performance in a new hospital or patient population.

## 3. QTDB complementary source facts
Official source: https://physionet.org/content/qtdb/1.0.0/
DOI: 10.13026/C24K53
License: Open Data Commons Attribution License v1.0
Archive size: approximately 83.1 MB ZIP; 82.9 MB uncompressed.
- 105 two-lead recordings, generally about 15 minutes each.
- Manual P/QRS/T/(U) onset, peak and end annotations for selected beats (30–50 selected beats per record).
- Annotation suffixes distinguish reference beat labels, manual waveform boundaries and automated waveform boundaries.
- Manual annotation families include .man, .qt1, .qt2, .q1c, .q2c; automated waveform boundaries include .pu, .pu0, .pu1.
- Not every record has every annotation family; .q2c/.qt2 are only available for 11 records.
Use: secondary validation for interval measurement and selected-beat boundary testing. Do not assume every beat has manual PQRST boundaries.

## 4. Download and execution limitation in this ChatGPT run
An attempt to download the LUDB ZIP into the current analysis container failed. The web catalogue and exact file list were inspected, but no binary waveform bytes were retrieved into this run.
Therefore:
- RAW_ECG_DOWNLOADED=NO
- RAW_ECG_PARSED=NO
- SAMPLE_COUNTS_COMPUTED=NO
- ANNOTATION_COUNTS_RECOMPUTED=NO
- DATASET_HASH_COMPUTED=NO
Do not report this as a completed dataset analysis.

## 5. Reproducible local inspection tool
Added:
research/ecg/inspect_ludb_public_dataset.py

Purpose:
1. Download the public LUDB 1.0.1 ZIP from the official PhysioNet endpoint.
2. Check ZIP integrity.
3. Verify files against the dataset's published SHA256SUMS.txt where present.
4. Read WFDB records and all 12 lead annotation files using the WFDB Python package.
5. Summarize sampling rate, samples per lead, lead names, annotation file availability, annotation counts and symbol counts.
6. Write a JSON QC report without embedding raw ECG samples or direct identifiers.

Run in a local research environment:
- Install Python 3.10+.
- Install WFDB: pip install wfdb
- Run: python research/ecg/inspect_ludb_public_dataset.py --workdir ecg_public_data --report ludb_qc_report.json
- Review missing files, checksum mismatches, record count, sampling rates, lead names and annotation availability before any downstream analysis.

The tool has not been executed in this ChatGPT run. Its output is not yet available. Review and test it in an authorized local environment before relying on results.

## 6. Data-handling and interpretation safeguards
- Do not commit raw waveform data, source archive, patient-level metadata or report files containing sensitive data to the public GitHub repository.
- Keep source data local in an access-controlled research workspace.
- Store only source metadata, aggregate QC summaries, code and citations in the public repository.
- Preserve native 500 Hz sampling and original sample indices; do not resample before recording baseline metrics.
- Keep each lead's annotations separate; annotation files are lead-specific.
- Distinguish manual cardiologist annotations from automated detections.
- Do not infer missing wave boundaries as zero or treat absence as negative finding.
- No diagnosis, treatment recommendation or patient-level inference is performed by this workflow.
- BDMS/N Health LIS remains outside scope absent formal written authorization and appropriate research governance.

## 7. Next analysis gate
After local tool execution, inspect:
A. All 200 expected records present.
B. Every record header reports expected 12-lead structure and 500 Hz, with exceptions explicitly listed.
C. Every available per-lead annotation file is readable.
D. Published checksum manifest verification results, including missing files.
E. Annotation symbol mapping against the official LUDB README and WFDB conventions.
F. Wave-boundary availability by wave type and lead.
G. Missingness and inconsistent sample indices.

Only after this gate passes should we compute PR/QRS/QT intervals from annotated boundaries. RR/HRV requires a valid sequence of beat/R-peak markers and should not be inferred solely from PQRST boundary files.

## 8. Source citations
- LUDB official catalogue and data description: https://physionet.org/content/ludb/1.0.1/
- LUDB files and checksum manifest: https://physionet.org/content/ludb/1.0.1/data/
- QT Database official catalogue: https://physionet.org/content/qtdb/1.0.0/
- QTDB file and annotation description: https://physionet.org/content/qtdb/1.0.0/doc/
- WFDB Python documentation: https://wfdb.io/software/python.html

INTERNAL_SEARCH=SCOPED_SEARCH_COMPLETE
EXTERNAL_CATALOGUE=SOURCE_VERIFIED
DOWNLOAD=FAILED_IN_CURRENT_RUNTIME
ANALYSIS=NOT_RUN
SCRIPT=COMMITTED_NOT_EXECUTED
BDMS_LIS=NOT_ACCESSED
NEXT=RUN_LOCAL_LUDB_QC_THEN_REVIEW_OUTPUT

END G01 LUDB STAGE 1 EXECUTION PACK.
