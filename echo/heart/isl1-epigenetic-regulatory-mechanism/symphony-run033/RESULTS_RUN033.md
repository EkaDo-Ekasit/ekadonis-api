# RUN033 execution status receipt

Status: INCOMPLETE / DOWNLOAD_TRANSPORT_FAILURE
Observed date: 2026-12-08
Repository: `EkaDo-Ekasit/ekadonis-api`
Branch: `n001-bridge-live`

## Observed evidence
- Workflow run #1: `47948043764`
- Run URL: https://github.com/EkaDo-Ekasit/ekadonis-api/actions/runs/47948043764
- Failed job: `Process chip_rep1`, job ID `147078561432`
- Failed step: download FASTQ, verify ENA MD5/bytes, align and call peaks
- Failure: curl exit 56, OpenSSL SSL_read unexpected EOF while downloading
  `SRR8558630.fastq.gz` from ENA.
- The failure happened before FASTQ integrity checks could be completed.
- No artifact was uploaded for this job.
- Other jobs were queued or starting; no four-replicate completion evidence.
- Workflow run #8: `47948336448`; no jobs or artifacts visible at check time.

## Interpretation
This is a network transport failure. It is not a checksum mismatch, peak-calling
result, biological finding, or reproduction of Figure 6c. The published
comparison remains unchanged: 14,082 ISL1 ChIP peaks, 26,232 ATAC peaks, 5,860
shared peaks (41.6134%). Raw-read reproduction remains NOT COMPLETED.

## Required next action
Harden downloads with resumable retries, retry on transient TLS/EOF failures,
verify final byte count and ENA MD5, and only then proceed to alignment and peak
calling. Preserve the original failed run and its logs as lineage; do not rewrite
it as success.
