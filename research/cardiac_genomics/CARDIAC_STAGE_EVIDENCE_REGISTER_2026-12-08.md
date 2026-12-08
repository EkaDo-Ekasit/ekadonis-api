# Cardiac genomics — source and stage evidence register

RECORD_DATE=2026-12-08
STATUS=PUBLIC_SOURCE_REVIEW; NO_NEW_BIOINFORMATICS_EXECUTION
POLICY=ADD_MORE_NEVER_ERASE

## Critical stage separation

These are distinct experimental contexts and must not be collapsed into a single sample:

### A. Day-7 embryoid bodies (EB) — Wang et al. 2016 / ISL1–JMJD3

- Paper: Wang et al., “ISL1 and JMJD3 synergistically control cardiac differentiation of embryonic stem cells”, Nucleic Acids Research (2016), DOI: https://doi.org/10.1093/nar/gkw301
- GEO ChIP-seq series: GSE79699; samples GSM2101275 (Input), GSM2101276 (ISL1 ChIP-seq), GSM2101277 (JMJD3 ChIP-seq).
- GEO RNA-seq subseries: GSE79700. GSE79701 is the umbrella/SuperSeries accession, not the RNA subseries. The ChIP series design explicitly states Day-7 EBs from mESC cardiac differentiation.
- Published report describes ISL1 ChIP-seq on Day-7 EBs, 2,499 ISL1 peaks, and overlay with Day-7 EB RNA-seq to identify candidate direct targets. These are paper-reported findings, not recalculated in this repository.
- GEO sample processing reports Bowtie 2.2.4 alignment to mouse mm9, replicate merging, MACS 1.4.2 peak calling and PeakAnalyzer annotation. The supplied BED is a nearest-TSS annotation file; it must not be mistaken for raw unannotated peak calls.

### B. Day-5 cardiac progenitor cells (CPC) — Dobreva et al. / ISL1 pioneer-factor study

- Paper: “Pioneering function of Isl1 in the epigenetic control of cardiomyocyte cell fate”, PMID: 31024170; https://pubmed.ncbi.nlm.nih.gov/31024170/
- GEO CPC ATAC series: GSE81815, including GSM2176273 and GSM2176274 (Day5_CPC_ATAC-seq replicates).
- GEO CPC ChIP series: GSE126400, including GSM3597783 (Input), GSM3597784 and GSM3597785 (ISL1 ChIP replicates); overall design explicitly identifies Day-5 CPCs derived from Nkx2.5-GFP ESCs.
- GEO CPC RNA samples include GSM3597786–GSM3597789 (Day5_CPC Isl1 control/KO RNA-seq) and GSM3003459–GSM3003462 (Day5_CPC Baf60c control/KD RNA-seq).
- GSM2176274 metadata states ATAC reads were aligned to mm9 with Bowtie2, filtered with SAMtools, duplicates removed with Picard and peaks called with MACS14; the processed peak annotation is BED.
- The 2019 study supports a context-specific role for Isl1 with Brg1/Baf60c SWI/SNF in shaping CPC chromatin accessibility. Do not generalize to all cell stages or all loci.

## Interpretation boundary

- Day-7 EB in Wang 2016 is not interchangeable with Day-5 CPC in the Dobreva datasets.
- Similar gene names or overlapping genomic intervals do not establish matched biological samples.
- Cross-study comparison is permitted only as a clearly labeled comparison, not as a merged replicate set or direct sample-level join.
- ISL1/JMJD3/H3K27me3 and ISL1/BRG1-BAF60C/ATAC observations arise from distinct study designs and must retain their source IDs.
- “Pioneer factor” describes the evidence and mechanistic context in the cited study; it does not mean ISL1 universally opens all chromatin.

## Source URLs

- Wang 2016 paper: https://doi.org/10.1093/nar/gkw301
- Wang GEO ChIP: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79699
- Wang GEO associated series: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79701
- Day-7 ISL1 sample: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM2101276
- Day-7 JMJD3 sample: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM2101277
- Dobreva 2019 paper: https://pubmed.ncbi.nlm.nih.gov/31024170/
- CPC ATAC: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
- CPC ChIP: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- CPC RNA: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126401

## Outstanding checks

- Download and inspect the actual supplementary BED/XLS files before asserting any specific peak coordinate.
- Confirm BED coordinate convention from file format and source processing; do not assume 0-based half-open merely from file extension.
- Verify GSE79701 sample-level RNA metadata, exact sample IDs and any stage labels before matching to Day-7 ChIP.
- Confirm genome assembly per individual sample/file. mm9 is explicitly reported for GSM2101276/77 and GSM2176274; do not silently lift over to mm10.
- Record replicate identity, controls, perturbation, assay, genome build, annotation release and file checksum when actual files are obtained.


## Downloaded supplementary audit (2026-12-08)

GitHub Actions run 47962618432 successfully downloaded and parsed the public supplements. Day-7 RNA sample records: GSM2101278 (control shRNA) and GSM2101279 (Isl1 knockdown shRNA), with Day-7 EB stage stated by the GSE79700 series design. The GSM2101279 Cuffdiff gene_exp.diff.xls table has 16,383 data rows and condition columns control/shIsl1; it is not a replicate-level raw count matrix. Day-5 CPC RNA GSM3597786/87 are control replicates and GSM3597788/89 are Isl1-KO replicates; the processed DESeq2 table includes raw counts and RPKM per replicate.

Peak audit: Day-5 CPC ATAC BED 26,429 intervals; Day-7 EB ISL1 ChIP BED 2,499 intervals; Day-7 EB JMJD3 ChIP BED 12,135 intervals. The corresponding MACS XLS tables contain 2,499 ISL1 rows and 13,139 JMJD3 rows; these are distinct representations and should not be forced into one-to-one identity. Day-5 gene-level join matched 13,712 symbols; Day-7 gene-level join matched 3,321 symbols. These are annotated gene associations, not sample-identity joins or causal proof. All coordinate rows retain mm9 raw start/end; coordinate convention remains unconfirmed and no liftover was done.
