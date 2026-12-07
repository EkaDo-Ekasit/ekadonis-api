# RUN033 — Raw-read replicate-level reproduction of Gao et al. (2019), Fig. 6c

**Status at creation:** PIPELINE_STAGED / RAW_REPROCESSING_PENDING  
**Scope:** Day-5 mESC-derived CPC ISL1 ChIP-seq (2 replicates) and ATAC-seq (2 replicates), mm9.  
**Rule:** do not tune parameters to force the published 42%.

## Frozen target

Gao et al., *Cell Research* 29:486–501 (2019), Fig. 6c: high-confidence peaks from both replicates per assay; ATAC=26,232; ISL1 ChIP=14,082; shared=5,860. 5,860/14,082=41.6134% (rounds to 42%). The TSS±10 kb panel reports 15,372 ATAC, 6,886 ISL1 and 5,219 shared. These are comparison targets, not acceptance thresholds.

## Input runs

| Assay | Replicate | GSM | SRA run | Layout |
|---|---|---|---|---|
| ISL1 ChIP | 1 | GSM3597784 | SRR8558630 | single-end |
| ISL1 ChIP | 2 | GSM3597785 | SRR8558631 | single-end |
| ATAC | 1 | GSM2176273 | SRR3583295 | paired-end |
| ATAC | 2 | GSM2176274 | SRR3583296 | paired-end |

ENA run metadata is queried at execution time. Each FASTQ file is checked against ENA's per-file MD5 and byte count before use. A failed checksum aborts that replicate.

GSM3597783 is the Day-5 CPC ChIP input sample (no antibody). It is preserved as a provenance note, but the published ChIP-Seq processing description specifies MACS14 p=1e-8, --nomodel, --shiftsize 80 and does not state an input-control argument. RUN033 therefore does not silently add a control; this exact command interpretation is documented as a limitation to revisit if the original authors' command files establish otherwise.

## Processing

- mm9 reference FASTA: UCSC mm9; Bowtie2 index built from the downloaded reference. Reference SHA-256 is recorded in the artifact.
- Bowtie2 default settings, as described by the paper.
- ATAC retains proper pairs with the GEO-described samtools view filters `-F 1804 -f 2`.
- Picard MarkDuplicates removes duplicate reads/fragments; Picard 1.136 is downloaded as the version specified in the paper.
- ISL1 ChIP: MACS14 p=1e-8, --nomodel, --shiftsize 80.
- ATAC: MACS14 p=1e-5, --nomodel, --shiftsize 100.
- ENCODE mm9 blacklist; blacklist-overlapping peaks removed.
- Within each assay, high-confidence intervals are replicate-1 peaks overlapping replicate-2 peaks (Bedtools intersect -wa, >=1 bp), preserving the paper's directional A-file interval convention.
- Cross-assay overlap is high-confidence ChIP as A and high-confidence ATAC as B (Bedtools intersect -wa, >=1 bp).

The workflow records tool versions, source URLs, input MD5/bytes, reference/blacklist checksums, parameters, counts, and interval coordinates. It does not alter thresholds after observing results.

## Important reproducibility boundary

The published article's method describes Bowtie2, Picard 1.136, MACS14 and Bedtools v2.15. RUN033 pins Picard 1.136 and MACS14 1.4.2 (the pinned MACS 1.x release), while Bowtie2, samtools and bedtools are version-pinned modern builds rather than the exact 2019 runtime. Any version or implementation difference is reported, not hidden. Exact numerical reproduction is not guaranteed.

The article's GEO record also identifies a Day-5 CPC ChIP input sample GSM3597783. The paper's published processing description does not explicitly show a MACS control argument; RUN033 follows the published stated command parameters and records this unresolved detail.

## Output and time lineage

GitHub Actions artifacts contain per-replicate FASTQ checksum manifests, alignment BAMs, Picard metrics, MACS peak files, filtered BEDs, logs and aggregate coordinate comparisons. Artifact creation time and workflow run ID are recorded by GitHub Actions. Binary FASTQ/BAM data are kept as workflow artifacts, not committed into Git history.

## Primary public sources

- Gao et al. (2019): https://doi.org/10.1038/s41422-019-0168-1
- Full article and ChIP/ATAC methods: https://www.nature.com/articles/s41422-019-0168-1
- GSE126400: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- GSE81815: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
- ChIP input GSM3597783: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM3597783
- mm9 ENCODE blacklist: https://storage.googleapis.com/encode-pipeline-genome-data/mm9/mm9-blacklist.bed.gz
- ENA file reports (FASTQ URLs, MD5, byte sizes): https://github.com/enasequence/read_docs/blob/master/retrieval/programmatic-access/file-reports.rst

## Scope guard

Day-5 CPC only. Do not merge this result with Day-7 EB / Wang et al. (2016) ISL1–JMJD3–H3K27me3 evidence. Peak overlap is spatial co-occurrence, not proof of ISL1-caused chromatin opening. No changes to main branch and no claim of account-wide upgrade.


## Coordinate-comparison qualification
The aggregate step also downloads the GEO series-level ChIP and ATAC peak tables and reports interval-level overlaps against the RUN033 high-confidence sets. These are coordinate proxies only. The exact two-replicate consensus BED files underlying Figure 6c have not been identified as separately deposited public files; therefore exact coordinate identity to the figure's 14,082 / 26,232 / 5,860 sets cannot be asserted from counts alone.

## Live execution addendum — 2026-12-08

RUN033 workflow run #1 (`47948043764`) did not complete. The first ChIP replicate
job (`chip_rep1`, job `147078561432`) failed during the ENA FASTQ download:
`curl: (56) OpenSSL SSL_read ... unexpected eof while reading` for
`SRR8558630.fastq.gz`. The failure occurred before checksum verification,
alignment, duplicate removal, or peak calling could be confirmed. No replicate
artifact was uploaded. A second replicate job was observed starting, while the
remaining jobs were queued at the last status check.

Workflow run #8 (`47948336448`) had no jobs or artifacts visible at the same
check. Do not treat either run as a completed raw-read reproduction. The failure
is a transport/download failure, not a biological result and not evidence that
the published peak counts are wrong. Retry with resilient resumable downloads
and explicit post-download MD5/byte verification before processing.
