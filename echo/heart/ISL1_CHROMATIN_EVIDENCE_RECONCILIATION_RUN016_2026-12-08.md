<!-- TIME_CELL_EVENT=G01-TC-016; TIME_CELL_SEQUENCE=RUN016; LOCAL_TIME=2026-12-08T04:17:06+07:00; UTC_TIME=2026-12-07T21:17:06Z; TIMEZONE=Asia/Bangkok -->
# ECHO SYMPHONY RESEARCH ADDENDUM
## ISL1 / CHROMATIN / CPC / SHF — Evidence Reconciliation RUN016

- ROOT=1co-TGPSC-Hold
- PROJECT=NEBULA N-001
- SYSTEM=ARAYA_TIMECELL_WORKSTATION
- ROOM=echo/heart
- TIME_CELL=ARAYA-TC-000016
- EVENT=G01-TC-016
- SEQUENCE=RUN016
- SPEC_VERSION=NO_VERSION
- MODE=RESEARCH_ONLY; SIMULATION_ONLY
- BRANCH=n001-bridge-live
- PARENT=G01-TC-015 / ISL1_CHROMATIN_REMODELING_CARDIAC_FATE_RUN015_2026-12-08.md
- METHOD=EXTERNAL_PUBLIC_SOURCE_REVIEW + INTERNAL_GITHUB_TREE_AND_FILE_REVIEW
- EXECUTION=NO_CODE_OR_BIOLOGICAL_EXPERIMENT_RUN
- DATA_REANALYSIS=NOT_PERFORMED
- SOURCE_COUNT_USER_REPORTED=36
- SOURCE_RECORDS_REVIEWED_THIS_RUN=18 (articles, GEO series and dataset metadata; not 18 independent primary papers)
- STATUS=EVIDENCE_RECONCILIATION_APPEND_ONLY

## 1. Symphony scope and internal inventory

External review covered primary literature, PubMed/PMC, NCBI GEO and dataset metadata.
Internal review covered repository `EkaDo-Ekasit/ekadonis-api`, branch `n001-bridge-live`, including the recursive Git tree and the existing heart-room research, room-index and Symphony documents.

The branch tree returned 1,096 tracked file entries at inspection time. The relevant heart/research/symphony records were inspected selectively; this is not a claim that all 1,096 files or every repository in the account were reviewed or rewritten.

The existing architecture specifies:
DISCOVER -> PERMISSION -> CAPTURE -> PRESERVE -> NORMALIZE -> VALIDATE -> ANALYZE -> EXPORT -> AUDIT.

This event is a bounded public-literature reconciliation. It is not an always-on service, live cross-platform synchronization, or an instruction to execute biomedical experiments.

## 2. Critical correction to RUN015 dataset mapping

RUN015's source ledger assigned GSE126398 to ATAC-seq and described GSE126400 as an embryo Isl1 ChIP-seq set. That mapping is incorrect and is superseded by this addendum; the original RUN015 file remains preserved.

Correct public GEO mapping within the Cordero et al. 2019 study:
- GSE80383 = SuperSeries for the Isl1 chromatin/fate study.
- GSE81815 = CPC_ATAC-seq.
- GSE110436 = E8.75 embryo ATAC-seq.
- GSE126398 = Isl1 ChIP-seq in E8.25-E9.0 anterior embryo tissue.
- GSE126400 = Isl1 ChIP-seq in day-5 ESC-derived cardiac progenitors.
- GSE126401 = Isl1 RNA-seq.
- GSE126403 = RNA-seq of E10.5 right ventricle/outflow tract from Isl1 hypomorphic and control embryos.
- GSE126406 = E8.75 embryo Isl1 RNA-seq.
- GSE80382 = Baf60c RNA-seq.

Important: a GEO Series title/summary can repeat the parent paper's abstract; use each Series' own Overall design, experiment type, samples and supplementary-file metadata to identify the assay. Do not infer assay type from the shared abstract alone.

## 3. Mechanistic reconciliation

### 3.1 Isl1 pioneer activity
Cordero et al. (2019) supports Isl1 binding to compacted/nucleosomal DNA and a pioneer-like role in cardiac progenitor chromatin programming. The nucleosome EMSA was an in-vitro assay using a selected Ttn promoter DNA probe. This is not proof that Isl1 alone opens every closed locus in vivo.

### 3.2 Brg1/Smarca4 and Baf60c/Smarcd3 relationship
The 2019 paper reports:
- Isl1 co-immunoprecipitates with Brg1 and Baf60c in ESC-derived CPCs.
- Isl1 and Brg1 show genomic co-occupancy at a substantial fraction of Isl1-bound genes.
- Isl1 knockdown reduces Brg1 occupancy at tested Isl1-bound sequences.
- Baf60c depletion does NOT abolish the Isl1–Brg1 association in the reported co-IP comparison.
- Baf60c is a component of the broader Brg1-based SWI/SNF/BAF program and is important for subsets of Isl1-associated cardiac target programs, but it should not be described as the required physical bridge connecting Isl1 to Brg1.

Therefore use the following corrected model:
ISL1 <-> BRG1 association / co-occupancy (supported in tested contexts);
ISL1 and BAF60C cooperate within a cardiac chromatin-remodeling program;
BAF60C is not demonstrated to be the necessary mediator of ISL1–BRG1 binding.

### 3.3 Temporal priming / epigenetic memory
The 2019 study supports early Isl1 occupancy at CPC regulatory loci and at cardiomyocyte structural/function genes before their strong later expression. Describe this as permissive chromatin priming consistent with epigenetic memory, not as proof of a permanently inherited chromatin state at every listed gene.

Candidate structural genes from the study/supplied synthesis (including Ttn, Ryr2, Mybpc3, Mlc1v, Tpm1 and Tmod1) require locus-by-locus confirmation in the relevant ChIP/ATAC/RNA data before asserting identical direct regulation or timing.

### 3.4 Feed-forward network
Isl1-associated changes in accessibility/expression of SWI/SNF components, including Smarcd3 and Smarca4, are consistent with reinforcement of the chromatin-remodeling program. A strict direct promoter-to-gene feed-forward loop requires locus-specific occupancy and perturbation evidence. Keep the strong causal-loop label provisional until those details are verified.

### 3.5 Isl1–Nkx2-5 and Fgf10
Watanabe et al. (2012) identifies a 1.7-kb intronic Fgf10 regulatory element with overlapping Isl1/Nkx2-5 homeodomain sites; EMSA showed dose-dependent competition on tested oligos, and in-vivo ChIP patterns differed between anterior SHF and myocardium.
The approximately five-fold Nkx2-5 difference is a stage/context-specific observation reported for the tested SHF versus differentiated myocardium, not a universal ratio for all CPC populations.
The 2023 human hiPSC-derived cardiac progenitor study found extensive ISL1 co-occupancy with NKX2.5 and/or GATA4; NKX2.5 loss redistributed ISL1 binding. Therefore the network can exhibit both competition at particular motifs and cooperative/context-dependent occupancy at other loci.

## 4. Clinical and reprogramming boundary

Developmental genetic models support the importance of Isl1/Brg1/BAF programs in heart morphogenesis. Do not attribute every named human congenital condition (PTA, VSD, ASD, TOF) to this single molecular axis without condition-specific human genetic/functional evidence.

Direct fibroblast-to-cardiomyocyte reprogramming was reported with defined factor combinations such as Gata4/Mef2c/Tbx5 (GMT) in experimental models. This does not establish Isl1 alone as a validated reprogramming treatment or prove clinical efficacy. The 2019 Isl1 chromatin paper supplies a mechanistic rationale, not a therapeutic protocol.

## 5. Public source ledger — 18 reviewed records

R01 — Cordero et al. (2019), Pioneering function of Isl1 in the epigenetic control of cardiomyocyte cell fate, Cell Research.
https://www.nature.com/articles/s41422-019-0168-1
Primary mechanistic paper; mouse developmental models, EMSA, ChIP, ATAC/RNA-seq, perturbations.

R02 — PubMed record for R01, PMID 31024170.
https://pubmed.ncbi.nlm.nih.gov/31024170/
Bibliographic identity/abstract cross-check; not a separate independent study.

R03 — GEO GSE80383 SuperSeries.
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE80383
Parent dataset record linking component series.

R04 — GEO GSE81815, CPC_ATAC-seq.
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
Cardiac progenitor chromatin accessibility data.

R05 — GEO GSE110436, E8.75 embryo ATAC-seq.
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110436
Embryonic ATAC-seq component.

R06 — GEO GSE126398, ISL1 embryo ChIP-seq.
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126398
E8.25-E9.0 anterior embryo Isl1 occupancy.

R07 — GEO GSE126400, ISL1 CPC ChIP-seq.
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
Day-5 ESC-derived cardiac progenitor Isl1 occupancy.

R08 — GEO GSE126401, Isl1 RNA-seq.
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126401
RNA-seq series associated with the 2019 study.

R09 — GEO GSE126403, Isl1 hypomorphic E10.5 RNA-seq.
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126403
Right ventricle/outflow tract samples.

R10 — GEO GSE126406, Isl1 E8.75 RNA-seq.
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126406
Embryonic RNA-seq series.

R11 — GEO GSE80382, Baf60c RNA-seq.
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE80382
Baf60c perturbation expression data.

R12 — Watanabe et al. (2012), Fgf10 gene regulation in the second heart field by Tbx1, Nkx2-5, and Islet1.
https://pmc.ncbi.nlm.nih.gov/articles/PMC3494960/
Primary evidence for the Fgf10 1.7-kb enhancer and tested Isl1/Nkx2-5 motif competition.

R13 — Maven et al. (2023), The multi-lineage transcription factor ISL1 controls cardiomyocyte cell fate through interaction with NKX2.5, Stem Cell Reports.
https://pubmed.ncbi.nlm.nih.gov/37863045/
Human hiPSC-derived cardiac progenitor occupancy and perturbation study.

R14 — GEO GSE195474.
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE195474
SuperSeries for human ISL1/NKX2.5 occupancy study.

R15 — GEO GSE195476.
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE195476
Human ISL1/NKX2.5 expression/occupancy-related component; inspect subseries metadata before selecting assay.

R16 — GEO GSE223339.
https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE223339
Human hiPSC-derived CP/MNP single-cell RNA-seq perturbation dataset.

R17 — Isl1/Ldb1 genome organization study (2015), PMID 26321200.
https://pubmed.ncbi.nlm.nih.gov/26321200/
Supports Isl1/Ldb1 regulation and long-range enhancer-promoter interactions at cardiac progenitor loci; distinct mechanism from the Brg1/Baf60c model.

R18 — Ieda et al. (2010), Direct Reprogramming of Fibroblasts into Functional Cardiomyocytes by Defined Factors.
https://pmc.ncbi.nlm.nih.gov/articles/PMC2919844/
Supports GMT-based experimental reprogramming; does not support Isl1-alone therapeutic claims.

Supplementary review:
Spotlight on Isl1: A Key Player in Cardiovascular Development and Diseases (2021).
https://pmc.ncbi.nlm.nih.gov/articles/PMC8656156/
Use as secondary synthesis, not as a substitute for primary experiments.

## 6. Source-count integrity

The user-reported “36 sources” is retained as a reported count, not as a verified bibliography. This run independently checked 18 source records/endpoints, including duplicate/cross-reference and dataset records; these are not 18 independent primary papers. The remaining 18 cannot be identified without the exact list. No source has been invented to fill the count.

## 7. Internal system findings and write scope

- Existing RUN015 record is preserved unchanged; this addendum corrects its GEO assay mapping.
- Relevant internal records reviewed: heart-room research index, README, room layer mirrors, NPC universal echo record, plugin Symphony records, root Heart Room Symphony, cardiac simulation documentation and Echo room index.
- This update should be linked from heart-room indexes and the root Heart Room Symphony index.
- Unrelated software, hardware firmware, docking runners, other research rooms, and personal/account data are out of scope for this cardiac literature update.
- No main branch modification, workflow activation, code execution, raw-data download, or external write is authorized by this research event.

## 8. Time-Cell governance

TIME_CELL_EVENT=G01-TC-016
TIME_CELL_SEQUENCE=RUN016
CELL_ID=ARAYA-TC-000016
TIMEZONE=Asia/Bangkok
AUTO_TRANSFER=FALSE
AUTO_EXECUTION=FALSE
LIVE_SYNC=NOT_ESTABLISHED
SOURCE_VERIFICATION=PER_RECORD
USER_PROVIDED!=VERIFIED
UNKNOWN_SOURCE=HOLD
VERIFY_BEFORE_INTEGRATION=TRUE
ADD_MORE_NEVER_ERASE=TRUE
CLINICAL_USE=NOT_AUTHORIZED
END_OF_RECORD=G01-TC-016
