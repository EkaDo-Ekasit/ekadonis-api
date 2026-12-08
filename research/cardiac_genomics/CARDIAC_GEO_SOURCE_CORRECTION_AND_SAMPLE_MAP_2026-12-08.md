# Cardiac GEO accession correction and sample map

RECORD_DATE=2026-12-08
STATUS=PUBLIC_METADATA_REVIEW
POLICY=APPEND_ONLY

## Important accession correction

The Day-7 EB RNA-seq companion dataset is **GSE79700**, not GSE79701.
GSE79701 is the umbrella/SuperSeries project accession (BioProject PRJNA316734); GSE79699 is the Day-7 EB ChIP-seq subseries (BioProject PRJNA316737); GSE79700 is the RNA-seq subseries (BioProject PRJNA316736).
Do not cite GSE79701 as if it were itself the RNA-seq subseries.

Wang et al. (2016), DOI 10.1093/nar/gkw301, reports ChIP-seq on Day-7 EBs and RNA-seq on Day-7 EBs with constitutive Isl1 knockdown and non-specific shRNA controls. The paper reports 2,499 ISL1 ChIP peaks, 1,892 downregulated and 1,660 upregulated genes after Isl1 knockdown, and 472 potential direct targets (304 upregulated and 168 downregulated by ISL1). These are paper-reported values; this project does not claim to have independently reproduced them.

## Stage strata — do not merge

### Stratum WANG_2016_DAY7_EB

- ChIP: GSE79699 / GSM2101275 input, GSM2101276 ISL1, GSM2101277 JMJD3.
- RNA-seq: GSE79700 (RNA-seq subseries; sample-level GSM mapping must be read from its current GEO SOFT/MINiML metadata before sample matching).
- Published context: Day-7 embryoid bodies differentiated from mESCs; Isl1 knockdown vs non-specific shRNA control.
- Genome build in GSM2101276/77 metadata: mm9.
- Processed ChIP files include PeakAnalyzer nearest-TSS BED and MACS Excel-exported peak tables.

### Stratum DOBREVA_2019_DAY5_CPC

- ATAC: GSE81815 / GSM2176273 and GSM2176274; GEO sample description identifies Day5_CPC ATAC-seq replicates; mm9.
- ISL1 ChIP: GSE126400 / GSM3597783 input, GSM3597784/85 IP replicates.
- RNA: GSE126401 / GSM3597786/87 Day5_CPC Isl1 control RNA-seq; GSM3597788/89 Day5_CPC Isl1 KO RNA-seq.
- Additional Day5 CPC Baf60c RNA cohort: GSM3003459/60 control and GSM3003461/62 KD (GSE80382).
- GSE126401 supplementary processed data include grouped control/KO bigWig tracks and a DESeq2 differential-expression text file. These are not per-replicate count matrices.
- Genome build in GSM3597786–89 metadata: mm9.

## Matching policy

- Day-7 EB ChIP peaks may be compared with Day-7 EB RNA expression/differential expression from GSE79700 only after exact GSM/sample design, perturbation and replicate metadata are resolved.
- Day-5 CPC ATAC/ChIP may be compared with Day-5 CPC RNA samples from GSE126401 by cohort/condition and gene identity after confirming gene annotation. Do not imply that ATAC and RNA are measured from the same physical cells unless sample metadata proves it.
- Day-5 CPC data and Day-7 EB data remain independent strata. No cross-stage pooled differential-expression model or pooled replicate count.
- Use the same genome assembly and gene annotation for genomic interval to gene assignment. Preserve original identifiers and record any gene-ID mapping release.
- Peak-to-gene and peak-to-expression links are candidate associations, not proof of causality.

## Primary public records

- Wang paper: https://doi.org/10.1093/nar/gkw301
- GSE79699 ChIP: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79699
- GSE79700 RNA-seq: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79700
- GSE79701 SuperSeries: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79701
- Dobreva paper: https://pubmed.ncbi.nlm.nih.gov/31024170/
- GSE81815 Day5 CPC ATAC: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
- GSE126400 Day5 CPC ChIP: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- GSE126401 Day5 CPC RNA: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126401
- GSE80383 SuperSeries: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE80383

## Download and coordinate status

This file records source metadata and accession correction. It does not state that supplementary files have already been downloaded or coordinate rows computed. The GitHub Actions refresh workflow records actual download success, file sizes, SHA-256, parser counts and limitations as an artifact.


## Additional assay-level limitation

GSE81815 has two Day-5 CPC ATAC samples (GSM2176273/74), while its supplied processed peak BED and merged bigWig are explicitly named as control ATAC. Do not infer a paired Isl1-knockdown ATAC peak set from the general paper summary. The Day-5 CPC RNA series GSE126401 does include control and Isl1-KO replicate samples. Therefore the current Day-5 ATAC-to-RNA output links control ATAC peak annotations to gene expression values in both RNA conditions; it is not a differential ATAC-vs-RNA condition contrast.

## Coordinate representation cross-check

The refresh workflow now exports MACS XLS coordinates separately from PeakAnalyzer BED coordinates and compares exact (chromosome,start,end) tuples. Both source representations are preserved. Any difference in row count or interval overlap remains a provenance finding, not an instruction to coerce one file into the other.
