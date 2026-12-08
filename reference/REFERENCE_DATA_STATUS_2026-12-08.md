# N001 — Reference sequence and RHNumtS.2 resource receipt

- Mode: SIMULATION_ONLY
- Version: NO_VERSION
- Rule: ADD_MORE_NEVER_ERASE
- Branch: `n001-bridge-live`

## Resources now present in GitHub

1. [NC_012920.1.fasta](NC_012920.1.fasta) — 16,569 bp human mitochondrial rCRS reference sequence copy.
2. [RHNUMTS2_hg19_refNumts.bed](RHNUMTS2_hg19_refNumts.bed) — hg19/GRCh37 RHNumtS-derived BED from Mills Lab `dinumt`.
3. [RHNUMTS2_GRCh38_candidate_refNumts.38.bed](RHNUMTS2_GRCh38_candidate_refNumts.38.bed) — GRCh38-labelled derivative from the same upstream repository.
4. [REFERENCE_SEQUENCE_AND_RHNUMTS2_MANIFEST.json](REFERENCE_SEQUENCE_AND_RHNUMTS2_MANIFEST.json) — provenance, source blob identifiers, hashes, counts and limitations.
5. [README.md](README.md) — file guide.

## NC_012920.1 sequence receipt

- NCBI accession: `NC_012920.1`
- Organism: `Homo sapiens`
- Length: 16,569 bp
- Topology: circular
- Base counts: A=5,124; C=5,181; G=2,169; T=4,094; N=1
- The single `N` is the historical placeholder at position 3107 for the documented 3107del; it preserves rCRS numbering.
- SHA-256 of the LF-normalized repository copy: `9ede2956ae872de50546b0f2ad7969d3fa0a61ee451aff3b50e5cfd7413d458a`.
- The FASTA copy came from a pinned public repository mirror. Length, alphabet and first/last blocks were checked against the NCBI FASTA preview; a direct full-byte comparison against an NCBI download was not possible in this run. Therefore this is a B-grade reference copy, not an NCBI-issued checksum-verified download.

NCBI record: https://www.ncbi.nlm.nih.gov/nuccore/NC_012920.1?report=fasta

## RHNumtS.2 provenance and build reconciliation

The original RHNumtS.2 paper describes 766 HSP fragments assembled into 585 human NUMT loci, based on the hg18 nuclear assembly. The original supplementary workbook is `12864_2011_3668_MOESM1_ESM.XLS`; it was not downloaded in this run.

The Mills Lab `dinumt` repository provides a downstream hg19 BED and a GRCh38-labelled BED:

| Resource | HSA HSP rows | HSA loci | Extra rows / missing IDs |
|---|---:|---:|---|
| `refNumts.bed` (hg19) | 766 | 585 | +1 `custom_Y_1` row |
| `refNumts.38.bed` (GRCh38-labelled) | 751 | 571 | 14 HSA_NumtS IDs absent vs hg19 |

The GRCh38-labelled file omits the following HSA_NumtS IDs relative to hg19:
`HSA_NumtS_009, HSA_NumtS_018, HSA_NumtS_019, HSA_NumtS_020, HSA_NumtS_021, HSA_NumtS_022, HSA_NumtS_023, HSA_NumtS_024, HSA_NumtS_025, HSA_NumtS_026, HSA_NumtS_027, HSA_NumtS_028, HSA_NumtS_029, HSA_NumtS_558`.

This means the GRCh38-labelled BED is a partial comparison resource, not a complete liftover. The hg19 BED is a useful downstream representation of RHNumtS.2, but neither BED should be mislabelled as the original hg18 XLS. The original XLS must remain a separately tracked source with its own coordinates.

## Full GRCh38.p14 assembly

NCBI assembly accession: `GCF_000001405.40`. Its full genomic FASTA and sequence report are distributed through the NCBI Datasets genome package. The full assembly was not downloaded into GitHub because it is a large external reference package; the repository records the accession and official download route in the manifest.

- Package: https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001405.40/
- Package documentation: https://www.ncbi.nlm.nih.gov/datasets/docs/v2/reference-docs/data-packages/genome/

## Evidence gates

| Gate | State |
|---|---|
| NC_012920.1 sequence file present | YES |
| NC_012920.1 direct NCBI full-byte comparison | NOT RUN |
| RHNumtS-derived hg19 BED present | YES |
| GRCh38-labelled RHNumtS BED present | YES, PARTIAL |
| Original RHNumtS.2 hg18 XLS present | NO |
| Full GRCh38.p14 genomic FASTA present | NO; remote NCBI package identified |
| MTRNR2L1–13 target sequence extraction | NOT RUN |
| Candidate sequence alignment | NOT RUN |
| NUMT exclusion | NOT PASSED |
| Genomic origin | U / HOLD |

A nuclear NUMT hit is a competing genomic template, not proof of expression. Absence from a reference catalogue does not exclude private or individual-specific NUMTs. Do not promote genomic origin based on these reference resources alone.

`UNKNOWN_SOURCE=HOLD` · `USER_PROVIDED!=VERIFIED` · `VERIFY_BEFORE_INTEGRATION` · `SIMULATION_ONLY`
