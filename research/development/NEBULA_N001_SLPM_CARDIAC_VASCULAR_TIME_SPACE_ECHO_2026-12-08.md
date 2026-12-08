# NEBULA N-001 — sLPM / Cardiac / Vascular / Mitochondrial Time-Space Echo

EVENT_ID: N001-SLPM-CARDIAC-VASCULAR-TIME-SPACE-001
RECORDED_AT: 2026-12-08T18:46:57.258+07:00
TIMEZONE: Asia/Bangkok
ROOT: 1co-TGPSC-Hold
PROJECT: NEBULA N-001
BRANCH: n001-bridge-live
VERSION: NO_VERSION
MODE: RESEARCH_ONLY / SIMULATION_ONLY
POLICY: ADD_MORE_NEVER_ERASE
LINEAGE: PRESERVE_ALL
VERIFY_BEFORE_INTEGRATION: TRUE
UNKNOWN_SOURCE: HOLD

## 1. Scope and new evidence

This addendum integrates the prior glucose × oxygen transport map with new
public research on splanchnic/foregut mesoderm, cardiopulmonary progenitors,
vascular lineage allocation, human cardiac spatial atlases, and perinatal
mitochondrial maturation.

It is a documentary research graph. It does not create a biological cell,
prove a new lineage, infer nucleotide coordinates, or activate a runtime.

## 2. Evidence-backed developmental links

1. **Foregut-associated splanchnic mesoderm / cardiopulmonary progenitors**
   A 2025 spatiotemporal lineage-tracing study labels Wnt2+ cardiopulmonary
   progenitors at mouse E8.5 and follows progeny over developmental time.
   Reported progeny include ventricular cardiomyocytes, lung mesodermal
   lineages, epicardial/pericardial and mesothelial populations. Wnt2/Isl1/
   Nkx2-5 expression is spatially described near posterior/venous-pole
   cardiac mesoderm extending into foregut splanchnic mesoderm.
   This is a specific Wnt2+ CPP lineage result, not proof that every sLPM
   cell shares the same fate.

2. **Lateral plate mesoderm to great-vessel endothelium**
   A 2013 study reports Nkx2.5+ lateral-plate progenitors contributing to
   pharyngeal arch artery endothelium, revealing a vasculogenic contribution
   from a heart-field-associated progenitor population. Keep this as a
   defined lineage result; do not generalize to all vascular endothelium.

3. **Human heart spatial organization**
   A 2025 Nature Genetics atlas profiles human hearts across PCW 5.5–14
   using spatial transcriptomics, single-cell RNA-seq and imaging validation.
   It resolves spatially organized cardiac cell states and niches. This
   supplies human spatial context, not a direct human lineage-tracing proof.

4. **Human ventricular spatial maturation**
   A 2026 Nature Communications study profiles human hearts at PCW 8, 9,
   10 and 15, reporting regional spatial compartments and endocardium-to-
   epicardium expression gradients, with increasing contractile/metabolic
   signatures and decreasing proliferative signatures. Spatial spots are
   multicellular units; do not treat every spot as a single cell.

5. **Mitochondrial / metabolic maturation**
   Cardiac maturation literature describes a developmental shift from
   fetal glycolytic/lactate-supported metabolism toward increased oxidative
   metabolism and fatty-acid oxidation after birth, alongside changes in
   mitochondrial abundance, organization and respiratory capacity. Oxygen,
   substrate availability, endocrine signals, workload and developmental
   state are interacting factors; oxygen alone is not a complete causal
   explanation.

## 3. Integrated graph — distinct but connected dimensions

- LINEAGE: splanchnic/foregut mesoderm → defined Wnt2+ cardiopulmonary
  progenitor population → context-specific cardiac, pulmonary, vascular,
  epicardial/pericardial and mesothelial progeny.
- VASCULAR: selected lateral-plate/heart-field progenitors → pharyngeal
  arch artery endothelial lineage; separately, endothelial/pericyte/smooth-
  muscle populations are represented in cardiopulmonary atlases.
- CARDIAC: cardiac progenitor states → regionally specified cardiomyocytes
  → fetal/postnatal maturation; retain chamber and anatomical region.
- TRANSPORT: systemic blood flow and microvascular delivery influence
  glucose and oxygen availability; distinguish perfusion, Hb-bound oxygen,
  cellular uptake and mitochondrial utilization.
- METABOLISM: glucose/lactate-supported fetal metabolism → increasing
  oxidative phosphorylation and fatty-acid use across perinatal maturation.
- TIME × SPACE: store developmental stage, sample, anatomical region,
  cell identity, assay, replicate and coordinate frame as separate fields.
  Do not align mouse E-stage with human PCW/Carnegie stage by numeric
  resemblance; require a justified developmental mapping.

## 4. Candidate marker and pathway panel — NOT coordinate claims

Candidate symbols for targeted lookup in the matching species/assembly:
- Foregut/splanchnic/CPP context: WNT2, ISL1, NKX2-5, GLI1, HOXB1.
- Cardiac progenitor / myocardium: ISL1, NKX2-5, GATA4, TBX5, MEF2C,
  HAND1, HAND2.
- Endothelial / vascular: PECAM1, CDH5, KDR, EMCN, ESAM, ENG, NOTCH1.
- Pericyte / mural / smooth muscle: PDGFRB, RGS5, CSPG4, ACTA2, TAGLN.
- Epicardial / mesothelial: WT1, TBX18, TCF21, UPK3B.
- Cardiomyocyte state / contractile: TNNT2, TNNI3, MYH6, MYH7, NPPA.
- Glucose / glycolysis / lactate: SLC2A1, SLC2A4, HK1, HK2, PFKM,
  PKM, LDHA, LDHB.
- Mitochondrial import / pyruvate / OXPHOS: MPC1, MPC2, PDHA1, CS,
  SDHA, NDUFS*, UQCRC*, COX*, ATP5F1*; resolve exact family members
  and annotation IDs before feature matching.
These symbols are search targets only. Expression, marker status, causal
function, genomic position, enhancer overlap and peak association each
require separate evidence.

## 5. Existing nucleotide audit — readback, not rerun

**Mouse / Mus musculus**
- Assembly: mm9 / NCBI37 / MGSCv37, NCBI accession GCF_000001635.18.
- RUN034 enhanced workflow #9: 41,063 peak intervals, 26,812 gene intervals,
  and 44,459 FANTOM5 enhancer intervals passed exact reference-slice checks.
- 4,194 peak–enhancer positional overlaps are calculated overlaps only.
- FOCS candidate enhancer–promoter rows: 47,971; exact enhancer-ID matches
  to the validated FANTOM5 IDs: 0. Candidate edges remain HOLD/non-causal.
- 1,004 historical JMJD3 MACS-only intervals remain HOLD.
- GSE126400 Day-5 CPC ISL1 ChIP coordinate convention remains unresolved;
  no intervals from that source are interpreted.
- RUN034 artifact: 16162886927; digest
  sha256:86e51337b8192315f5fbb300a0c037256dcc27b7916dbe5763f58612f6e149ea.
  Workflow: https://github.com/EkaDo-Ekasit/ekadonis-api/actions/runs/48047050790

**Human / Homo sapiens**
- HESTA GSE326326; sample GSM9629291; GRCh38.p12,
  NCBI accession GCF_000001405.38.
- RUN035: 35,421 H5AD features; 19,236 exact unambiguous feature-to-gene
  mappings passed exact reference-slice checks; 16,185 unmatched/ambiguous
  features remain HOLD. Both runs reproduced the same partial result.
- HESTA spatial RNA features do not supply enhancer or peak coordinates.
  No enhancer/peak locations are inferred from expression.
- RUN035 remains REPRODUCIBLE_PARTIAL, not full PASS.
  Workflow runs: 48048390929 and 48048398751.

**Species firewall**
- Mouse mm9 and human GRCh38.p12 remain separate.
- No cross-species coordinate join, no liftover, no orthology substitution
  for nucleotide coordinates.
- A human feature requires a human source interval and human assembly;
  a mouse feature requires a mouse source interval and mouse assembly.

## 6. Chromosome-room cross-link policy

Use RefSeq sequence accession + assembly + species + exact feature ID as the
genomic anchor. Repository paths and chromosome labels are not room IDs.
Existing chromosome-room IDs are NOT_INVENTORIED; do not invent them.
The accompanying TSV is a documentary relation map, not a populated
feature-coordinate table. Populate a feature edge only after source bytes,
source checksum, coordinate convention, exact reference slice, sample/time/
space metadata and independent review are available.

## 7. Required feature-level record schema

link_id | parent_ids | source_accession | source_file | source_sha256 |
species | assembly_accession | sequence_accession | coordinate_system |
start | end | strand | feature_type | feature_id | gene_or_transcript_id |
assay | sample_id | cell_type | lineage_evidence | stage | anatomical_region |
spatial_coordinates | evidence_class | reference_slice_sha256 | review_status

BED = 0-based half-open; GFF/GTF = 1-based closed. Preserve source values
and record any tested conversion separately. Overlap does not prove enhancer
activity, gene regulation or causality.

## 8. Unresolved gates

- Recover and audit exact source files, per-file SHA-256 and sample metadata.
- Resolve GSE126400 coordinate convention and 1,004 JMJD3 MACS-only rows.
- Materialize detailed mouse peak/enhancer/gene overlap rows into repository
  tables while retaining the Actions artifact as provenance.
- Investigate FOCS ID mismatch; do not promote 47,971 candidate links.
- Resolve 16,185 HESTA feature IDs or retain HOLD; no symbol-only coordinate
  mapping.
- Acquire assembly-matched human enhancer/peak sources before human regulatory
  nucleotide audit.
- Inventory actual chromosome-room IDs from repository evidence.
- Add independent review receipts for each biological cross-link.

## 9. Sources

- Wnt2+ cardiopulmonary progenitor lineage tracing (2025):
  https://pmc.ncbi.nlm.nih.gov/articles/PMC12103214/
- Multipotent cardiopulmonary progenitor (2013):
  https://www.nature.com/articles/nature12358
- Human heart spatiotemporal atlas (2025):
  https://www.nature.com/articles/s41588-025-02352-6
- Human ventricular spatial maturation atlas (2026):
  https://www.nature.com/articles/s41467-026-74476-0
- Cardiac maturation review (2024):
  https://pmc.ncbi.nlm.nih.gov/articles/PMC10923079/
- Perinatal mitochondrial metabolic role review (2026):
  https://pmc.ncbi.nlm.nih.gov/articles/PMC13094534/
- NKX2.5+ lateral plate progenitors and great-vessel vasculogenesis (2013):
  https://www.nature.com/articles/ncb2862

## 10. Execution boundary

Research and documentary cross-link only. No biological intervention, cell or
vesicle synthesis, device command, autonomous runtime, deployment, trade,
purchase, email send, playlist mutation or Supabase project creation occurred
as part of this research record. Human approval remains required for external
side effects.


## ADDITIVE UPDATE — N001-ECHO-SLPM-CARDIAC-METABOLIC-20261208-02 (2026-12-08T18:59:52.100+07:00)
- Added mouse WNT2+ CPP lineage dataset GSE267719 / PRJNA1112451 (E8.5 lineage label, later developmental progeny; assembly not established on GEO series page, HOLD).
- Added 2026 human cardiac multiome/spatial atlas: PRJEB121250 (snATAC multiome; paper reports 167,022 ATAC-QC nuclei and 508,040 union peaks), PRJEB76689 and E-MTAB-17440 (spatial data). Article reports human reference packages GRCh38-2020-A and GRCh38-3.0.0 depending on assay/preparation.
- Added GSE240137 mouse comparator using mm10-2020-A; this remains separate from existing mm9.
- Published peak count is not a feature-coordinate validation. No peak BED/intervals were ingested or reference-slice checked in this update. No new nucleotide coordinates asserted.
- Neither the new scRNA lineage data nor spatial atlas directly measures myocardial blood flow, glucose flux, oxygen delivery or ATP flux. These remain separate physiological evidence layers.
