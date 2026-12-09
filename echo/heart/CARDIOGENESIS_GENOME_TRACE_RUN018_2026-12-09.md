<!-- TIME_CELL_EVENT=G01-TC-018; TIME_CELL_SEQUENCE=RUN018; LOCAL_DATE=2026-12-09; TIMEZONE=Asia/Bangkok -->
# CARDIOGENESIS GENOME TRACE — TEMPORAL AND LINEAGE EVIDENCE MAP

- ROOT=1co-TGPSC-Hold
- PROJECT=NEBULA N-001
- ROOM=echo/heart
- RECORD_ID=G01-TC-018-CARDIOGENESIS-GENOME-TRACE
- VERSION=NO_VERSION
- MODE=RESEARCH_ONLY; SIMULATION_ONLY
- BRANCH=n001-bridge-live
- PARENT=G01-TC-017 / CARDIAC_REGULATORY_NETWORK_ISL1_NKX2_5_GATA4_BAF_RUN017_2026-12-09.md
- POLICY=ADD_MORE_NEVER_ERASE
- METHOD=EXTERNAL_LITERATURE_REVIEW + INTERNAL_HEART_ROOM_RECONCILIATION
- RAW_DATA_REANALYSIS=NOT_PERFORMED

## 1. Research question

How do genomic programs unfold in time and space from gastrulation through mesoderm, cardiac specification, first/second heart fields, heart tube, chamber formation and specialized cardiac lineages? Which measurements distinguish lineage ancestry, cell state, gene regulation and anatomical outcome?

## 2. Core conclusion

Cardiogenesis is a branching, spatiotemporal gene-regulatory process, not a single linear cascade. The same gene can be expressed in more than one lineage, and expression alone does not prove ancestry or necessity. Track each gene by species, developmental stage, anatomical region, cell state, assay and perturbation.

## 3. Developmental sequence — working framework

### Stage A — Gastrulation and mesoderm competence
Candidate upstream signals and regulators: WNT/beta-catenin, NODAL/TGF-beta, BMP, EOMES, TBXT (Brachyury), MIXL1 and FOXH1. Their levels and spatial domains help pattern mesoderm. WNT effects are stage-dependent: early canonical WNT supports mesoderm induction; later cardiac differentiation often requires a change in WNT activity. Do not encode WNT as simply always-on or always-off.

Primary trace question: which cells become mesoderm, and which acquire anterior/lateral cardiac competence?

### Stage B — Pre-cardiac mesoderm and MESP1 pulse
MESP1 is a transient early cardiac mesoderm regulator/marker, downstream of early mesoderm programs. It is present in progenitors contributing to both FHF and SHF. Track MESP1 with TBXT/EOMES, KDR/FLK1, PDGFRA and spatial context; do not use MESP1 alone as proof of a committed cardiomyocyte fate.

### Stage C — Chromatin priming and cardiac specification
Candidate regulatory layer: SMARCD3/BAF60C and SMARCA4/BRG1-containing BAF/SWI-SNF complexes; GATA4, NKX2-5, GATA6, ISL1, TBX5 and MEF2C emerge in context-dependent combinations. Distinguish the ATPase catalytic subunit SMARCA4 from regulatory SMARCD3. The presence of either does not by itself prove a specific enhancer is active.

### Stage D — Heart-field allocation
FHF-associated program: TBX5, HCN4, HAND1 and shared factors including GATA4/NKX2-5/MEF2C. FHF contributes strongly to the initial heart tube and left-ventricular myocardium, with additional atrial/septal contributions.
SHF-associated program: transient ISL1, TBX1, FGF8, FGF10, SIX2 and HAND2; SHF progenitors remain proliferative and add cells at arterial and venous poles, contributing to right ventricle, outflow tract and atrial structures.
These are enriched signatures, not exclusive binary labels. ISL1 is not a universal SHF-only marker.

### Stage E — Heart tube, looping, chamber and septal morphogenesis
Shared cardiac TF network: NKX2-5, GATA4/6, TBX5, MEF2C, TBX20, HAND1/2, SRF and myocardin-related programs. Regional patterning and signals (BMP, FGF, SHH, WNT, retinoic acid, NOTCH) shape chamber, inflow/outflow and septal development. Track anatomical location and developmental stage; a gene's expression in the heart does not identify its precise structural role.

### Stage F — Differentiated cardiac lineages
Myocardial contractile program: TNNT2, TNNI3, ACTC1, TTN, MYH6, MYH7, MYL2/MYL7, ACTN2 and related sarcomeric genes.
Endocardial/endothelial program: KDR, PECAM1, CDH5, NFATC1 and context-specific NOTCH/BMP targets.
Epicardial/fibroblast program: WT1, TBX18, TCF21, ALDH1A2 and extracellular-matrix genes; verify exact cell state and species.
Neural crest contribution: SOX10, FOXD3, TFAP2A and lineage-traced neural crest derivatives, especially outflow tract/aortic arch contexts.
Conduction system: HCN4, TBX3, TBX18, SHOX2, ISL1, NKX2-5, IRX3/IRX5 and GJA5; pacemaker and working myocardium have distinct, region-specific programs.

## 4. Gene-by-gene tracking matrix — hypotheses to audit, not a completed expression analysis

| Gene/module | Developmental window / role to test | Required evidence |
| TBXT, EOMES | early mesoderm induction; upstream of MESP1 program | stage-matched RNA + protein/localization + perturbation |
| MESP1 | transient pre-cardiac mesoderm regulator | lineage tracing + time-resolved RNA + perturbation |
| SMARCD3 | early chromatin/remodeling; cardiac progenitor enhancer competence | ChIP/CUT&Tag, ATAC, perturbation, enhancer function |
| SMARCA4 | BAF ATPase/chromatin remodeling | occupancy, complex composition, ATAC, perturbation |
| GATA4/GATA6 | cardiac specification and cooperative regulatory network | occupancy, co-occupancy, perturbation, enhancer assays |
| NKX2-5 | cardiac progenitor and myocardial regulatory program | occupancy, RNA, lineage and loss-of-function |
| ISL1 | progenitor/SHF-associated and selected conduction/other lineages | stage/region-specific lineage tracing, ChIP, ATAC, perturbation |
| TBX5 | FHF-enriched program; chamber/septal and conduction roles | regional expression, occupancy, perturbation |
| TBX1, FGF8, FGF10 | SHF/pharyngeal progenitor growth and outflow development | spatial RNA/protein, perturbation, lineage contribution |
| HAND1, HAND2, MEF2C, TBX20 | chamber/myocardial differentiation and regional patterning | expression + occupancy + perturbation + anatomical phenotype |
| TTN, TNNT2, ACTC1, MYH6/MYH7 | sarcomere assembly and myocardial maturation | RNA/protein, isoform-aware assays, sarcomere phenotype |
| HCN4, TBX3, TBX18, SHOX2, IRX3, GJA5 | conduction/pacemaker regional specification | spatial/single-cell RNA, electrophysiology, lineage and perturbation |
| NFATC1, NOTCH1, SOX9 | endocardial/endocardial-cushion and valve development | spatial expression, signaling readouts, lineage, perturbation |
| WT1, TBX18, TCF21 | epicardial and epicardium-derived lineages | lineage tracing + spatial expression + fate assays |
| SOX10, FOXD3, TFAP2A | cardiac neural crest derivatives | lineage tracing and anatomical contribution; expression alone insufficient |

This table is a prioritization framework. It does not assert that every listed gene is active at every stage or that each proposed edge is causal.

## 5. How to track the genome rigorously

For every sample and gene, capture:
SPECIES; STRAIN/GENETIC_BACKGROUND; DEVELOPMENTAL_STAGE (mouse E-day or human Carnegie stage/post-conception week); ANATOMICAL_REGION; CELL_TYPE/STATE; DONOR/EMBRYO_ID; REPLICATE; GENE_ID_AND_SYMBOL; ASSAY; NORMALIZATION; DETECTION_FRACTION; SPATIAL_COORDINATE; LINEAGE_LABEL; PERTURBATION; CONTROL; EFFECT_SIZE; SOURCE_ACCESSION; DOI/PMID; LIMITATION.

Recommended evidence layers:
1. Lineage ancestry: inducible genetic lineage tracing / heritable barcodes (not pseudotime).
2. Cell state: scRNA-seq or snRNA-seq; use pseudobulk by embryo/donor and cell state to avoid treating cells as independent biological replicates.
3. Spatial location: spatial transcriptomics / in situ hybridization / imaging.
4. Chromatin: ATAC-seq/DNase-seq for accessibility; ChIP-seq/CUT&Tag for factor/histone occupancy.
5. Regulatory linkage: enhancer perturbation (CRISPRi/a or deletion), reporter/transgenic assay, and target-gene response.
6. Causality: timed and lineage-restricted perturbation, rescue where possible, anatomical and functional phenotype.
7. Human translation: compare human and model-organism evidence separately before cross-species mapping.

Pseudotime orders transcriptionally similar cells; it does not prove actual ancestry or clock time. RNA velocity is model-dependent and is not lineage tracing. Co-expression is not direct regulation. ChIP peak overlap is not proof of a stable protein complex. ATAC accessibility is not proof of transcription. A reporter is not necessarily endogenous-locus function.

## 6. Dataset strategy already available in the heart-room archive

MELA (mouse): 16 embryos, E7.5–E10.0 in half-day steps, >1.4 million cells, lineage trees plus transcriptional profiles. This is particularly valuable because it couples cell state to lineage ancestry. Inspect embryo/replicate and lineage metadata before extracting cardiac subsets. Official portal: https://mela.wi.mit.edu/ ; download: https://mela.wi.mit.edu/download/ ; Cell 2026 DOI: 10.1016/j.cell.2026.09.050.

Human fetal spatial atlas: Lázár et al., Nature Genetics (2025), post-conception weeks 5.5–14; 36 hearts, 69,114 spatial spots, 76,991 isolated cells, 150 transcripts by in-situ sequencing; 23 spatial compartments, 11 primary cell types and 72 fine-grained cell states. It is powerful for spatial anatomy and cell-state mapping but is later than gastrulation and cannot by itself reconstruct early lineage ancestry. Article: https://www.nature.com/articles/s41588-025-02352-6 ; PMID 41162788.

Earlier heart-room HESTA/MELA source intake remains metadata-only until raw/processed files are actually downloaded and audited. Do not claim counts, expression trends or gene enrichment without running the analysis.

## 7. Literature ledger

R01 Reactome Cardiogenesis, reviewed human pathway summary, stable ID R-HSA-9733709: https://reactome.org/content/detail/R-HSA-9733709
R02 Genetic Networks Governing Heart Development (2014): https://pmc.ncbi.nlm.nih.gov/articles/PMC4208705/
R03 Early patterning and specification of cardiac progenitors in gastrulating mesoderm (2015): https://pmc.ncbi.nlm.nih.gov/articles/PMC4356145/
R04 Genetic and epigenetic regulation of cardiomyocytes in development, regeneration and disease (2018): https://pmc.ncbi.nlm.nih.gov/articles/PMC6307883/
R05 The molecular mechanisms of cardiac development and related diseases (2024): https://pmc.ncbi.nlm.nih.gov/articles/PMC11666744/
R06 Spatiotemporal gene expression and cellular dynamics of the developing human heart (2025), PMID 41162788: https://www.nature.com/articles/s41588-025-02352-6
R07 Comprehensive perturbation of transcription factors in human cardiomyocytes, PMID 41446109; reports perturbation of 1,983 TFs and 981 putative enhancers in a human stem-cell cardiomyocyte differentiation system: https://pubmed.ncbi.nlm.nih.gov/41446109/
R08 MELA lineage atlas, Colgan et al., Cell 2026, DOI 10.1016/j.cell.2026.09.050: https://mela.wi.mit.edu/

## 8. Next research gates

A. Obtain exact sample/assay metadata for MELA heart and cardiac mesoderm populations.
B. Build a stage × lineage × gene matrix, keeping FHF, SHF, endocardial, epicardial, neural crest and conduction lineages separate.
C. Add source-level gene-to-enhancer links only where occupancy and perturbation evidence exist.
D. Compare mouse E7.5–E10.0 with human early embryonic datasets cautiously; human PCW5.5+ atlas is not a direct substitute for gastrulation.
E. Run gene-by-gene analysis only after the data payload and sample metadata are verified.

## 9. Integrity

- RUN015–RUN017 preserved; this record is additive.
- Literature synthesis only; no raw data downloaded or reanalyzed in this run.
- No experiment, clinical validation, diagnosis, treatment advice, live synchronization, deployment or provider-wide fanout.
- VERSION=NO_VERSION; ADD_MORE_NEVER_ERASE=TRUE; VERIFY_BEFORE_INTEGRATION=TRUE.
- USER_PROVIDED!=VERIFIED; UNKNOWN_SOURCE=HOLD; PDPA_ZERO_STORE=TRUE.
- Clinical validation is not established.

END_OF_RECORD=G01-TC-018
