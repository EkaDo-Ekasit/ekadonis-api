<!-- ECHO_EVENT=NEBULA-SYSTEM-CROSS-LINK-2026-12-08; TZ=Asia/Bangkok -->
# NEBULA N-001 — System-wide Chromosome Cross-link & Temporal Echo
DATE=2026-12-08
ROOT=1co-TGPSC-Hold
PROJECT=NEBULA N-001 / THE LUMINOUS BLACK HOLE
MODULE=G01 BIO GENOME + ARAYA TIME CELL
MODE=RESEARCH_ONLY / DESIGN_SPECIFICATION
VERSION=NO_VERSION
POLICY=ADD_MORE_NEVER_ERASE
BRANCH=n001-bridge-live
MAIN=UNTOUCHED
STATUS=APPENDED_SPECIFICATION_NOT_RUNTIME

## 1. Purpose
Define an auditable workflow that searches the internal archive first, searches
public research second, creates explicitly labelled missing knowledge nodes,
cross-links existing and proposed nodes, and emits ordered, append-only Echo
events. This document is a specification and evidence register, not proof of
an always-on service, autonomous propagation, biological experiment, or
system-wide synchronization.

## 2. Internal inventory — observed
The canonical GitHub README on n001-bridge-live identifies:
- G01 cardiac data intake room and public dataset register;
- HESTA human spatial data and MELA mouse lineage intake/QC plans;
- G01 sLPM FOUND/NOT FOUND research update;
- G01 PEtracer/HESTA and S2-S4 crosswalk audit;
- GATA6 addendum;
- RUN030 temporal-context pipeline and RUN033 raw-read reproduction workflow;
- Time-Cell Echo Vesicle schema, offline ledger, tests and CI workflow.

The 2026-12-07 internal research note reports that raw MELA Table S2-S4 CSV
payloads and local HESTA H5AD/GEF matrices were not found in the searched
Library scope. It also records that the official public download listings
exist, while exact rows and expression values were not extracted. Preserve
these states; NOT_FOUND_IN_SCOPE is not proof of nonexistence.

## 3. External evidence and species firewall
A. MELA / PEtracer:
- Species: Mus musculus.
- Colgan et al., Cell 2026, DOI 10.1016/j.cell.2026.09.050.
- Lineage trees and transcriptional profiles cover mouse embryos E7.5-E10.0.
- Use PEtracer trees/linkage for ancestry claims; subtype labels or RNA
  similarity alone do not prove direct ancestry.
- Table S2 markers, S3 linkage values and S4 clade statistics remain
  extraction-pending until source bytes and rows are retrieved.

B. HESTA:
- Species: Homo sapiens.
- GEO GSE326326 / HRA017263; processed H5AD, GEF and histology outputs listed.
- Spatial transcriptomics describes expression and tissue location, not
  heritable lineage. Do not infer human ancestry from spatial co-localization.

C. Additional human heart spatial resources:
- Nature 2024, DOI 10.1038/s41586-024-07171-z: spatially organized
  cellular communities in developing human heart.
- Nature Genetics 2025, DOI 10.1038/s41588-025-02352-6: spatial and
  single-cell transcriptomics across human early cardiogenesis.
- Nature Communications 2026, DOI 10.1038/s41467-026-74476-0:
  spatiotemporal ventricular patterning and maturation.

D. Developmental context:
- Cardiac progenitors arise in anterior splanchnic mesoderm; FHF/SHF
  contributions must remain separately represented.
- WNT2+ cardiopulmonary progenitor work (PMID 40178979) supports
  cardiopulmonary allocation context; do not collapse lung, heart,
  mesothelium, endothelium and septum-transversum compartments.
- Mitochondrial maturation and metabolic transitions are proposed cross-link
  targets only until stage-specific source datasets and measurements are
  queried. Glucose, O2, blood flow and ATP are not interchangeable proxies.

## 4. Species Firewall
HUMAN_HЕSTA=Homo sapiens
MOUSE_MELA=Mus musculus
CROSS_SPECIES=HYPOTHESIS_ONLY
NO_UNLABELLED_MERGE=TRUE

Every record must retain organism, genome assembly/build, developmental
stage, assay, sample, tissue/compartment, source accession, coordinate
system, and evidence class. Orthology mapping is a relation, not identity.
Never convert mouse E-stage directly into human Carnegie/post-conception
stage without a documented staging model.

## 5. Nucleotide-level gene / enhancer / peak validation gate
No gene, enhancer or peak is VERIFIED at nucleotide resolution unless all
required fields are present and independently checked:
- species and exact reference assembly/build (e.g. mm9, mm10, GRCh38);
- chromosome, start, end, strand, coordinate convention (BED 0-based
  half-open or 1-based closed), and reference FASTA identity/checksum;
- stable feature/peak ID, source assay, sample/replicate, stage and tissue;
- peak summit and motif/base-level evidence where claimed;
- gene annotation release and transcript/TSS identifier;
- overlap calculation against the same assembly and coordinate convention;
- any liftOver chain, unmapped/ambiguous interval report and post-lift QC;
- raw input provenance, tool/version/parameters, output and test receipt.

A peak-to-gene link is a candidate association unless supported by an
appropriate perturbation or validated regulatory assay. ATAC accessibility,
TF motif occurrence, ChIP occupancy, RNA expression and causal enhancer
function are distinct evidence types.

Current status: COORDINATE_LEVEL_VERIFICATION=HOLD until exact source peak
files, genome builds, reference sequences and run outputs are available.
RUN033's documented FASTQ transport failure is not biological evidence and
does not validate peaks. Do not fabricate coordinates, nucleotide alleles,
summits, hashes or successful pipeline runs.

## 6. Cross-link graph — additive node model
Create edges with source and evidence labels, not unqualified assertions:
- sLPM -> cardiopulmonary progenitor: developmental-context relation;
- sLPM -> FHF / SHF: distinct progenitor-domain relations;
- FHF -> left-ventricular / atrioventricular contributions: lineage claims
  only where supported by the relevant species-specific tracing source;
- SHF -> outflow-tract / right-ventricular / atrial contributions: retain
  subtype and stage context;
- progenitor -> endocardial / endothelial / vascular development:
  separate lineage and transcriptomic evidence;
- cardiomyocyte -> contractile maturation and mitochondrial maturation:
  temporal association until supported by direct measurements;
- Glucose / O2 / blood flow -> metabolic and physiological context:
  record as measured covariates, not causal lineage edges;
- HESTA spatial compartment <-> MELA lineage subtype: cross-species
  hypothesis/crosswalk only, never direct lineage equivalence.

Each edge fields:
edge_id, source_node, target_node, relation, species, stage, assay,
source_accession, evidence_class, confidence_basis, coordinate_space,
created_at, verified_at, reviewer, hold_reason, parent_lineage.

## 7. Temporal Echo event protocol
Events are append-only and ordered by observed event time, then ingestion
time, then stable event_id. Store timezone and source timestamps separately.
Late-arriving events are appended with their original event_time; never
rewrite history. Duplicate ingestion is handled by idempotency key.
Proposed sequence:
01 INTERNAL_INVENTORY
02 PUBLIC_SOURCE_DISCOVERY
03 SOURCE_METADATA_VALIDATION
04 RAW_PAYLOAD_RETRIEVAL
05 SPECIES_AND_STAGE_FIREWALL
06 COORDINATE_AND_FEATURE_QC
07 CROSS_LINK_CANDIDATE_BUILD
08 GP_INTEGRITY_REVIEW
09 HUMAN_PERMISSION_GATE
10 DESTINATION_EXPORT
11 READBACK_AND_RECEIPT

An event only advances when its preconditions are met. HOLD is a valid terminal
state for an individual item. Text timestamps do not create a real-time clock,
background worker, autonomous agent or live cross-room propagation.

## 8. Service capability and permission matrix
- GitHub: connected repository observed; additive documentation may be
  committed only to n001-bridge-live; main remains untouched.
- Supabase: organization inventory found one organization; project quote
  returned USD 0/month for a project at quote time. No project created.
  Project name and region must be explicitly selected; cost quote is not
  permanent and must be checked again before creation.
- Slack: workspace list returned no workspace in the current connection;
  no post sent.
- Gmail / Outlook: connected actions may search, draft or send mail, but
  recipient, content and intended action must be specified; no mail sent.
- Spotify: playlist-generation tools are not exposed in this session.
- Apple Music: catalog search is available; playlist creation is not exposed.
- Binance: available tools are public/read-only market data; no trading tool
  is available. No order placed.
- Flight Network / Trip.com: search tools exist; no trip search performed
  because origin, destination and dates are not specified.
- Data: plugin capability is available, but no source dataset or Data
  workspace binding was established in this pass.
- Tarot: three-card draw interface opened; interpretation waits for user draw.

## 9. Real-world geography versus biological spatial maps
HESTA/MELA and cardiac spatial atlases may support an embryo/organ coordinate
map, tissue-compartment map, lineage graph, developmental-stage trajectory,
or spatial-expression visualization. They are not road networks, airports,
flight schedules, travel times or geographic destinations. Real travel
requires independent geographic and carrier sources.

## 10. Open gates
- MELA S2-S4 raw CSV retrieval and exact row extraction: PENDING.
- HESTA H5AD/GEF retrieval and GATA6/candidate gene query: PENDING.
- Mitochondrial maturation source and assay-specific evidence: PENDING.
- Peak/gene/enhancer nucleotide validation: HOLD pending source files/builds.
- Supabase project: HOLD pending explicit project name and region.
- Slack post: HOLD pending a connected workspace/channel and final text.
- Playlist: HOLD pending an available playlist-writing connector and scope.
- Trading: unavailable; market-data research only.
- Travel: HOLD pending real origin, destination and date(s).

## 11. Governance
ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION
USER_PROVIDED != VERIFIED
UNKNOWN_SOURCE = HOLD
SIMULATION != REAL_OPERATION
PERMISSION_BEFORE_SIDE_EFFECT
MAIN_UNTOUCHED
NO_SECRET_IN_PUBLIC_GIT
