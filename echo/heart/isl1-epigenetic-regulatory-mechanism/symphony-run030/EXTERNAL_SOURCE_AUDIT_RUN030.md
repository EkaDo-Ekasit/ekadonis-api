# RUN030 external source audit — verified public metadata

## Primary publication: Wang et al. (2016)

Yang Wang et al., "ISL1 and JMJD3 synergistically control cardiac differentiation of embryonic stem cells", Nucleic Acids Research 44(14):6741–6755 (2016), DOI 10.1093/nar/gkw301, PMID 27105846, PMCID PMC5001586.

The study reports:
- ISL1 and JMJD3 occupancy at Day-7 mESC-derived cardiac embryoid body (EB) enhancer regions at Myocd and Mef2c, including ChIP and re-ChIP evidence for a shared complex.
- ISL1 depletion increases H3K27me3 at tested enhancers; the paper describes ISL1/JMJD3 cooperation in H3K27me3 demethylation.
- Genome-wide Day-7 ISL1 ChIP-seq has 2,499 called peaks. ISL1 and JMJD3 ChIP-seq are in GSE79699.
- Day-7 EB RNA-seq is a distinct GSE79700 / PRJNA316736 dataset, with SRA runs SRR3309944–SRR3309947.
- The Wang study's deposited ChIP-seq does not provide a matched ATAC-seq dataset or a genome-wide H3K27me3 ChIP-seq peak set. The locus-specific enhancer assays must not be re-labelled as genome-wide H3K27me3 peaks.

## Independent Day-5 CPC study: GSE80383 super-series

The separate public GSE80383 project, "Pioneering function of Isl1 in the epigenetic control of cardiomyocyte cell fate", includes:
- GSE126400: Day-5 CPC ISL1 ChIP-seq; samples GSM3597783 (input), GSM3597784 and GSM3597785 (ISL1 IP replicates). GEO exposes a tabular peak file with columns #chr, start, end, distance_to_TSS, Refseq, SYMBOL. Its exact coordinate convention is not explicitly declared in the available series/sample metadata; retain HOLD until independently verified against the original track/source.
- GSE81815: Day-5 CPC ATAC-seq. GSM2176274 describes Day-5 CPC ATAC-seq and states reads were aligned to mm9 and peaks called using MACS14. The deposited annotated BED peak set is therefore mm9 BED and can be coordinate-audited.
- GSE126401: Day-5 CPC RNA-seq. GEO sample records identify Day-5 sorted cardiac progenitors and control/Isl1-KO samples; reads mapped to mm9 and differential expression was quantified with DESeq2. Retain transcript-level identifiers and the deposited contrast metadata. Gene expression can be interpreted within Day-5 CPC, but do not assign an individual transcript to a ChIP peak without a validated coordinate-to-gene regulatory link.

## Context and integration boundary

Day-5 CPC data (GSE126400/GSE81815/GSE126401) and Day-7 EB data (GSE79699/GSE79700) are distinct biological contexts, from different studies and experimental designs. They are not matched samples. Do not pool or directly intersect Day-5 and Day-7 peaks as if they came from the same cells.

Permitted:
- Day-5 CPC ISL1 ChIP vs Day-5 CPC ATAC interval overlap after GSE126400 coordinate convention is verified.
- Day-5 CPC RNA differential expression as a separate transcript-level layer, with exact gene/transcript identifiers and contrast.
- Day-7 EB ISL1 vs JMJD3 ChIP interval overlap in the Wang study.
- Day-7 EB RNA expression analysis only after SRA sample-to-condition mapping is verified.

Not permitted:
- Treating nearest TSS as proof that a peak regulates a gene.
- Treating 24 overlapping ISL1/JMJD3 intervals as direct enhancer validation.
- Claiming Wang et al. generated matched ATAC or genome-wide H3K27me3 ChIP-seq.
- Cross-context Day-5/Day-7 overlap as matched-sample evidence.

## Sources

- Wang et al. 2016 article: https://doi.org/10.1093/nar/gkw301
- PubMed PMID 27105846: https://pubmed.ncbi.nlm.nih.gov/27105846/
- Full text PMCID PMC5001586: https://pmc.ncbi.nlm.nih.gov/articles/PMC5001586/
- Wang Day-7 ChIP-seq GSE79699: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79699
- Wang Day-7 RNA-seq GSE79700: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79700
- Wang RNA-seq BioProject PRJNA316736: https://www.ncbi.nlm.nih.gov/bioproject/316736
- CPC super-series GSE80383: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE80383
- Day-5 CPC ISL1 ChIP GSE126400: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- Day-5 CPC ATAC GSE81815: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
- Day-5 CPC RNA GSE126401: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126401
- Day-5 ATAC sample metadata GSM2176274: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM2176274
- Day-5 CPC RNA sample metadata GSM3597788: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM3597788

Audit state: PUBLIC_METADATA_VERIFIED_WITH_COORDINATE_AND_SAMPLE_MAPPING_HOLDS.
