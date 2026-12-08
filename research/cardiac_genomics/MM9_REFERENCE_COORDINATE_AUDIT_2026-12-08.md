# MM9 Reference Coordinate Audit — 2026-12-08

Status: **PASS for assembly contig and interval-bound checks**  
Branch: `n001-bridge-live`  
Workflow: [N001 public cardiac GEO refresh](https://github.com/EkaDo-Ekasit/ekadonis-api/actions/runs/48014808661)  
Audit run: `48014808661`  
Artifact: `n001-cardiac-geo-refresh-36` (ID `16147221492`)  
Artifact ZIP SHA-256: `cf249ad950e526c8fbe8be53386570b33a7c0317faf90618d99dde7d8b6625b6`

## Scope

Validated every interval in the generated public GEO peak-coordinate tables against the UCSC **mm9** reference chromosome-size manifest (mm9 = July 2007 / NCBI Build 37 / GRCm37).

Biological strata remain separate:
- Day-5 CPC: GSE81815 ATAC-seq, paired only at the gene-annotation level with GSE126401 RNA-seq.
- Day-7 EB: GSE79699 ISL1/JMJD3 ChIP-seq, compared with the GSE79700 condition-level RNA table.

## Results

| Input | Records checked | Pass | Unknown contig | Invalid / out of bounds |
|---|---:|---:|---:|---:|
| GEO BED-like peak table | 41,063 | 41,063 | 0 | 0 |
| MACS XLS peak table | 15,638 | 15,638 | 0 | 0 |
| **Total** | **56,701** | **56,701** | **0** | **0** |

Quality gate: **PASS** — all 56,701 intervals map to a named mm9 contig and fall within that contig's reference length under the declared coordinate convention.

### Coordinate conventions

- GEO BED records: 0-based, half-open `[start, end)`.
- MACS XLS records: 1-based, closed `[start, end]`; converted for comparison to BED as `[start - 1, end)`.
- Original start/end values remain preserved in the source tables. Normalized coordinates are additional audit columns only.
- No liftover to mm10/mm39 was performed.

### MACS XLS ↔ PeakAnalyzer BED reconciliation

| Day-7 assay | MACS XLS | PeakAnalyzer BED | Exact matches after documented conversion | MACS-only |
|---|---:|---:|---:|---:|
| ISL1 ChIP | 2,499 | 2,499 | 2,499 | 0 |
| JMJD3 ChIP | 13,139 | 12,135 | 12,135 | 1,004 |

The 1,004 JMJD3 MACS XLS intervals without a PeakAnalyzer BED counterpart are retained as **unmatched source records**. They all pass mm9 contig/bounds checks; this does not prove why the two processed representations differ.

## Files added to the generated report set

- `reports/cardiac_genomics/mm9_reference_coordinate_audit.tsv` — row-level result for all 56,701 intervals.
- `reports/cardiac_genomics/mm9_reference_coordinate_audit.json` — summary, reference manifest digest, coordinate rules, reconciliation and limitations.
- `tools/validate_cardiac_mm9_coordinates.py` — reproducible validation script.
- `.github/workflows/n001-cardiac-geo-refresh.yml` — runs the validator after public GEO download and before report commit.

Reference manifest:
- URL: https://hgdownload.soe.ucsc.edu/goldenPath/mm9/bigZips/mm9.chrom.sizes
- SHA-256: `5737a0a2a5eb712bba0e33565e8d6f2c68c9b89bcfa992dc22da0c8def5e8dce`
- Bytes: 584
- Contigs: 35

## Interpretation limits

This run validates **assembly identity at the contig-name and coordinate-bound level**. It does not perform base-by-base alignment of each peak sequence against FASTA/2bit, validate the original read mapping, or establish that an interval is biologically functional. Annotation-to-gene links remain candidate associations, not causal evidence. Day-5 CPC and Day-7 EB are not pooled or cross-paired.

## Published and reference sources

1. Wang et al. (2016), *Nucleic Acids Research*, “ISL1 and JMJD3 synergistically control cardiac differentiation of embryonic stem cells.” https://doi.org/10.1093/nar/gkw301
2. Gao et al. / Dobreva et al. (2019), *Cell Research*, “Pioneering function of Isl1 in the epigenetic control of cardiomyocyte cell fate.” https://doi.org/10.1038/s41422-019-0168-1
3. NCBI GEO GSE81815 (Day-5 CPC ATAC-seq): https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
4. NCBI GEO GSE126401 (Day-5 CPC RNA-seq): https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126401
5. NCBI GEO GSE79699 (Day-7 EB ChIP-seq): https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79699
6. NCBI GEO GSE79700 (Day-7 EB RNA-seq): https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79700
7. UCSC BED coordinate definition: https://genome.ucsc.edu/FAQ/FAQformat.html
8. MACS XLS coordinate definition: https://macs3-project.github.io/MACS/docs/callpeakxls.html
9. UCSC mm9 assembly chromosome FASTA archive: https://hgdownload.soe.ucsc.edu/goldenPath/mm9/chromosomes/

Append-only research record. No source data, prior lineage, or earlier report was overwritten.
