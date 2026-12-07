# RUN032 results — Gao et al. (2019) Fig. 6c evidence reconciliation

## Execution
- Repository: EkaDo-Ekasit/ekadonis-api
- Branch: n001-bridge-live; no merge to main
- Workflow: ISL1 Gao 2019 reproducibility audit RUN032
- Workflow run #2: 47946936793
- Run URL: https://github.com/EkaDo-Ekasit/ekadonis-api/actions/runs/47946936793
- Artifact ID: 16115548528
- Artifact SHA-256: 6fc261588fdff93345b9a1f231a8d38ee9383ed0143662bfd869dfb4febb14ed
- All 3 reproducibility-gate tests passed; audit artifact uploaded.

## Correct interpretation of the published 42%
Gao et al. (2019), Cell Research 29:486–501, Fig. 6c reports high-confidence replicate-supported mESC-derived CPC peak sets:
- ATAC: 26,232 peaks
- ISL1 ChIP: 14,082 peaks
- Shared: 5,860 peaks
- 5,860 / 14,082 = 41.6134%, rounded to 42%
- TSS ±10 kb: 5,219 / 6,886 = 75.80%, rounded to 76%

The paper's figure caption specifies two replicates per assay and high-confidence peaks found in both replicates. The published methods describe Bowtie2/mm9, Picard 1.136 duplicate removal, MACS14, ENCODE blacklist removal, and Bedtools v2.15 intersect -wa. ISL1 ChIP uses p=1e-8, --nomodel, --shiftsize 80; ATAC uses p=1e-5, --nomodel, --shiftsize 100.

## Reconciliation against RUN031
RUN031 used the deposited series-level tables, not independently regenerated replicate consensus sets:
- GSE126400: 14,165 ChIP intervals.
- GSE81815: 26,429 ATAC intervals.
- 5,904 unique ChIP intervals overlap ATAC = 41.6802%.
- 6,011 is the number of interval pairs, not unique overlapping ChIP peaks.

Differences from the published Fig. 6c benchmark: +83 ChIP intervals, +197 ATAC intervals and +44 unique overlapping ChIP intervals. The percentages happen to be similar, but the interval sets and numerators/denominators differ. Therefore the previous statement that RUN031's 41.7% is close to the paper's 42% is explicitly withdrawn as a reproduction claim. It is only a numerical resemblance.

## Public replicate mapping verified by RUN032
| Assay replicate | GEO sample | SRA experiment | SRA run | Reads | Bases | FASTQ compressed bytes |
|---|---|---|---|---:|---:|---:|
| ISL1 ChIP rep1 | GSM3597784 | SRX5360257 | SRR8558630 | 58,214,583 | 2,910,729,150 | 1,532,018,970 |
| ISL1 ChIP rep2 | GSM3597785 | SRX5360258 | SRR8558631 | 59,297,290 | 2,964,864,500 | 1,706,498,605 |
| ATAC rep1 | GSM2176273 | SRX1797665 | SRR3583295 | 35,072,007 | 2,771,155,505 | 1,778,175,358 |
| ATAC rep2 | GSM2176274 | SRX1797666 | SRR3583296 | 30,504,043 | 2,409,918,077 | 1,546,562,958 |

SRA metadata lookup and ENA FASTQ URL/byte metadata succeeded for all four replicates. The two ATAC runs are paired-end (two FASTQ files per run); the ChIP runs are single-end. These are public raw-read inputs, but RUN032 did not download or align them.

## Remaining proof gate
Exact replication remains HOLD until the four raw runs are reprocessed independently using the published genome, filters, blacklist, MACS14 parameters and replicate intersections. The final comparison must include exact interval identities, not merely a rounded percentage. Do not tune thresholds after seeing the answer to force a 42% result.

## Causal boundary
A ChIP/ATAC interval overlap indicates co-occurrence of ISL1 occupancy and accessible chromatin. It does not by itself establish that ISL1 caused chromatin opening. Causal support requires perturbation comparisons and appropriate signal analyses. This Day-5 CPC analysis is separate from Wang et al. (2016) Day-7 EB ISL1–JMJD3/H3K27me3/MYOCD/MEF2C enhancer evidence.


## RUN033 continuation (2026-12-08)

RUN033 adds a raw-read, replicate-resolved workflow for GSM3597784/SRR8558630, GSM3597785/SRR8558631, GSM2176273/SRR3583295 and GSM2176274/SRR3583296. It verifies ENA FASTQ MD5 and byte sizes, aligns each replicate separately to mm9, calls MACS14 peaks with the published assay-specific parameters, removes the mm9 ENCODE blacklist, intersects replicates within assay, then intersects high-confidence ChIP with ATAC. The run status and numerical/coordinate outputs are not asserted here; consult the RUN033 GitHub Actions artifact. Figure 6c's exact replicate-consensus BED coordinate set has not been identified as a separate public file; GEO series-level peak files are explicitly treated as coordinate proxies only. No threshold tuning to force 42%.


## RUN033 live execution check — 2026-12-08

GitHub Actions Run #1 (`47948043764`) is active: runner cleanup and environment setup passed; `chip_rep1` is processing; the remaining three replicate jobs are queued. Run #8 (`47948336448`) is pending with no jobs/artifacts available at the time of this check. Because both executions share the workflow concurrency group and `cancel-in-progress: false`, Run #8 is queued behind the active run. No RUN033 checksum/BAM/peak/coordinate results are yet available for inspection. This status is an execution snapshot, not a completed analysis claim.
