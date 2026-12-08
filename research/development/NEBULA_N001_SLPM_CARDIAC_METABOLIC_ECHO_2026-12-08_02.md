# N001-ECHO-SLPM-CARDIAC-METABOLIC-20261208-02 — Additive Research Echo

RECORDED_AT=2026-12-08T18:59:19.983+07:00
PROJECT=NEBULA N-001
ROOT=1co-TGPSC-Hold
BRANCH=n001-bridge-live
MODE=RESEARCH_ONLY|SIMULATION_ONLY
VERSION=NO_VERSION
PARENT_EVENT=N001-SLPM-CARDIAC-VASCULAR-TIME-SPACE-001
POLICY=ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION=TRUE
UNKNOWN_SOURCE=HOLD

## 1. New external evidence integrated

### A. Mouse WNT2+ cardiopulmonary progenitor lineage dataset
- GEO: GSE267719; BioProject: PRJNA1112451; public since 2025-02-19; GEO update 2025-06-04.
- Organism: Mus musculus.
- Wnt2-CreERT2 lineage-labelled EYFP progeny; label at E8.5 and sample across developmental stages including E10.5, E12.5, E17.0 and E17.5; 12 GEO samples.
- Supplementary H5AD: GSE267719_adata_geo.h5ad (~1.0 GB); raw sequencing in SRA.
- GEO record classifies this as expression profiling/scRNA-seq, not an ATAC peak-coordinate dataset.
- GEO page does not establish a reference assembly for the H5AD feature intervals. Assembly and exact feature provenance remain HOLD until file-level metadata and source bytes are inspected.
- Biological interpretation: lineage tracing supports a Wnt2+ cardiopulmonary progenitor contribution to cardiac and lung mesodermal lineages. It does not establish that every sLPM cell has the same fate. The study discusses that Wnt2+ anterior lateral plate mesoderm may mark progenitors that subsequently separate into SHF cardiac mesoderm and splanchnic mesoderm; additional clonal/barcode evidence is needed to resolve the exact ancestry.

### B. New 2026 human heart multiome and spatial atlas
- Nature 2026: “Dynamics of human cardiogenesis and its disruption in trisomy 21”, DOI 10.1038/s41586-026-11125-y.
- Human fetal hearts span 4–20 post-conception weeks (PCW); integrated scRNA/snRNA, paired snATAC-seq and spatial transcriptomics.
- 167,022 nuclei from 11 hearts passed ATAC quality control; cell-type union reported 508,040 chromatin-accessibility peaks; paper reports 66% overlap with ENCODE candidate cis-regulatory elements v3 using >100 bp overlap.
- Raw single-nucleus multiome/ATAC data: ENA PRJEB121250.
- Visium SD/HD: ENA PRJEB76689; ArrayExpress E-MTAB-17440.
- Article reports mapping to 10x human references GRCh38-2020-A (multiome / FFPE contexts) and GRCh38-3.0.0 (OCT Visium context). These are recorded as reference-package identifiers, not silently equated to NCBI GRCh38.p12.
- The article's reported peak count is publication metadata, not a NEBULA nucleotide validation result. No 508,040 peak intervals were ingested or reference-slice validated in this update.
- The spatial atlas resolves cell niches and ventricular transmural gradients; spatial spot/cell context is not equivalent to direct human lineage tracing.

### C. Separate mouse comparator in the 2026 human atlas
- GSE240137 mouse scRNA-seq is reported in the article and mapped using refdata-gex-mm10-2020-A.
- Keep mm10 reference package separate from existing MELA mm9 records. No liftover, cross-assembly coordinate join or inferred coordinate equivalence.

### D. Mitochondrial maturation and transport context
- Perinatal cardiac development literature describes a fetal-to-postnatal metabolic transition with mitochondrial maturation, influenced by oxygen and substrate availability alongside workload, endocrine and developmental signals.
- This is a synthesis/review layer. It does not establish oxygen as the sole causal driver.
- New spatial/multiome datasets provide cell-state, chromatin and tissue-context information; they do not directly measure in-vivo myocardial perfusion, glucose flux, O2 delivery, VO2 or ATP flux. Keep measured blood flow and substrate flux as separate evidence requirements.

## 2. Integrated graph — edge types remain explicit

- Wnt2+ CPP lineage trace (mouse) → selected cardiac/lung mesodermal progeny: lineage evidence.
- Lateral-plate/heart-field progenitor → pharyngeal arch artery endothelium: context-specific vascular lineage evidence from the cited mouse/zebrafish study.
- Human fetal cardiac cell states ↔ anatomical niches / ventricular transmural axis: spatial transcriptomic and multiome evidence, not lineage tracing.
- Fetal cardiomyocyte state → postnatal oxidative/mitochondrial maturation: developmental literature synthesis, not a single-dataset causal edge.
- Glucose transport × O2 content/delivery × blood flow × cell uptake × mitochondrial utilization: physiological integration; do not collapse into a single proxy or infer from SpO2 alone.

## 3. Species and assembly firewall

- Existing MELA mouse RUN034: Mus musculus / mm9 / GCF_000001635.18.
- WNT2 CPP GSE267719: Mus musculus; assembly not established from GEO series page; HOLD until source-file metadata confirms it.
- 2026 article mouse comparator GSE240137: Mus musculus / 10x refdata-gex-mm10-2020-A. Keep separate from mm9.
- Existing HESTA: Homo sapiens / GRCh38.p12 / GCF_000001405.38.
- 2026 human multiome: Homo sapiens / GRCh38-2020-A (10x reference package).
- 2026 spatial OCT: Homo sapiens / GRCh38-3.0.0 (10x reference package).
- Do not equate reference packages solely by shared “GRCh38” label. Require exact FASTA checksum, contig set, annotation release and source coordinate conventions before any cross-dataset feature join.
- No mouse↔human coordinate joins, no liftover, no orthology-based coordinate substitution.

## 4. Nucleotide validation status

No new gene, enhancer or peak nucleotide coordinates were validated in this update. The 508,040 human peaks are a published count, not a verified interval list in this repository. GSE267719 is scRNA/lineage-tracing data and does not itself provide ATAC peak intervals in the GEO record.

Existing audits remain unchanged:
- Mouse mm9 RUN034: 41,063 peaks, 26,812 genes and 44,459 FANTOM5 enhancers passed exact reference-slice checks; 4,194 peak-enhancer positional overlaps. FOCS: 47,971 candidate links, 0 exact enhancer-ID matches (HOLD/non-causal).
- Human HESTA RUN035: 19,236 exact gene-feature matches passed reference-slice checks; 16,185 ambiguous/unmatched remain HOLD. No enhancer/peak coordinates inferred from HESTA spatial RNA.
- GSE126400 coordinate convention and 1,004 JMJD3 MACS-only intervals remain HOLD.

## 5. New artifacts

- `research/development/NEBULA_N001_EXTERNAL_DATASET_INTAKE_2026-12-08.tsv`: accession, organism, modality, time, space and assembly/reference intake ledger.
- `research/development/NEBULA_N001_NUCLEOTIDE_COORDINATE_VALIDATION_GATE_2026-12-08.md`: strict per-feature nucleotide validation requirements.
- Prior documentary lineage/time/space matrix remains a conceptual evidence graph; this addendum adds dataset edges without inventing feature coordinates.

## 6. Source links
- GSE267719: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE267719
- PRJNA1112451: https://www.ncbi.nlm.nih.gov/bioproject/PRJNA1112451
- WNT2+ CPP lineage atlas: https://pmc.ncbi.nlm.nih.gov/articles/PMC12103214/
- Human 2026 cardiogenesis multiome atlas: https://www.nature.com/articles/s41586-026-11125-y
- Human atlas PMC record: https://pmc.ncbi.nlm.nih.gov/articles/PMC13716840/
- Human ventricular spatial maturation: https://www.nature.com/articles/s41467-026-74476-0
- Human spatiotemporal heart atlas 2025: https://www.nature.com/articles/s41588-025-02352-6
- Perinatal mitochondrial review 2026: https://doi.org/10.1002/EXP.20240414
- NKX2.5+ lateral plate progenitors and great-vessel vasculogenesis: https://www.nature.com/articles/ncb2862

## 7. Execution boundary
Research and repository documentation only. No biological action, wet-lab work, autonomous runtime, cross-species join, trade, email send, playlist mutation, travel booking, Slack post or Supabase project creation occurred.
