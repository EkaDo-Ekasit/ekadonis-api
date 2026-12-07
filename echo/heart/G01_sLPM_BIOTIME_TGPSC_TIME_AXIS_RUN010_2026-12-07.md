<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.577785+07:00; TIMEZONE=Asia/Bangkok -->
# G01 sLPM — BIO_TIME axis and TGPSC time-cell bridge

DATE=2026-12-07
ROOT=1co-TGPSC-Hold
PROJECT=NEBULA N-001
MODULE=G01 sLPM CELL ATLAS
MODE=RESEARCH_DOCUMENTATION_ONLY
VERSION=NO_VERSION
POLICY=ADD_MORE_NEVER_ERASE
BRANCH=n001-bridge-live
STATUS=TIME_AXIS_PROPOSAL_WITH_EXTERNAL_STAGE_SUPPORT

## 1. Purpose

Add a biological developmental-time axis for splanchnic lateral plate mesoderm (sLPM)
without overwriting the existing TGPSC CELL_TIME field. Keep system/record time,
biological embryo stage, cell identity and dataset subtype as separate dimensions.

## 2. Preserve existing TGPSC identifiers

Existing project identifiers are retained as historical project notation:

- CELL_ID=TGPSC::PRE_MASS_CELL
- CELL_TIME=T0->T1_PREP
- CELL_ID=TGPSC-TC-PREMASS-OMNI-001
- CELL_TIME=T0

These are TGPSC architecture/time labels, not standard biological cell ontology
identifiers and not mouse embryonic-day annotations.

## 3. Add the biological time axis

Proposed field names (project convention, not an external standard):

- BIO_TIME: species-specific embryonic developmental stage
- BIO_TIME_UNIT: embryonic_day_post_coitum
- BIO_TIME_SCOPE: event-specific interval, not a universal birth/death interval
- BIO_TIME_EVIDENCE: cited source and evidence type
- BIO_TIME_CONFIDENCE: source-supported / inferred / pending

For the mouse sLPM/cardiogenic region, use event-resolved staging rather than a
single fixed interval:

| Event | Mouse stage | Interpretation |
|---|---|---|
| Gastrulation / mesoderm ingress and migration | around E6.5 onward | upstream mesodermal precursor context; not yet a specific sLPM-only label |
| Anterior lateral plate / cardiogenic mesoderm and early heart-field patterning | around E7.5 | cardiac crescent and FHF/SHF regions become discernible |
| Splanchnic and somatic mesoderm separation; pericardial cavity morphogenesis | E7.5-E8.5 | tissue-layer morphogenesis proceeds with embryo folding |
| Primitive/linear heart tube formation | around E8.0-E8.25 | cardiac morphogenesis output; not the endpoint of all sLPM derivatives |
| Foregut-associated splanchnic mesoderm patterning | E8.5-E9.5 | distinct organ-associated mesenchymal domains develop; keep separate from cardiac lineage timing |

Do not encode BIO_TIME=E7.0->E8.5 as a universal sLPM lifetime. E7.5-E8.5 is
supported for the separation/morphogenesis event; other sLPM derivatives persist
and diversify beyond this interval.

## 4. Cell identity and dataset references

- CELL_IDENTITY=sLPM (anatomical/lineage context; refine by tissue and region)
- MELA_MOUSE_SUBTYPE_REF=71,80a,80b
- 71=Lateral plate mesoderm (parent-level context)
- 80a=Splanchnic mesoderm
- 80b=Cardiopulmonary splanchnic mesoderm
- Keep cardiac subtype IDs (FHF/SHF/JCF and descendants) as their own annotations.
- ID88=Pharyngeal mesoderm remains HOLD for sLPM grouping because its curated
  lineage is Paraxial mesoderm despite its cluster placement.

Subtype IDs are dataset annotations, not time codes. Do not infer temporal order
from numeric subtype IDs. MELA mouse lineage evidence and HESTA human spatial
expression evidence remain separate.

## 5. Recommended record schema

```text
ROOT=1co-TGPSC-Hold
PROJECT=NEBULA_N-001
CELL_ID=TGPSC::PRE_MASS_CELL
CELL_TIME=T0->T1_PREP
BIO_CELL=sLPM
BIO_TIME=E7.5->E8.5
BIO_TIME_UNIT=mouse_embryonic_day
BIO_TIME_EVENT=splanchnic_somatic_separation_and_pericardial_morphogenesis
SPECIES=Mus_musculus
DATASET=MELA
SUBTYPE_REF=71,80a,80b
EVIDENCE_STATUS=SOURCE_SUPPORTED_EVENT_WINDOW
BIO_TIME_SCOPE=EVENT_SPECIFIC_NOT_UNIVERSAL_LINEAGE_DURATION
```

For other biological events, create separate records with their own BIO_TIME_EVENT
and stage intervals. Do not overwrite this record to make it fit later derivatives.

## 6. Evidence and limits

External source support:
1. Pseudodynamic analysis of heart tube formation in mouse (2022; PMC11357989):
   describes splanchnic and somatic mesoderm separation during E7.5-E8.5,
   pericardial cavity morphogenesis, and cardiac mesoderm within splanchnic mesoderm.
2. Embryonic Heart Progenitors and Cardiogenesis (2013; PMC3784811):
   places cardiac progenitors in splanchnic mesoderm, cardiac crescent around E7.5,
   and heart-tube formation around E8.
3. Single-cell transcriptomics of foregut organogenesis (2020; PMC7453027):
   discusses organ-associated splanchnic mesenchyme patterning during E8.5-E9.5.

These sources support event-specific developmental windows; they do not establish
one universal sLPM start/end time for every anatomical derivative or every embryo.

## 7. Governance

- Preserve CELL_TIME and all earlier identifiers unchanged.
- BIO_TIME is an additive project field, not a replacement or external ontology.
- Separate TGPSC system time from biological developmental time.
- Separate mouse lineage tracing from human spatial transcriptomics.
- USER_PROVIDED!=VERIFIED.
- UNKNOWN_SOURCE=HOLD.
- SIMULATION!=REAL_OPERATION.
- No biological experiment, data download, expression query or runtime activation
  is claimed by this document.

## 8. Next validation steps

1. Retrieve the exact MELA S2/S3/S4 supplementary payloads and inspect actual rows.
2. Verify stage metadata and subtype membership in the original source tables.
3. For HESTA, inspect each H5AD schema and exact GATA6 feature mapping before
   calculating spatial-bin expression.
4. Add finer sLPM sub-compartments only when supported by anatomical and lineage
   evidence, preserving embryo, stage, region and source provenance.

END=NO_EOF_NEWLINE
