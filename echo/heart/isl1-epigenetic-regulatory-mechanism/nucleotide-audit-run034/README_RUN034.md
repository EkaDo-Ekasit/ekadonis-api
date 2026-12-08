# RUN034 — Species-locked nucleotide-level coordinate audit

**Project:** NEBULA N-001  
**Branch:** n001-bridge-live (main is not modified)  
**Mode:** RESEARCH_ONLY / SIMULATION_ONLY / NO_VERSION  
**Species firewall:** mouse and human are separate coordinate spaces

## Scope

RUN034 downloads the historical mouse assembly GCF_000001635.18 (NCBI37 / MGSCv37; UCSC alias mm9) with its NCBI sequence report, genomic FASTA and GFF3 annotation. It verifies each sequence-report accession against the FASTA and checks the exact reference sequence slice for gene features and declared BED peak intervals.

BED inputs with a declared BED schema are interpreted as 0-based half-open [start,end). NCBI GFF3 gene coordinates are 1-based closed and are converted to [start-1,end) only for reference sequence slicing. The original coordinate fields are preserved in the output.

## Dataset and biological-context firewall

| Dataset | Species | Assembly | Context | Assay | Handling |
|---|---|---|---|---|---|
| GSE81815 | Mus musculus | mm9 / GCF_000001635.18 | Day-5 CPC | ATAC | BED sequence audit |
| GSE79699 | Mus musculus | mm9 / GCF_000001635.18 | Day-7 cardiac EB | ISL1 ChIP | BED sequence audit |
| GSE79699 | Mus musculus | mm9 / GCF_000001635.18 | Day-7 cardiac EB | JMJD3 ChIP | BED sequence audit |
| GSE126400 | Mus musculus | mm9 / GCF_000001635.18 | Day-5 CPC | ISL1 ChIP | Coordinate convention unresolved; HOLD |
| GSE326326 | Homo sapiens | GRCh38.p12 / GCF_000001405.38 | HESTA | As registered in human stream | Separate firewall; not imported into this mouse run |

Day-5 CPC, Day-7 EB and embryonic datasets remain distinct. The human HESTA stream is never lifted into or joined to mm9 in this run.

## What PASS means

For a peak, PASS_EXACT_REFERENCE_SLICE means:
1. The source is explicitly declared BED.
2. The chromosome label resolves through NCBI's assembly sequence report to a RefSeq sequence accession.
3. 0 <= start < end <= sequence_length.
4. Extracted FASTA slice length equals end-start.
5. SHA-256, GC percentage and ambiguous-base count are recorded for the extracted reference sequence.

For a gene, the GFF3 interval is checked against the same assembly FASTA and its expected inclusive length (end-start+1). Both original GFF3 coordinates and converted slicing coordinates are retained.

This verifies coordinate-to-reference consistency. It does not prove biological function, causal regulation, expression, or enhancer activity.

## Enhancer firewall

ATAC peaks are accessible regions; ChIP peaks are assay-specific binding intervals. Neither is automatically an enhancer. RUN034 emits an explicit enhancer status HOLD until an independently sourced enhancer annotation set for the same species and assembly is selected, checksummed, and validated. No enhancer-to-gene causal link is fabricated.

## Outputs

- SEQUENCE_ACCESSION_INVENTORY_RUN034.tsv
- PEAK_NUCLEOTIDE_AUDIT_RUN034.tsv
- GENE_NUCLEOTIDE_AUDIT_RUN034.tsv
- PEAK_GENE_BODY_OVERLAPS_RUN034.tsv — positional overlap only
- ENHANCER_ANNOTATION_STATUS_RUN034.tsv
- NUCLEOTIDE_AUDIT_RUN034.json

GitHub Actions stores the outputs as a workflow artifact; large FASTA/BAM/sequence payloads are not committed to Git history.

## Known holds preserved

- GSE126400 coordinate convention remains unresolved; its source bytes are checksummed but its coordinates are not interpreted.
- The historical 1,004 JMJD3 MACS-only intervals remain HOLD pending reconciliation.
- Enhancer annotation remains HOLD without an assembly-matched enhancer catalogue.
- No cross-species coordinate join, liftover, or causal peak-to-gene claim is performed.
- Any missing sequence accession, out-of-bounds interval, FASTA length mismatch or download failure remains HOLD.

## Reproducibility

The workflow records source URLs, retrieval time from the action run, byte counts, SHA-256 values, assembly accession, reference FASTA/GFF3 checksums, sequence accession inventory and exact extracted interval hashes. NCBI package MD5 checks are performed before analysis.

## External references

- NCBI Genome Data Package and sequence report: https://www.ncbi.nlm.nih.gov/datasets/docs/v2/reference-docs/data-packages/genome/
- NCBI GFF3 specification: https://www.ncbi.nlm.nih.gov/datasets/docs/v2/reference-docs/file-formats/annotation-files/about-ncbi-gff3/
- NCBI Genomes FTP matching FASTA and GFF3: https://ncbi.nlm.nih.gov/datasets/docs/v2/data-processing/policies-annotation/genomeftp/
- UCSC mm9 is the July 2007 NCBI Build 37 mouse assembly: https://www.genome.ucsc.edu/FAQ/FAQreleases.html
- NCBI GEO GSE126400: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- NCBI GEO GSE80383 study family: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE80383


## FANTOM5 enhancer layer — added 2026-12-08
An assembly-matched mouse mm9 enhancer-position source was identified: FANTOM5 enhancer genomic positions distributed as a Bioconductor GRanges object, plus the FOCS FANTOM5 mouse mm9 enhancer-promoter interaction table.
- FANTOM5 GRanges source: https://acgt.cs.tau.ac.il/focs/data/fantom.enh.pos.mm9.RData
- FOCS interaction table: https://acgt.cs.tau.ac.il/focs/data/fantom_mm9_interactions.txt
- FOCS data dictionary: https://acgt.cs.tau.ac.il/focs/data/README.txt
- FOCS paper: Hait et al., Genome Biology 2018, DOI 10.1186/s13059-018-1432-2.

The GRanges object retains its native 1-based closed coordinate semantics. The extractor exports seqnames, start, end, strand, score/name metadata and range identifiers; Python converts to 0-based half-open only for FASTA slicing. The FOCS interaction file is joined by enhancer identifier where possible. Its raw coordinate columns are retained but are not used for sequence slicing because the text-file coordinate convention is not independently established in this pipeline.

FOCS links are inferred candidate enhancer-promoter associations, not proof of causal regulation. Peak-to-enhancer overlaps are exact positional overlaps against FANTOM5 mm9 intervals, not proof that the peak activates that enhancer in the same cell type or developmental stage.

Additional outputs:
- ENHANCER_NUCLEOTIDE_AUDIT_RUN034.tsv
- PEAK_ENHANCER_OVERLAPS_RUN034.tsv
- FOCS_ENHANCER_PROMOTER_CANDIDATE_LINKS_RUN034.tsv

The first completed RUN034 artifact (workflow run 48045900876) validated 41,063 BED intervals and 26,812 NCBI GFF3 gene intervals against the exact mm9 assembly sequence. The enhanced FANTOM5/FOCS version is a later queued run; do not attribute its enhancer outputs to the first artifact.
