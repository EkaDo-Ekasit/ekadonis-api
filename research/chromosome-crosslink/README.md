# NEBULA N-001 — Chromosome Cross-Link Workspace

Event: ECHO-CHROMOSOME-CROSSLINK-UPDATE-0004  
Event time: 2026-12-08T17:42:20+07:00 (Asia/Bangkok)  
Branch: n001-bridge-live  
Mode: research-only / simulation-only / append-only

## Purpose
Index source-verifiable links among chromosome coordinates, gene/transcript
annotations, regulatory peaks, expression, cell lineage, developmental time,
and project research files.

## Current state
- Registry: `NEBULA_N001_CHROMOSOME_CROSSLINK_REGISTRY.json`
- Per-room template: `CHROMOSOME_ROOM_TEMPLATE.txt`
- Actual chromosome-room IDs and paths: NOT INVENTORIED / HOLD.
- Species and assembly are dataset-specific; no universal assembly is assumed.
- Historical public GEO coordinate audit in project context used mm9 bounds.
  Its exact assembly accession and source-file lineage must be recovered before
  treating it as a newly reproduced audit.
- Human GRCh38 is an external reference option, not a default for mouse data.

## Cross-link types
SAME_LOCUS; GENE_ANNOTATION; REGULATORY_OVERLAP; EXPRESSION_SUPPORT;
LINEAGE_CONTEXT; CROSS_STUDY; TEMPORAL_CONTEXT.

## Coordinate safety
BED is 0-based, half-open. GFF/GTF are 1-based, closed. Preserve original
files and coordinate conventions. Convert only with an explicit, tested
transformation. Liftover requires exact source and target assemblies; unmapped
or ambiguous intervals remain HOLD.

## Update order
SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD/ACCEPT.
For each committed file, GitHub commit metadata is the authoritative write
time. Event time records the initiating request, not the commit timestamp.
No backdating or causal inference from temporal order alone.

## Boundary
This workspace creates a schema and controlled cross-link method. It does not
invent chromosome-room names, gene coordinates, cell identities, or regulatory
relationships. Missing source data remain UNKNOWN_HOLD.


## Full repository Echo and dataset assembly cross-links — 2026-12-08
- Full-tree traversal ledger: `../events/ECHO_PROPAGATION_LEDGER_V2_2026-12-08T175241.json` (1,364 files, 153 folders including root; one batch timestamp, deterministic path order, original files untouched).
- Repository research path index: `CHROMOSOME_REPOSITORY_FILE_INDEX_2026-12-08T175241.json` (176 related paths; paths are not chromosome-room IDs).
- Dataset assembly crosswalk: `CHROMOSOME_DATASET_ASSEMBLY_LINKS_2026-12-08T175344.tsv`.
- Mouse MELA dataset context: mm9 / NCBI37 (MGSCv37) / GCF_000001635.18 for seven RUN026 datasets.
- Human HESTA GSE326326: GRCh38.p12 / GCF_000001405.38.
- These are dataset-to-assembly context links. Feature-coordinate and biological cross-links remain HOLD until raw files, checksums, sequence accessions and coordinate conventions are validated.


## RUN034 — Species firewall and nucleotide audit
- Dataset-level firewall matrix: SPECIES_FIREWALL_DATASET_LINKS_RUN034.tsv
- Nucleotide audit specification and workflow: ../../echo/heart/isl1-epigenetic-regulatory-mechanism/nucleotide-audit-run034/README_RUN034.md
- Workflow: ../../.github/workflows/n001-nucleotide-audit-run034.yml
- Mouse stream: Mus musculus, mm9 / NCBI37 / GCF_000001635.18
- Human stream: Homo sapiens, GRCh38.p12 / GCF_000001405.38; separate firewall, no cross-species coordinate joins.
- Run 48045900876 was queued and then entered the NCBI reference-package download stage at the last status check. No sequence-level PASS is claimed until the workflow artifact is inspected.
- GSE126400 ISL1 ChIP coordinates remain HOLD because the coordinate convention is unresolved.
- ATAC and ChIP peaks are not automatically enhancer annotations. Enhancer feature links remain HOLD until an assembly-matched enhancer source is validated.
- Chromosome-room IDs are not inferred from chromosome labels; the feature-level room matrix remains unpopulated until source evidence and actual room IDs are available.


## Exact chromosome-sequence crosslink summary — RUN034 base artifact
- Summary matrix: CHROMOSOME_FEATURE_CROSSLINK_SUMMARY_RUN034.tsv
- It aggregates the 41,063 sequence-validated BED peak intervals by NCBI RefSeq sequence accession and mm9 chromosome label, with per-assay gene-body overlap counts.
- The matrix covers the 21 nuclear assembled chromosomes represented in the audited BED sets. The broader 305-sequence inventory separately retains mitochondrial, alternate, unlocalized and unplaced sequences.
- These are accession-based chromosome/contig links, not fabricated chromosome-room IDs. Detailed interval rows and per-feature sequence SHA-256 values remain in the RUN034 Actions artifact.
- The base audit passed 41,063 peak slices and 26,812 gene feature slices; enhancer layer is being extended with FANTOM5 mm9 GRanges and FOCS candidate E-P links.


## Human HESTA firewall metadata
GSE326326 is public human embryo spatial transcriptomics (77 sections, 13 embryos, Carnegie stages 12–23). GEO sample metadata explicitly reports GRCh38.p12 alignment. The series page states raw data are missing for privacy reasons; processed GEF/H5AD files are listed. Therefore, human assembly metadata is VERIFIED, but human feature-level nucleotide coordinates remain PENDING until a permitted feature-coordinate export is inspected. Human GRCh38.p12 is never joined directly to mouse mm9.
