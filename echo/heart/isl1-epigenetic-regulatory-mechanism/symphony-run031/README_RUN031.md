# RUN031 — ISL1 temporal data symphony

- Branch: `n001-bridge-live` (never merge to `main` automatically)
- Mode: public-source provenance, coordinate validation and context-aware integration
- Policy: ADD MORE, NEVER ERASE; retain RUN030 as historical lineage
- Genome build: mm9 where explicitly reported by GEO/UCSC

## Tasks
1. Audit the original GSE126400 Day-5 CPC ISL1 ChIP supplementary table schema and compare coordinates to UCSC mm9 chromosome bounds.
2. Validate GSE81815 Day-5 CPC ATAC BED and compute ChIP–ATAC interval overlaps only if the ChIP coordinate convention is independently resolved.
3. Query ENA run metadata for SRR3309944–SRR3309947 linked to GSE79700 / PRJNA316736. Report run, experiment, sample accession, alias and titles; retain condition mapping HOLD if not independently resolved.
4. Integrate Day-5 CPC ChIP peaks with mm9 RefSeq gene-body intervals and Day-5 CPC GSE126401 transcript symbols. This is descriptive gene-body overlap, not causal proof. Nearest-TSS is never treated as causal evidence.

## Biological boundaries
- Day-5 CPC: GSE126400 ChIP, GSE81815 ATAC, GSE126401 RNA.
- Day-7 mESC-derived cardiac EB: GSE79699 ISL1/JMJD3 ChIP and GSE79700 RNA.
- Wang et al. (2016), DOI 10.1093/nar/gkw301: Day-7 EB locus-specific evidence for ISL1/JMJD3 occupancy/re-ChIP and ISL1-dependent H3K27me3 changes at MYOCD and MEF2C enhancers.
- Wang et al. is not a genome-wide H3K27me3 ChIP-seq peak dataset and has no matched ATAC dataset in this study.
- Never merge Day-5 CPC and Day-7 EB as matched samples.

## Outputs
The workflow writes schema probes, coordinate audit, conditional ChIP–ATAC overlap, ENA run/sample mapping, gene-body peak annotation, Day-5 RNA symbol join, source manifest, machine-readable audit JSON and status text into the RUN031 artifact. If coordinate semantics or sample conditions remain unresolved, outputs explicitly retain HOLD.

## Primary sources
- GSE126400: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- GSE81815: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
- GSE126401: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126401
- GSE79700: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79700
- GSE79699: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79699
- Wang et al. (2016): https://doi.org/10.1093/nar/gkw301
- Gao et al. (2019): https://doi.org/10.1038/s41422-019-0168-1
- ENA Portal API: https://www.ebi.ac.uk/ena/portal/api/
- UCSC mm9 RefSeq genePred: https://hgdownload.soe.ucsc.edu/goldenPath/mm9/database/refGene.txt.gz



## Refinement note
RUN031 now preserves the GSE126400 six-column annotation header, validates GSE81815 as headerless BED, calculates overlap sensitivity under BED 0-based half-open and MACS 1-based closed coordinate models, and uses NCBI SRA runinfo plus GSE79700 GEO SOFT SRX-to-GSM relations. Any unresolved coordinate model remains explicitly flagged; robust intersections are reported only when the peak/ATAC pair overlaps under both models.
