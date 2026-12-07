<!-- TIME_CELL_EVENT=G01-TC-015; TIME_CELL_SEQUENCE=RUN015; LOCAL_TIME=2026-12-08T04:14:27+07:00; UTC_TIME=2026-12-07T21:14:27Z; TIMEZONE=Asia/Bangkok -->
# ISL1–CHROMATIN REMODELING–CARDIAC FATE
## G01 BIO GENOME | Time-Cell Research Record

- ROOT: 1co-TGPSC-Hold
- PROJECT: NEBULA N-001
- ROOM: echo/heart
- RECORD_ID: G01-TC-015-ISL1-CHROMATIN
- TIME_CELL: ARAYA-TC-000015
- SEQUENCE: RUN015
- SPEC_VERSION: NO_VERSION
- MODE: RESEARCH_ONLY / SIMULATION_ONLY
- CREATED_LOCAL: 2026-12-08T04:14:27+07:00
- CREATED_UTC: 2026-12-07T21:14:27Z
- BRANCH: n001-bridge-live
- PARENT: HEART-RESEARCH-UPDATE-001.md; NPC-UNIVERSAL-ECHO-001.md
- SOURCE_STATUS: MIXED_VERIFIED_PUBLIC_SOURCES_AND_USER_PROVIDED_SYNTHESIS
- INTEGRATION: APPEND_ONLY
- EXECUTION: NOT_REQUESTED
- CLINICAL_VALIDATION: NOT_ESTABLISHED

## 0. Evidence handling

This record separates (A) claims supported by retrieved primary/public sources, (B) interpretation, and (C) claims requiring additional validation. The user-provided synthesis is preserved as a research lead, not treated wholesale as independently verified.

Reported source count: 36 (user/context supplied; individual 36-item bibliography was not supplied in this request).
Independently reviewed source records in this update: 7.
Do not label 36 sources as verified or integrated until their exact citations, versions, and source identities are supplied and checked.

## 1. Core mechanism — Isl1 as a pioneer factor

The 2019 Cordero et al. study reports that Isl1 binds compacted/nucleosomal DNA and helps shape the chromatin landscape of cardiac progenitor cells (CPCs). In vitro EMSA used an Isl1-motif-containing fragment from the Ttn promoter. Recombinant Isl1 bound free Ttn DNA and the same DNA assembled into nucleosomes with similar apparent binding in the assay. Nkx2.5 bound free Ttn DNA but did not bind the nucleosome-assembled probe in the reported comparison.

Interpretation boundary:
- This is a defined in-vitro biochemical result at the selected Ttn probe; it does not prove Isl1 opens every closed genomic locus in vivo.
- Pioneer activity is context-, sequence-, chromatin-, and cofactor-dependent.
- Isl1 binding is an initiating/priming step; productive gene activation also depends on remodelers and the surrounding transcription-factor network.

## 2. SWI/SNF remodeling — Brg1/Smarca4 and Baf60c/Smarcd3

The 2019 study supports cooperation between Isl1 and the Brg1-Baf60c-based SWI/SNF/BAF complex in cardiac lineage chromatin remodeling. Brg1 is the ATP-dependent catalytic subunit; Baf60c is a cardiac-enriched regulatory subunit. Loss/depletion of Isl1, Brg1, or Baf60c was associated with reduced accessibility at relevant Isl1 target regions and impaired cardiac differentiation/developmental programs.

Interpretation boundary:
- ATAC-seq measures chromatin accessibility; it is not itself a direct measurement of physical Isl1–Brg1 binding at every locus.
- Reduced Brg1 occupancy/accessibility after Isl1 loss should be tied to the relevant assay and locus, not generalized to all chromatin.
- SWI/SNF composition changes across developmental stages; Baf60c is not interchangeable with every BAF subunit.

## 3. Epigenetic priming and temporal memory

The study reports Isl1 occupancy at CPC regulatory genes and at structural/contractile cardiomyocyte genes before those structural genes become highly expressed in differentiated cardiomyocytes. This supports a permissive/primed chromatin model: early occupancy and remodeling may prepare loci for later activation after Isl1 expression declines.

Candidate CPC network reported in the supplied synthesis includes Myocd, Mef2c, Hand2, Gata4/5, Baf60c, Fgf10, Wnt2/5/11, Tgfb2 and Jag1.
Candidate structural/function genes include Ttn, Ryr2, Mybpc3, Mlc1v, Tpm1 and Tmod1.

These lists are research targets, not a claim that every listed gene has identical direct regulation, effect size, or timing. Verify each locus against the original ChIP-seq, RNA-seq, ATAC-seq and supplementary tables before gene-by-gene causal annotation.

## 4. Feed-forward reinforcement

The 2019 study reports changes in accessibility/expression of multiple SWI/SNF components, including Smarcd3/Baf60c and Smarca4/Brg1, in Isl1-deficient contexts. This is consistent with a reinforcing feed-forward architecture in which Isl1 helps maintain the chromatin-remodeling machinery needed for its downstream program.

Do not overstate this as a fully quantified positive-feedback loop without checking the exact promoter/enhancer occupancy, perturbation, and rescue evidence for Smarcd3 in the source figures and supplementary data.

## 5. Isl1–Nkx2-5 transition and Fgf10 enhancer

Watanabe et al. (2012) characterized a 1.7-kb intronic Fgf10 regulatory element active in the anterior second heart field (SHF). Isl1 and Nkx2-5 recognize overlapping homeodomain sites and EMSA experiments showed competition at these sites. The in-vivo pattern differs by developmental context: Isl1 occupancy was detected in anterior SHF, while strong Nkx2-5 binding was observed in myocardium.

A separate 2018 single-cell RNA-seq/ATAC-seq study described CPC transition states and chromatin accessibility programs dependent on Isl1 and Nkx2-5.

Important correction:
- Do not encode a universal “Nkx2-5 is exactly five-fold lower in all SHF CPCs” rule unless a specific quantitative source, stage, cell population, and assay are attached.
- Do not reduce the transition to simple mutually exclusive competition everywhere. The 2023 human hiPSC-derived cardiac progenitor study found extensive ISL1 co-occupancy with NKX2.5 and/or GATA4 and showed that NKX2.5 affects ISL1 genomic localization. Context-dependent cooperation and competition can both occur.

## 6. Disease relevance and translational boundary

Disruption of Isl1/Brg1/BAF-related developmental programs is relevant to congenital heart morphogenesis in experimental models. The primary studies support developmental roles and model phenotypes; they do not establish that one Isl1–Brg1–Baf60c mechanism is the direct cause of every named human condition (PTA, VSD, ASD, TOF).

Direct cardiac reprogramming:
- Pioneer-factor biology provides a mechanistic rationale for studying chromatin priming in reprogramming.
- The cited Isl1 chromatin study is not proof that Isl1 alone converts adult fibroblasts into fully mature, functional cardiomyocytes.
- Any proposed reprogramming cocktail, delivery method, efficacy, safety, or therapeutic use remains RESEARCH_ONLY / HOLD pending independent evidence.

## 7. Evidence ledger

E01 — Cordero et al., 2019, “Pioneering function of Isl1 in the epigenetic control of cardiomyocyte cell fate,” Cell Research. DOI: 10.1038/s41422-019-0168-1.
https://www.nature.com/articles/s41422-019-0168-1
Supports Isl1 pioneer-factor model, nucleosomal Ttn EMSA, Isl1/Brg1-Baf60c cooperation, and epigenetic priming.

E02 — NCBI PubMed record for E01.
https://pubmed.ncbi.nlm.nih.gov/31024170/
Abstract and bibliographic identity cross-check for E01.

E03 — GEO GSE126398.
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126398
ATAC-seq series associated with the Isl1 chromatin study; dataset existence/metadata only, not a new reanalysis in this record.

E04 — GEO GSE126400.
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
Isl1 ChIP-seq profiles in E8.25–E9.0 anterior embryo samples; metadata inspected, raw data not reprocessed here.

E05 — Watanabe et al., 2012, “Fibroblast growth factor 10 gene regulation in the second heart field by Tbx1, Nkx2-5, and Islet1 reveals a genetic switch for down-regulation in the myocardium.”
https://pubmed.ncbi.nlm.nih.gov/23093675/
Supports the Fgf10 1.7-kb enhancer and Isl1/Nkx2-5 overlapping-site competition.

E06 — Single cell RNA-seq and ATAC-seq analysis of cardiac progenitor cell transition states and lineage settlement (2018).
https://pubmed.ncbi.nlm.nih.gov/30451828/
Supports CPC transition-state and chromatin-accessibility context.

E07 — “The multi-lineage transcription factor ISL1 controls cardiomyocyte cell fate through interaction with NKX2.5” (2023).
https://pubmed.ncbi.nlm.nih.gov/37863045/
Human hiPSC-derived cardiac progenitor evidence for ISL1/NKX2.5 co-occupancy and context-dependent genomic localization.

## 8. Data status and next research actions

- No raw sequencing files were downloaded or reanalyzed as part of this GitHub archival update.
- No new ATAC-seq, ChIP-seq, RNA-seq, EMSA, docking, or wet-lab experiment was run.
- Next: inspect E01 supplementary figures/tables; map each candidate gene to exact genomic region and assay; retrieve GEO metadata and raw/processed availability; separate mouse embryo, mouse ESC-derived CPC, and human hiPSC evidence.
- For any clinical or translational claim, require independent human evidence and functional validation.

## 9. Time-Cell event and governance

TIME_CELL_EVENT=G01-TC-015
TIME_CELL_SEQUENCE=RUN015
CELL_ID=ARAYA-TC-000015
TIME_AXIS=UTC_AND_ASIA_BANGKOK
EVENT_KIND=RESEARCH_RECORD_APPEND
PAYLOAD_KIND=PUBLIC_RESEARCH_METADATA_AND_SYNTHESIS
AUTO_TRANSFER=FALSE
AUTO_EXECUTION=FALSE
LIVE_SYNC=NOT_ESTABLISHED
USER_PROVIDED!=INDEPENDENTLY_VERIFIED
UNKNOWN_SOURCE=HOLD
VERIFY_BEFORE_INTEGRATION=TRUE
ADD_MORE_NEVER_ERASE=TRUE
CLINICAL_USE=NOT_AUTHORIZED
END_OF_RECORD=G01-TC-015
