# HESTA human gene nucleotide audit — RUN035

- Species: Homo sapiens
- GEO series/sample: GSE326326 / GSM9629291
- Sample context: CS12-13, Embryo1, Section2
- Reference: GRCh38.p12 / NCBI GCF_000001405.38
- Input: public processed HESTA.h5ad feature annotation (var) only; raw reads and expression matrices are not required for this feature-coordinate crosswalk.
- Coordinate source: exact NCBI GFF3 gene feature records, 1-based closed.
- Sequence validation: exact interval extraction from the matching NCBI reference FASTA accession; record SHA-256 for each validated gene interval.
- Ambiguous or unmatched feature identifiers remain HOLD.

This sample is spatial transcriptomics. It does not supply ChIP-seq/ATAC-seq peak coordinates or enhancer coordinates. No enhancer or peak positions are inferred from expression values. Mouse mm9 and human GRCh38.p12 are kept in separate species firewalls.

The H5AD sample is a processed GEO supplementary file; GEO describes it as raw and normalized counts and states raw sequencing data are not provided. This workflow reads the feature annotation table only and does not use or redistribute expression values.
