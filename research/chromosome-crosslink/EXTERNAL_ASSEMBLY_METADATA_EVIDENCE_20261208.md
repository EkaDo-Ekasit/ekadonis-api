# External assembly metadata evidence — 2026-12-08

Status: RESEARCH_ONLY / SOURCE_REFERENCES_RECORDED / BIOLOGICAL_CROSSLINKS_HOLD

## Verified public documentation

### NCBI Genome Assembly Report
URL: https://www.ncbi.nlm.nih.gov/datasets/docs/v2/reference-docs/data-reports/genome-assembly/

The assembly report documents a stable assembly accession, source database, organism, assembly name, assembly level, assembly type, synonym, annotation metadata, and assembly statistics. Store both assembly name and accession; do not treat a browser alias (for example hg38) as a globally unique assembly identifier.

### NCBI Genome Sequence Report
URL: https://www.ncbi.nlm.nih.gov/datasets/docs/v2/command-line-tools/using-dataformat/genome-data-reports/

The sequence report provides fields including assembly accession, assembly-unit name, chromosome name, GenBank sequence accession, RefSeq sequence accession, molecule type, sequence length, UCSC-style name, unplaced count, and unlocalized count. This supports building a sequence-level inventory rather than assuming a fixed list of chromosome labels.

### Genome Reference Consortium FAQ
URL: https://ncbi.nlm.nih.gov/grc/help/faq/

The GRC distinguishes official assembly names from browser aliases and recommends accession-based assembly identification in publications and communications. Human assembly names must not be applied to mouse or other species datasets.

### NCBI Genome Assembly Data Model
URL: https://www.ncbi.nlm.nih.gov/datasets/docs/v2/policies-annotation/data-model/

The data model accounts for primary assembly and sequences not yet assigned to chromosome assemblies. Unplaced and unlocalized sequences should be retained in inventory and not silently discarded.

## Integration requirements

For each dataset, require:
- organism/taxonomy and species
- assembly name and stable GCA/GCF accession
- assembly unit and sequence accession per chromosome/contig
- sequence length and molecule type
- source file URI/path and computed SHA-256
- coordinate convention per file
- source assay, biosample/cell type, stage/timepoint, and publication/accession
- actual retrieval timestamp and GitHub ingestion commit timestamp
- parent IDs and review status

## Coordinate integrity

- BED: 0-based, half-open intervals.
- GFF/GTF: 1-based, closed intervals.
- Liftover requires explicit source and target assembly accessions, a traceable chain/map resource, and tests. Unmapped or ambiguous features remain HOLD.
- A chromosome label alone is not a sufficient sequence identifier when assembly-specific sequence accessions are available.

## Scope and unresolved items

This evidence note does not assert that a particular chromosome-room inventory exists. It does not create gene, peak, enhancer, ATAC, RNA, or lineage links. Those records remain HOLD until source files and assembly metadata are inventoried and validated.

Historical mm9 GEO audit counts are not reproduced by this update. The previously reported 1,004 JMJD3 MACS-only intervals remain unresolved HOLD.
