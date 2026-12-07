# RUN027 — ISL1 ChIP–ATAC–RNA cross-assay integration

**Scope:** public, published mouse datasets on the mm9 reference; processed-data integration only.  
**Branch:** `n001-bridge-live` (append-only; `main` untouched).  
**Execution truth:** this commit installs a GitHub Actions workflow. An artifact exists only after a successful Actions run and artifact upload are visible in GitHub.

## Data-source register

| Role | Accession / samples | Biological context | Assembly | Interpretation |
|---|---|---|---|---|
| ISL1 ChIP | GSE126400; GSM3597783 input, GSM3597784–785 IP | Day-5 mouse ESC-derived CPC | mm9 | Two ISL1 IP replicates; published peak TXT schema must be inspected before accepting coordinates |
| ISL1 ChIP | GSE79699; GSM2101276 ISL1, GSM2101275 input | Day-7 mESC-derived cardiac embryoid bodies | mm9 | Published BED is 0-based, half-open; XLS/MACS table is retained as schema evidence, not silently converted |
| Embryonic ISL1 ChIP | GSE126398; GSM3597759 IP, GSM3597760 input | E8.25–E9.0 anterior embryo | mm9 | One IP only; descriptive/exploratory, no replicate reproducibility claim |
| CPC ATAC | GSE81815 | Day-5 CPC | mm9 | Archive-derived BED peaks/tracks are selected only when member names and BED structure support the assignment |
| Embryonic ATAC | GSE110436; WT GSM2991263–1265, Isl1 KO GSM2991266–1268, Brg1 KO GSM2991260–1262 | E8.75 embryo, 6 somites | mm9 | Distinct specimens/assay; developmental-stage contextual comparison, not matched same-cell measurements |
| CPC RNA | GSE126401; control GSM3597786–7787, Isl1 KD GSM3597788–7789 | Day-5 CPC | mm9 | Differential-expression table is used only if found and parsed with explicit gene and fold-change fields |
| Embryonic RNA | GSE126406; Isl1 KO GSM3597834–7837, WT GSM3597838–7841 | E8.75 embryo | mm9 | Separate bulk RNA cohort; use only as context-level gene-expression evidence |

The GSE80383 super-series includes GSE81815, GSE110436, GSE126400, GSE126401 and GSE126406. GSE126398 is a related but separately archived embryo ChIP series. Do not collapse Day-5 CPC, Day-7 EB and E8.25–E9.0/E8.75 embryo contexts into a single longitudinal trajectory.

## Coordinate acceptance rules

- Only files explicitly parsed as BED are accepted as 0-based, half-open intervals.
- GSE126400 TXT and any non-BED table are schema-audited and held until the source's coordinate convention is established.
- UCSC mm9 refGene nearest-TSS is an association label only; it is not enhancer-to-gene proof.
- ChIP–ATAC overlap is calculated only for accepted BED intervals within the same biological context and mm9 assembly.
- RNA is joined only by a nearest-TSS gene symbol when both sides have explicit identifiers. The result is a candidate association, not causal regulation.
- No coordinate liftover or cross-species merging is performed.

## Workflow outputs

Expected artifact `isl1-integrated-run027` contains:
- `SOURCE_MANIFEST_RUN027.tsv` — source URL, downloaded file and SHA-256 where download succeeds
- `COORDINATE_AUDIT_RUN027.tsv` — accepted vs held coordinate schemas
- `CHIP_ATAC_OVERLAP_RUN027.tsv` — same-context BED interval overlaps
- `PEAK_RNA_NEAREST_TSS_RUN027.tsv` — nearest-TSS/RNA joins with explicit non-causal status
- `RUN027_STATUS.json` — counts, context boundaries and limitations

## Explicit non-claims

- This is not raw FASTQ/SRA re-alignment or de-novo peak calling.
- No peak-to-gene causal control is established.
- No new wet-lab or clinical validation is performed.
- Missing files, unsupported schemas, and failed downloads remain HOLD; no substitute values are invented.
- GSE126398 has one ISL1 IP and cannot support biological replicate reproducibility.

## Published references and public data

- Cordero et al. 2019, *Cell Research*, DOI: 10.1038/s41422-019-0168-1, PMID: 31024170.
- Wang et al. 2016, *Nucleic Acids Research*, DOI: 10.1093/nar/gkw301, PMID: 27105846.
- Jia et al. 2018, *Nature Communications*, DOI: 10.1038/s41467-018-07307-6, PRJEB23303.
- GEO: GSE80383, GSE81815, GSE110436, GSE126398, GSE126400, GSE126401, GSE126406, GSE79699.
