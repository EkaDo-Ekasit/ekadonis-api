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


## Dataset assembly crosswalk — 2026-12-08T17:53:44+07:00

### Mouse MELA stream
The internal RUN026 dataset context matrix records GSE126400, GSE81815, GSE126401, GSE79699, GSE126398, GSE110436 and GSE126406 as mm9 datasets. External assembly crosswalk identifies mm9 as NCBI37 / MGSCv37, RefSeq assembly accession GCF_000001635.18. This establishes a dataset-to-assembly context link only; it does not create any gene/peak coordinate link.

### Human HESTA stream
The internal HESTA README records GSE326326 samples as GRCh38.p12. External assembly crosswalk identifies the RefSeq accession GCF_000001405.38 for GRCh38.p12. Keep HESTA separate from MELA; do not merge coordinate spaces.

### Coordinate-level HOLD
No sequence-level chromosome/contig accessions, source-byte SHA-256 values, or per-file coordinates were imported in this pass. The sequence report must be used to inventory chromosome, mitochondrial, unlocalized and unplaced sequences. BED remains 0-based half-open; GFF/GTF remains 1-based closed. No liftover or feature-level overlap was performed.

External crosswalk references:
- Mouse mm9 / GCF_000001635.18: https://epd.expasy.org/mga/AssemblyTable.html
- Human GRCh38.p12 / GCF_000001405.38: https://rdrr.io/bioc/GenomeInfoDb/src/inst/registered/NCBI_assemblies/Homo_sapiens.R
- NCBI assembly and sequence report fields: https://www.ncbi.nlm.nih.gov/datasets/docs/v2/reference-docs/data-reports/genome-assembly/ and https://ncbi.nlm.nih.gov/datasets/docs/v2/reference-docs/data-reports/genome-sequence/


## RUN034 external evidence addendum — nucleotide-level reference checks
Recorded: 2026-12-08

### NCBI assembly package and sequence report
NCBI Datasets genome packages can include the genomic FASTA, GFF3/GTF annotation, assembly data report, and per-sequence JSONL report. The sequence report provides sequence accession, UCSC-style name, chromosome label, molecule type, assembly unit, role, and sequence length. The package includes checksums. RUN034 requests the historical mouse assembly accession GCF_000001635.18 and retains the assembly accession as the controlling identifier.

References:
- https://www.ncbi.nlm.nih.gov/datasets/docs/v2/reference-docs/data-packages/genome/
- https://www.ncbi.nlm.nih.gov/datasets/docs/v2/reference-docs/data-reports/genome-sequence/
- https://www.ncbi.nlm.nih.gov/datasets/docs/v2/reference-docs/file-formats/annotation-files/about-ncbi-gff3/
- https://ncbi.nlm.nih.gov/datasets/docs/v2/data-processing/policies-annotation/genomeftp/

### Coordinate and sequence interpretation
- BED source intervals: 0-based, half-open [start,end).
- GFF3 source features: 1-based, closed; convert to [start-1,end) only when slicing a 0-based FASTA representation.
- Sequence-level validation requires the sequence accession and interval to resolve to the exact assembly FASTA, with extracted length equal to the expected interval length.
- Per-interval SHA-256 is a reproducibility fingerprint for the extracted reference sequence; it is not a biological activity score or proof of regulatory function.
- A coordinate label such as chr1 is not sufficient on its own when an assembly sequence accession is available.

### RUN034 scope guard
RUN034 performs reference-slice checks for explicitly declared mm9 BED peak sources and NCBI GFF3 gene features. GSE126400 ISL1 peak coordinates remain HOLD until their source convention is independently resolved. Human HESTA GRCh38.p12 is maintained in a separate species/assembly firewall. No direct mouse-human coordinate join or liftover is allowed.

ATAC accessibility and transcription-factor occupancy are not synonymous with enhancer annotation. Enhancer labels and enhancer-to-gene links remain HOLD until a source catalogue for the same species and assembly is independently validated.


## FANTOM5 / FOCS mouse mm9 enhancer source evidence — 2026-12-08
FOCS provides mouse (mm9) FANTOM5 enhancer-promoter links and the download page exposes a GRanges object of FANTOM5 enhancer genomic positions explicitly labelled mm9. Its interaction README lists promoter chromosome/start/end/strand, enhancer chromosome/start/end/strand, promoter ID, enhancer ID, distance and gene identifiers. The FOCS interaction file's coordinate convention is not asserted by its README, so RUN034 retains those raw coordinates without using them for reference slicing. The companion GRanges object is exported with its native 1-based closed coordinate semantics for exact FASTA slice validation.

References:
- FOCS download page and mm9 GRanges descriptions: https://acgt.cs.tau.ac.il/focs/download.html
- FOCS interaction table README: https://acgt.cs.tau.ac.il/focs/data/README.txt
- FOCS mouse mm9 enhancer-promoter interaction file: https://acgt.cs.tau.ac.il/focs/data/fantom_mm9_interactions.txt
- FOCS FANTOM5 mm9 enhancer positions: https://acgt.cs.tau.ac.il/focs/data/fantom.enh.pos.mm9.RData
- Hait et al. 2018, Genome Biology, DOI 10.1186/s13059-018-1432-2: https://pubmed.ncbi.nlm.nih.gov/29716618/

Interpretation: FANTOM5 positions are putative enhancer annotations; FOCS enhancer-promoter edges are inferred candidate links. They are not direct proof of causal regulation in a particular cardiac cell type or developmental timepoint. RUN034 uses the GRanges source for coordinate conversion and reference slicing, and uses FOCS enhancer IDs for candidate-link cross-reference only.


## Human HESTA / GSE326326 external metadata verification — 2026-12-08
NCBI GEO GSE326326 is public and identifies the organism as Homo sapiens. The series describes a spatiotemporal transcriptome atlas across 77 sagittal sections from 13 human embryos spanning Carnegie stages 12–23. GEO explicitly notes that raw data are missing due to patient privacy concerns; processed supplementary data are listed as GEF and HESTA.h5ad files, with TIFF histology images. A sample-level GEO record (for example GSM9629357) explicitly reports alignment to GRCh38.p12.

The human stream is therefore metadata-verified as GRCh38.p12 / RefSeq GCF_000001405.38, but no feature-level gene/enhancer/peak coordinates were extracted or nucleotide-validated in this RUN034 mouse pipeline. Keep human feature coordinates pending until a permissible, manageable processed feature file is identified and its coordinate semantics are documented. Do not import human coordinates into mm9.

References:
- GSE326326 series metadata: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326
- Example sample metadata GSM9629357: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629357
- GRCh38.p12 RefSeq accession GCF_000001405.38: https://www.ncbi.nlm.nih.gov/projects/CCDS/CcdsBrowse.cgi?REQUEST=SHOW_STATISTICS
- Genome Reference Consortium assembly patch policy: https://www.ncbi.nlm.nih.gov/grc/help/faq/

Evidence status:
- Human species and public-series metadata: VERIFIED.
- Sample-level GRCh38.p12 mapping statement: VERIFIED.
- Human feature-level gene/enhancer/peak nucleotide positions: PENDING.
- Cross-species coordinate join with mm9: PROHIBITED.
