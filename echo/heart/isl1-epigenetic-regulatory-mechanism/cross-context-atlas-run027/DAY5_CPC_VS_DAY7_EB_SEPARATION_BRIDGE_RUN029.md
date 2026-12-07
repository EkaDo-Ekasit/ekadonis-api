# RUN029 — Retrospective Day-5 CPC / Day-7 EB evidence bridge

- PROJECT: NEBULA N-001 / ISL1 cardiac chromatin research
- RECORDED_AT: 2026-12-08T06:03:00+07:00
- RECORD_TYPE: RETROACTIVE_APPEND_ONLY
- BRANCH: n001-bridge-live
- POLICY: ADD MORE, NEVER ERASE
- MODE: PUBLIC_DATA_REANALYSIS / EVIDENCE_AUDIT
- GENOME_BUILD: mm9 (mouse datasets only)

## 1. Why the contexts remain separate

This bridge is an evidence index, not a biological claim that Day-5 CPC and Day-7
mESC-derived cardiac embryoid bodies are the same sample series.

| Context | Dataset | Assay | Role |
|---|---|---|---|
| Day-5 mouse CPC | GSE126400 | ISL1 ChIP-seq | CPC-context ISL1 peak set |
| Day-5 mouse CPC | GSE81815 | ATAC-seq | CPC-context accessibility peaks |
| Day-5 mouse CPC | GSE126401 | RNA-seq / differential-expression table | CPC-context expression evidence |
| Day-7 mESC-derived cardiac EB | GSE79699 | ISL1 and JMJD3 ChIP-seq | Wang et al. 2016 binding evidence |
| Day-7 mESC-derived cardiac EB | GSE79700 | RNA-seq | Matched study series; GSM/SRR group mapping and quantification remain HOLD |

Do not pool or directly intersect Day-5 CPC ATAC peaks with Day-7 EB ChIP peaks as
if they were matched assays from the same biological material. Cross-context
comparisons may be shown only as context-labelled comparisons, not as same-sample
peak-to-accessibility links.

## 2. Day-7 Wang et al. (2016) verified workflow result

GitHub Actions workflow:
- Run: 47940463080
- Status: completed / success
- Branch: n001-bridge-live
- Head commit: 56fda6641a52b6915715075cf108b22342053a7e
- Artifact: isl1-wang-day7-run028
- Artifact ID: 16114346902
- Artifact size: 336395 bytes
- Artifact digest: sha256:7fcc64a4d32538910cabb975b02727efb875fdd5f470bc98ee84abedda934068

Observed artifact audit:
- GSE79699 GSM2101276 ISL1 BED: 2,499 intervals.
- GSE79699 GSM2101277 JMJD3 BED: 12,135 intervals.
- Total: 14,634 / 14,634 intervals passed mm9 chromosome-bound validation.
- Coordinate convention: BED 0-based, half-open.
- ISL1/JMJD3 interval intersections: 24.
- BED field 5 preserved as raw text; not interpreted as a summit.
- RNA runs SRR3309944–SRR3309947 registered under GSE79700; sample-group mapping and raw-read quantification remain HOLD.
- No matched ATAC-seq dataset is listed for this Wang study.
- Genome-wide H3K27me3 ChIP-seq is not available in this dataset; the publication supplies
  locus-specific ChIP-qPCR and perturbation evidence.

## 3. Peak-to-gene interpretation gates

1. A valid genomic interval is not automatically an enhancer.
2. Nearest-TSS annotation is a proximity annotation, not proof of enhancer-to-gene regulation.
3. MYOCD and MEF2C remain literature-supported targets because Wang et al. report
   enhancer occupancy and locus-specific ChIP-qPCR / perturbation evidence.
4. Do not force MYOCD or MEF2C onto a nearest-TSS peak link when the computed annotation
   does not support that assignment.
5. ATAC overlap can support accessibility only within a matched biological context,
   compatible genome build, and validated coordinate convention.
6. RNA integration requires verified sample identities, contrasts, and quantification.
7. No causal peak-to-gene claim is made from overlap or nearest-TSS alone.

## 4. Literature evidence retained separately

Wang Y et al. (2016), "ISL1 and JMJD3 synergistically control cardiac differentiation
of embryonic stem cells." Nucleic Acids Research 44(14):6741–6755.
DOI: 10.1093/nar/gkw301; PMID: 27105846.

The publication supports ISL1/JMJD3 cooperation and H3K27me3 demethylation at
MYOCD and MEF2C enhancers in the Day-7 EB context. It reports ChIP/re-ChIP and
perturbation evidence. These findings must not be relabelled as genome-wide ATAC
or genome-wide H3K27me3 peak calls.

Public records:
- GSE79699: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79699
- GSE79700: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79700
- GSE79701: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79701
- GSE81815: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
- GSE126400: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- GSE126401: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126401
- Article: https://pmc.ncbi.nlm.nih.gov/articles/PMC5001586/

## 5. RUN029 execution request / acceptance criteria

The existing RUN027 workflow is the Day-5 CPC ChIP/ATAC/RNA coordinate-integration
pipeline. This append-only record is placed inside its watched path to trigger a
fresh GitHub Actions run on n001-bridge-live.

Accept only an artifact that:
- validates Python syntax and source downloads;
- records source URLs, checksums, genome build, coordinate convention and row counts;
- keeps Day-5 CPC ChIP/ATAC/RNA within its own context;
- keeps Day-7 EB ISL1/JMJD3 ChIP and GSE79700 RNA within its own context;
- marks unavailable or unverified matched assays as HOLD;
- does not create causal links from nearest-TSS or cross-context overlaps.

RUN029 status at record creation: QUEUED_FOR_GITHUB_ACTIONS_VERIFICATION.
No RUN029 result is claimed until the workflow and artifact are observed.


## RUN030 additive follow-up
RUN030 adds a reproducible public-source download and coordinate audit while preserving the context separation above. Day-5 CPC ChIP/ATAC/RNA and Day-7 mESC-derived cardiac EB ChIP/RNA remain separate evidence tracks. GSE126400 coordinate ambiguity and GSE79700 RNA sample mapping remain HOLD until resolved. No cross-context peak overlap is treated as matched-sample evidence. See ../../symphony-run030/README_RUN030.md.
