<!-- ECHO_EVENT=NEBULA-HEART-TIME-UPGRADE-2026-12-08; TIMEZONE=Asia/Bangkok -->
# NEBULA Heart & Time Symphony — System Upgrade Board
DATE=2026-12-08
ROOT=1co-TGPSC-Hold
PROJECT=NEBULA N-001
SUBPROJECT=NEBULA-HEART-ECHO
MODE=RESEARCH_ONLY / SIMULATION_ONLY
VERSION=NO_VERSION
POLICY=ADD_MORE_NEVER_ERASE
BRANCH=n001-bridge-live
MAIN=UNTOUCHED

## 1. Scope
Additive specification joining internal archive inventory, public biological
research, species-specific evidence, genomic coordinate QC, cross-chromosome
knowledge edges, temporal event receipts and authorized external actions.
This is not proof of autonomous background execution or synchronization.

## 2. Internal inventory reconciled
Observed on the canonical GitHub branch:
- G01 cardiac intake, HESTA/MELA registers and sLPM research.
- G01 Echo Symphony addendum and cardiac biology board update.
- RUN030 temporal context and RUN033 raw-read reproduction workflow.
- TIME-CELL ECHO VESICLE schema, offline ledger, tests and CI workflow.
- System-wide chromosome cross-link and temporal Echo specification.
Existing records are preserved; this update is additive. Main remains untouched.

## 3. External evidence refresh
### MELA — Mus musculus
Official MELA download page lists per-embryo H5TD expression counts, cell
metadata and lineage trees; combined CSVs for cell metadata, lineage characters,
spatial scores, UMAP and scVI; and supplementary Tables S2 cell subtypes/markers,
S3 E9.5 pairwise linkage, S4 fate-restricted clades and S5 gene programs.
Colgan et al., Cell 2026, DOI 10.1016/j.cell.2026.09.050.
The files are publicly listed but their raw bytes were not downloaded and
recomputed in this pass. Exact-byte checksums, schemas and row-level claims
remain PENDING until actual files are ingested and inspected.

### HESTA / GSE326326 — Homo sapiens
Direct GEO records confirm:
- GSM9629291: CS12-13, Embryo1, Section2; Homo sapiens; Stereo-seq;
  GRCh38.p12; HESTA.h5ad, GEF and histology listed.
- GSM9629316: CS14-15, Embryo3, Section1; Homo sapiens; Stereo-seq;
  GRCh38.p12; HESTA.h5ad, GEF and histology listed.
- GSM9629326: CS17, Embryo1, Section6; Homo sapiens; Stereo-seq;
  GRCh38.p12; HESTA.h5ad, GEF and histology listed.
GSM9629326 is a confirmed CS17 example; do not substitute it for GSM9629329
without checking that exact accession. GEO metadata says raw data are not
provided for these sample records. H5AD/GEF contents were not downloaded or
queried in this pass.

### Human heart spatial maturation
Nature Communications 2026, DOI 10.1038/s41467-026-74476-0, reports spatial
transcriptomics of developing human hearts, 30 sections spanning 8–15
post-conception weeks, with anatomically coherent compartments. This supports
spatial-patterning/maturation analysis, not lineage tracing.

## 4. Species firewall
MELA=Mus musculus
HESTA=Homo sapiens
MOUSE_TO_HUMAN=ORTHOLOGY_OR_HYPOTHESIS_ONLY
UNLABELLED_CROSS_SPECIES_MERGE=FORBIDDEN
Do not equate mouse E-stage with human Carnegie/post-conception stage without
a documented staging model. Spatial co-expression or adjacency is not proof
of common ancestry. Lineage tracing and spatial transcriptomics are distinct.

## 5. Cross-linked biological graph
Create separate source-labelled nodes and typed edges for:
- sLPM / anterior splanchnic mesoderm.
- First Heart Field (FHF) and Second Heart Field (SHF).
- Cardiac progenitors and cardiomyocyte differentiation.
- Endocardial and endothelial populations.
- Vascular development, coronary mural-cell/fibroblast and epicardial routes.
- Cardiomyocyte contractile maturation and mitochondrial maturation.
- Glucose utilization, oxygen availability and blood-flow context.
Each edge must state whether it is direct lineage, spatial association,
transcriptional similarity, temporal association, perturbation-supported
regulation or hypothesis. Glucose × O2 × Blood Flow are measured covariates,
not assumed causal edges. Mitochondrial maturation requires stage-matched
functional or molecular evidence.

## 6. Gene / enhancer / peak nucleotide gate
No nucleotide-level verification until source file and exact build are present.
Required: organism, assembly, FASTA checksum, chromosome, start, end, strand,
coordinate convention, feature ID, assay, sample, replicate, stage, tissue,
summit where applicable, gene annotation release, transcript/TSS, motif
evidence where claimed, overlap calculation, liftover chain and QC, tool
versions/parameters, input/output checksums and reviewer receipt.
ATAC accessibility, TF motif, ChIP occupancy, RNA expression and causal
enhancer function are distinct claims. Peak-to-gene association is a candidate
until supported by perturbation or a validated regulatory assay.
Current status=HOLD. RUN033's recorded FASTQ transport failure occurred before
checksum/alignment/peak calling; it is not biological evidence.

## 7. Proposed missing data model
A draft PostgreSQL schema is stored at:
supabase/schema/nebula_heart_echo_proposed.sql
It defines source records, biological entities, typed cross-links, genomic
features, temporal Echo events and external-action receipts. It has not been
applied to Supabase.

## 8. Supabase pre-creation quote
Proposed project=nebula-heart-echo
Proposed region=ap-southeast-1 (Singapore)
Organization inventory=one existing linked organization returned.
Observed project quote=USD 0/month (monthly recurrence).
No project has been created. Quote may change; repeat immediately before
creation. Obtain owner's explicit confirmation of organization and quoted
price before project creation.

## 9. External service capability / action receipts
- GitHub: additive documentation and proposed schema on n001-bridge-live;
  main untouched.
- Supabase: organization inventory and project quote inspected; project held
  pending final organization/cost confirmation.
- Slack: workspace inventory returned no available workspace; no channel or
  message destination could be selected; no post sent.
- Apple Music: catalog search is available; no playlist-write operation is
  exposed in this session. Spotify playlist tools are unavailable.
- Binance: market overview is read-only. Snapshot returned market cap
  $1.74T (+0.51%), 24h volume $76.0B (reported change -17.85%) and Fear &
  Greed index 4 (Extreme Fear). No trade operation is exposed; no order placed.
  This is a provider snapshot, not investment advice.
- Flight Network / Trip.com: search tools exist. No route/date was supplied,
  so no itinerary was searched or booked.
- Gmail / Outlook: search and draft/send tools exist; no destination/message
  was specified, so no email was sent.
- Data: no connected dataset/workspace binding established in this pass.
- Tarot: three-card reading interface opened; interpretation awaits user draw.

## 10. Biological spatial maps are not travel maps
Spatial heart atlases can create embryo/heart coordinate maps, expression
maps, cell-neighborhood graphs and lineage-development trajectories. They
cannot replace roads, airports, flight schedules, travel times or places.
Real travel requires independent geographic and transport data.

## 11. Temporal Echo ordering
Append events in deterministic order:
1. INTERNAL_INVENTORY
2. EXTERNAL_SOURCE_DISCOVERY
3. SOURCE_METADATA_CHECK
4. RAW_PAYLOAD_INGESTION
5. SPECIES_STAGE_FIREWALL
6. GENOMIC_COORDINATE_QC
7. CROSS_LINK_CANDIDATES
8. GP_INTEGRITY_REVIEW
9. OWNER_PERMISSION
10. DESTINATION_WRITE
11. READBACK_RECEIPT
Retain source event time, ingestion time, timezone and stable idempotency key.
Late arrivals append with original event time; never rewrite old events.
An Echo event is a data record, not an autonomous real-time process.

## 12. Open gates
- MELA S2-S5 exact bytes and row-level audit: PENDING.
- HESTA H5AD/GEF exact bytes and feature query: PENDING.
- HESTA GSM9629329 exact accession metadata: PENDING.
- Stage-matched mitochondrial maturation evidence: PENDING.
- Genomic peak/enhancer nucleotide validation: HOLD.
- Supabase project: HOLD for final organization/cost confirmation.
- Slack post: HOLD for connected workspace/channel.
- Playlist creation: unavailable in current connector capabilities.
- Trade execution: unavailable; market-data read-only.
- Travel itinerary: HOLD until actual origin, destination and dates supplied.

## 13. Governance
ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION
USER_PROVIDED != VERIFIED
UNKNOWN_SOURCE = HOLD
SIMULATION != REAL_OPERATION
PERMISSION_BEFORE_SIDE_EFFECT
MAIN_UNTOUCHED
NO_SECRET_IN_PUBLIC_GIT
