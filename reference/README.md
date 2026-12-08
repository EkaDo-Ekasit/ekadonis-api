# N001 reference sequence and RHNumtS.2 resources

All files are preserved as research inputs. The source copies and build labels are recorded in `REFERENCE_SEQUENCE_AND_RHNUMTS2_MANIFEST.json`.

## Files
- `NC_012920.1.fasta`: human mitochondrial rCRS reference sequence, 16,569 bp. Contains the historical `N` placeholder at position 3107.
- `RHNUMTS2_hg19_refNumts.bed`: upstream `refNumts.bed` (hg19/GRCh37), 766 HSA HSP records plus one extra `custom_Y_1` row.
- `RHNUMTS2_GRCh38_candidate_refNumts.38.bed`: upstream `refNumts.38.bed`, 751 HSA HSP records and 571 distinct HSA_NumtS IDs. Fourteen HSA_NumtS IDs present in the hg19 file are absent here; this is not a complete conversion.
- The original RHNumtS.2 hg18 XLS workbook is **not** included; retrieval remains pending.
- The complete GRCh38.p14 genomic FASTA is not included; use NCBI Datasets accession `GCF_000001405.40` and retain its package checksum/sequence report.

## Provenance
- NCBI rCRS record: https://www.ncbi.nlm.nih.gov/nuccore/NC_012920.1?report=fasta
- Sequence mirror source (pinned commit): https://github.com/mcelrjo/AgInformatics/blob/e114d2455ddbf439bfcca9328fd1c6dd1fcca8fe/otherFiles/NC_012920.1.fasta
- RHNumtS.2 original paper and supplement: https://link.springer.com/article/10.1186/1471-2164-12-517
- RHNumtS-derived hg19 and GRCh38-labelled BEDs: https://github.com/mills-lab/dinumt

## Interpretation
The RHNumtS.2 paper describes 766 HSP fragments assembled into 585 NUMT loci on hg18. A later hg19 BED is available in the upstream dinumt repository. The GRCh38-labelled BED there contains fewer records and 14 fewer HSA_NumtS IDs than the hg19 BED, so it must not be treated as a complete RHNumtS.2 liftover.

These files are reference resources, not alignment results. No NUMT exclusion has passed. No-hit in a reference catalogue cannot exclude private or individual-specific NUMTs.
