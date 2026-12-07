# ISL1 cardiac chromatin — public and published evidence register RUN027

Status: literature-derived evidence; not a new experimental result. Genome build and biological context remain dataset-specific.

## 1. Cordero et al. 2019 — ISL1 pioneer-like chromatin regulation
- Publication: *Cell Research* 29, 486–501; PMID 31024170; DOI 10.1038/s41422-019-0168-1.
- Public data: GSE126398 (E8.25–E9.0 anterior embryo ISL1 ChIP; one IP GSM3597759 and one input GSM3597760), GSE126400 (Day-5 mouse CPC ISL1 ChIP; two IP replicates GSM3597784/785 and input GSM3597783), GSE110436 (E8.75 embryo ATAC; WT GSM2991263–65, Isl1 KO GSM2991266–68, Brg1 KO GSM2991260–62), GSE81815 (Day-5 CPC ATAC), GSE126401 (Day-5 CPC RNA), GSE126406 (E8.75 embryo RNA).
- The study reports ISL1 association with compacted chromatin and collaboration with BRG1/BAF60C SWI/SNF machinery. ATAC accessibility at ISL1-bound sites decreases after Isl1 or Brg1 loss. Reported overlap of all ATAC peaks between embryo and ESC-derived CPC was 73%, rising to 93% for promoter-proximal regions (TSS ±10 kb).
- Interpretation: supports pioneer-like activity and chromatin remodeling in these tested cardiac progenitor contexts. It does not justify universal genome-wide opening at every ISL1 motif or a direct peak→gene causal assignment.

## 2. Wang et al. 2016 — ISL1/JMJD3 and H3K27me3
- Publication: *Nucleic Acids Research* 44, 6741–6755; PMID 27105846; DOI 10.1093/nar/gkw301.
- Public data: GSE79699 / GSE79701; Day-7 mouse embryonic-stem-cell-derived cardiac embryoid bodies. GSM2101276 ISL1 ChIP, GSM2101275 input, GSM2101277 JMJD3 ChIP; mm9.
- GEO describes Bowtie2 mm9 alignment, two biological replicates merged, MACS 1.4.2, p-value 1E-05, and PeakAnalyzer annotation. Published BED and MACS XLS are distinct processed coordinate products; only BED is accepted as 0-based half-open by the RUN027 importer.
- Paper reports ISL1/JMJD3 co-occupancy and ChIP/re-ChIP validation at MYOCD and MEF2C enhancers, and reports ISL1-dependent JMJD3 recruitment. These are strong locus-specific evidence, but causal status in this archive remains NOT_ESTABLISHED absent direct enhancer perturbation plus expression readout in the same model.

## 3. Jia et al. 2018 — CPC transition states and accessibility/RNA
- Publication: *Nature Communications* 9, 4877; PMID 30451828; DOI 10.1038/s41467-018-07307-6; data PRJEB23303.
- Mouse CPCs were profiled across E7.5–E9.5 using scRNA-seq and ATAC-seq, with additional bulk RNA/ATAC and perturbation comparisons.
- Reported 87.5% of differential accessibility peaks were distal (>5 kb from TSS); promoter-proximal accessibility and expression were correlated in the tested comparisons. The study's accessibility-expression pairing is a useful model for multi-omic integration, but correlation does not prove accessibility temporally precedes transcription or establish a specific enhancer target without locus-level validation.

## 4. Maven et al. 2023 — lineage-specific human ISL1 occupancy
- Publication: *Stem Cell Reports* 18, 2138–2153; PMID 37863045; DOI 10.1016/j.stemcr.2023.09.014.
- Public data: GSE195476 / GSE223339; human iPSC-derived day-6 cardiac progenitors and day-18 motor neuron progenitors.
- Triplicate ISL1 ChIP-seq identified 4,715 CP peaks and 10,767 MNP peaks, with 227 shared. More than 60% of CP ISL1 peaks overlapped NKX2.5. NKX2.5 loss redistributed ISL1 occupancy, including increased occupancy at TBX5 in that perturbation context.
- Keep human hg38/lineage-specific data separate from mouse mm9. TBX5 occupancy after NKX2.5 loss is perturbation-specific and is not a WT universal ISL1 target.

## 5. Coordinate and integration guardrails
- BED_0_BASED_HALF_OPEN is accepted only for files explicitly identified and parsed as BED.
- MACS XLS and GEO TXT coordinates require source-specific convention verification before conversion. Never silently assume 1-based inclusive or 0-based half-open.
- Nearest TSS is a proximity association only. Stronger enhancer→gene evidence requires promoter contact, validated regulatory mapping, or locus perturbation/rescue.
- ChIP–ATAC interval overlap is meaningful only for the same assembly and compatible cell context. Day-5 CPC, Day-7 mESC cardiac EB, and E8.25–E9.0/E8.75 embryo remain separate contexts.
- RNA expression changes are joined only within a matching biological context; cross-context matches remain HOLD.
- No raw FASTQ/SRA re-alignment, de-novo peak calling, wet-lab validation, or clinical validation is claimed by this evidence register.

## Public source URLs
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126398
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110436
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126401
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126406
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE79699
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE195476
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE223339
