# RUN030 — ISL1 temporal-context research symphony

- PROJECT: NEBULA N-001 / cardiac chromatin evidence
- BRANCH: n001-bridge-live
- MODE: public-data audit and reproducible metadata/coordinate validation
- POLICY: ADD MORE, NEVER ERASE; main remains untouched
- GENOME BUILD: mm9 (mouse datasets, only where GEO metadata explicitly reports mm9)

## Separate biological contexts

| Context | Dataset | Assay | Integration boundary |
|---|---|---|---|
| Day-5 mESC-derived CPC | GSE126400 | ISL1 ChIP-seq | Coordinate schema audit; hold if coordinate model is ambiguous |
| Day-5 mESC-derived CPC | GSE81815 | ATAC-seq | CPC-only accessibility set; do not compare to Day-7 EB as matched material |
| Day-5 mESC-derived CPC | GSE126401 | RNA-seq | CPC-only gene-expression evidence; preserve contrasts/sample metadata |
| Day-7 mESC-derived cardiac EB | GSE79699 | ISL1/JMJD3 ChIP-seq | BED intervals, mm9, BED 0-based half-open |
| Day-7 mESC-derived cardiac EB | GSE79700 | RNA-seq | SRA runs registered; sample-group/contrast mapping must be verified before quantification/join |

## Wang et al. (2016)

Wang et al., Nucleic Acids Research 44(14):6741–6755, DOI 10.1093/nar/gkw301, PMID 27105846. The paper supports ISL1/JMJD3 cooperation, ISL1-dependent recruitment/modulation of JMJD3, and H3K27me3 reduction at MYOCD and MEF2C enhancers in the Day-7 EB context, using locus-specific ChIP-qPCR/re-ChIP and perturbation evidence. This is not a genome-wide H3K27me3 ChIP-seq peak set and the Wang study does not provide a matched ATAC-seq dataset.

## Coordinate and linkage rules

- Validate BED chromosome/start/end against UCSC mm9 chromosome sizes; BED is 0-based, half-open.
- Never silently convert a non-BED table to BED. GSE126400's tabular peak coordinate model remains HOLD unless the schema audit independently resolves it.
- Day-5 CPC peak-to-ATAC overlap is allowed only after the CPC ChIP coordinates are resolved and both inputs are confirmed mm9.
- Day-5 CPC RNA can be joined only to Day-5 CPC evidence with verified gene identifiers and contrasts.
- Day-7 EB ChIP and RNA remain a separate context. GSE79700 sample mapping/quantification is HOLD until metadata are verified.
- Cross-context comparisons are descriptive only; no causal peak-to-gene claim from overlap or nearest-TSS alone.
- MYOCD/MEF2C literature enhancer evidence is retained as locus-specific evidence, not fabricated genomic intervals.

## Pipeline outputs

GitHub Actions creates a provenance manifest, coordinate audit, Day-7 ISL1/JMJD3 overlap table, context-separated RNA/sample register, status report and machine-readable JSON. Source downloads are temporary CI inputs; derived audit outputs are uploaded as an artifact. Raw public data are not committed into this repository.

## Sources

- GSE79699: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79699
- GSE79700: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79700
- GSE79701: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79701
- GSE81815: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
- GSE126400: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- GSE126401: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126401
- Publication: https://doi.org/10.1093/nar/gkw301

RUN030 initial state: PROPOSED_UNTIL_GITHUB_ACTIONS_ARTIFACT_IS_OBSERVED.
