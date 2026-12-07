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

## RNA output granularity

The Day-5 CPC GSE126401 target extract is retained at the RefSeq transcript-row level, with RefSeq identifiers preserved. Repeated gene symbols represent multiple transcript records, not independent biological replicates. The deposited contrast direction is not reinterpreted in this pipeline. These rows are gene-expression evidence only and are not linked to peaks while the GSE126400 coordinate convention remains HOLD. Day-7 GSE79700 SRA runs remain registered but are not quantified or joined until sample-group/contrast mapping is verified.

## Verified execution snapshot (RUN030 run 5)

- GitHub Actions run 47943156953: completed / success on n001-bridge-live.
- Artifact isl1-temporal-symphony-run030, ID 16113379687.
- Artifact SHA-256: d3dbbddde8cea7a7088763dbd8d6983844c4107602f69781117d00025a69c5a8.
- Downloaded public GEO sources: 6; Day-7 ISL1/JMJD3 BED peaks: 2,499 / 12,135; Day-7 interval overlaps: 24.
- mm9 coordinate bounds passed: Day-7 ISL1 2,499/2,499; Day-7 JMJD3 12,135/12,135; Day-5 CPC ATAC 26,429/26,429.
- GSE126400 Day-5 CPC ChIP table downloaded (14,165 rows), but coordinate convention remains HOLD; no CPC ChIP-to-ATAC overlap was asserted.
- GSE126401 Day-5 CPC RNA table downloaded (31,507 rows); selected cardiac target transcript rows extracted, not peak-linked.
- GSE79700 Day-7 RNA sample mapping remains HOLD; no raw RNA-seq quantification.

This snapshot is historical for run 5. Later reruns must be recorded separately and do not erase this lineage.


## Latest verified run (RUN030 run 10)

- GitHub Actions: completed / success; run ID 47943342908.
- Final artifact ID: 16115711173; SHA-256: 6987551c36c85bf7c3191eacf2740f1174cdbde55b5c0b98f77e2122bb17b792.
- Final Day-5 CPC RNA extract preserves RefSeq transcript identifiers; 29 target transcript rows were retained across the curated cardiac target list. Repeated symbols are transcript rows, not independent biological replicates.
- Day-5 CPC GSE126400 ChIP coordinate convention remains HOLD, so no CPC ChIP-to-ATAC peak intersection is claimed.
- Day-7 EB GSE79699: 2,499 ISL1 and 12,135 JMJD3 mm9 BED intervals passed chromosome-bound checks; 24 interval overlaps were calculated.
- Day-7 GSE79700 RNA sample mapping remains HOLD. No raw RNA-seq reprocessing was performed.
- Wang et al. (2016) MYOCD/MEF2C enhancer evidence remains locus-specific ChIP-qPCR/re-ChIP/perturbation evidence; not genome-wide H3K27me3 peak calls or matched ATAC.


## External source verification addendum

See [EXTERNAL_SOURCE_AUDIT_RUN030.md](EXTERNAL_SOURCE_AUDIT_RUN030.md) for verified GEO sample metadata and the published Wang et al. (2016) evidence boundary. This confirms GSE79700/PRJNA316736 as the distinct Day-7 EB RNA-seq study, while GSE126400/GSE81815/GSE126401 are the separate Day-5 CPC ChIP/ATAC/RNA study series. GSE126400 coordinate convention and GSE79700 SRA run-to-condition mapping remain explicit HOLDs.
