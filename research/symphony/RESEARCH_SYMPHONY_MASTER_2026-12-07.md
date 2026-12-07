<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.671291+07:00; TIMEZONE=Asia/Bangkok -->
# TGPSC :: RESEARCH SYMPHONY — MASTER REGISTER
DATE: 2026-12-07 (Asia/Bangkok)
ROOT: 1co-TGPSC-Hold
PROJECT: NEBULA N-001
CONCEPT: THE LUMINOUS BLACK HOLE
MODE: RESEARCH / DESIGN / SIMULATION ONLY
VERSION: NO_VERSION
POLICY: ADD MORE, NEVER ERASE
INTEGRATION: VERIFY BEFORE INTEGRATION
BRANCH: n001-bridge-live

## 1. Purpose
Research Symphony is the coordination and evidence-index layer for NEBULA N-001.
It connects research workstreams by common provenance, schemas, review gates and
portable records. It is NOT an always-on AI network, a live clinical monitor, or
a global plugin synchronizer.

## 2. Operating model
OPERATOR INTENT
  -> DISCOVER SOURCE
  -> CHECK PERMISSION / LICENSE / ETHICS
  -> CAPTURE ORIGINAL METADATA + SOURCE ID
  -> PRESERVE ORIGINAL / HASH ONLY WHEN ACTUALLY COMPUTED
  -> NORMALIZE INTO A DOMAIN SCHEMA
  -> VALIDATE QUALITY, SPECIES, TIME, UNITS, VERSION
  -> ANALYZE WITH REPRODUCIBLE METHOD
  -> HUMAN REVIEW
  -> CLASSIFY VERIFIED / DISPUTED / UNKNOWN / HOLD
  -> APPEND ECHO + CHANGELOG
  -> EXPORT / AUDIT

Six mandatory gates:
SOURCE -> PERMISSION -> KNOWLEDGE -> EXCHANGE -> INTEGRITY -> HOLD

Every item carries: record_id, workstream_id, source_id, source_type, source_url
(if public), observed_at, captured_at, owner/permission basis, evidence_status,
method, transformation lineage, limitations, next_action and review_state.

## 3. Research workstreams and current evidence state

### RS-01 — AI / Platform / Agent Interoperability
Existing record: research/ai-interoperability/MINTRA_SYSTEM_UPDATE_2026-12-07.md
- MCP is the candidate interface for AI host/application to tools, resources and
  platform services.
- A2A is the candidate protocol for independent agent-to-agent task exchange.
- REST/OpenAPI remains appropriate for deterministic service APIs.
- AG-UI/A2UI are separate UI interaction tracks, not substitutes for MCP/A2A.
- Platform matrix, auth/scope verification and mock adapter tests remain pending.
STATUS: PUBLIC DOC REVIEW RECORDED; DESIGN ONLY; NO REMOTE AGENT CONTACT.

### RS-02 — NEBULA Pheromone Communication Network (NPC)
Existing record: docs/N001_NEBULA_PHEROMONE_COMMUNICATION_NETWORK_2026-12-07.md
- Ant stigmergy is a design analogy for typed, provenance-bearing events.
- Signal discovery, acknowledgement, corroboration, TTL/priority decay and
  append-only supersession are proposed coordination semantics.
- A GitHub credential is an API authorization secret, not a pheromone or agent.
STATUS: RESEARCH + ARCHITECTURE; NO LIVE MESSAGE BUS OR AGENT NETWORK.

### RS-03 — G01 sLPM Cell Atlas / MELA PEtracer
Existing records: docs/G01_sLPM_FOUND_NOT_FOUND_RESEARCH_UPDATE_2026-12-07.md,
docs/G01_sLPM_PEtracer_S2-S4_HESTA_CROSSWALK_AUDIT_2026-12-07.md,
echo/heart/G01_MELA_S3_S4_HESTA_GATA6_PILOT_RUN009_2026-12-07.md
- Research path: mesoderm -> LPM/sLPM -> FHF/aSHF/pSHF/JCF -> cardiac progenitors
  -> differentiated cardiac cells; do not infer ancestry from subtype IDs alone.
- MELA/PEtracer is mouse heritable lineage evidence. S2 annotation hierarchy and
  markers are partly inspected; an S2-equivalent table was reported as 142 x 12
  (228,522 bytes) in prior session records. Treat byte identity and supplementary
  table equivalence as not independently re-established by this master update.
- Gata6 appears in mouse marker lists for IDs 71, 75d and 80e; this is marker-list
  presence, NOT measured expression and NOT proof of exclusive sLPM identity.
- Official MELA supplementary S2/S3/S4 CSV links were identified, but exact raw
  supplementary payloads/values were not retrieved in the documented pass.
  S3 linkage values and S4 fate-restricted clade counts remain DATA_PENDING.
- HESTA / GSE326326 is human spatial data, not heritable lineage tracing.
  Male pilot candidates recorded: CS12-13 GSM9629291; CS14-15 GSM9629316;
  CS17 GSM9629329. Feature-level GATA6 expression was NOT queried in the
  documented pass. Keep embryo, section, stage, sex and tissue region separate.
- Mouse lineage and human spatial evidence must never be merged as if equivalent.
STATUS: PARTIAL SOURCE AUDIT; RAW CSV + HESTA GATA6 QUERY HOLD/PENDING.

### RS-04 — G01 Cardiac Electrogenesis
Existing record: echo/heart/G01_SLM_TO_CARDIAC_ELECTROGENESIS_RESEARCH_RUN011_2026-12-07.md
- Research separates developmental BIO_TIME, physiological PHYSIO_TIME and
  project TGPSC_CELL_TIME.
- Mature SAN/AV/His-Purkinje anatomy must not be projected onto the earliest heart
  tube. First twitch, propagating wave and coordinated organ beat are distinct.
- Sensory transduction is modality-specific; the heart is not a universal decoder
  for light, sound, touch or smell.
STATUS: PUBLIC SOURCE REVIEW / CONCEPTUAL TRACE; NO NEW EXPERIMENTAL DATA.

### RS-05 — G01 Real ECG / Heart Signal Atlas
Existing records: docs/G01_HEART_REAL_ECG_WAVEFORM_SOURCE_AUDIT_2026-12-07.md,
docs/G01_RESEARCH_MONITORING_ECG_LIS_ARCHITECTURE_2026-12-07.md,
docs/G01_LUDB_STAGE1_RETRIEVAL_EXECUTION_PACK_2026-12-07.md
- ARAYA EKG Echo, cardiac-cycle echo, ECG RUN011, heart-wall RUN012 and EMT
  RUN013 are project records/simulations unless backed by real waveform payloads.
- Public dataset candidates: LUDB, QTDB, MIT-BIH Arrhythmia, PTB-XL and
  MIMIC-IV-ECG, each subject to its own license/access rules.
- LUDB Stage-1 retrieval/QC tooling exists in the repository; actual waveform
  download and analysis remain pending.
- Internal Library search did not return an authorized raw ECG waveform or LIS
  export in the searched scope. This is not proof no copy exists elsewhere.
- ECG waveform, Holter/telemetry, echocardiography and laboratory biomarkers
  (troponin, CK-MB, BNP/NT-proBNP) are separate modalities.
STATUS: ARCHITECTURE + SOURCE AUDIT; REAL-WAVEFORM ANALYSIS PENDING.

### RS-06 — BDMS / N Health Heart Network Observatory
Existing records: docs/BDMS_NHEALTH_HEART_SIGNAL_PUBLIC_SOURCE_MAP_2026-12-07.md,
research/bdms/BDMS_NETWORK_DATA_AUDIT_2026-12-07.md
- Public BDMS/BHRC research policy, public research-consent form, N Health
  accreditation page and investor materials are catalogued.
- A 60-numbered-entry 3Q26 portfolio roster was transcribed from public investor
  material; its structured beds sum to 9,257. A separate unnumbered 103-bed row
  is retained separately.
- July 2026 investor summary reports 60 hospitals / 9,297 beds. The difference
  versus the November appendix is preserved as DISPUTED/HOLD, not forced to match.
- The 60-facility cardiac coverage and geospatial files are worklists; NOT_ASSESSED
  does not mean a facility has no heart service.
- User-reported daily LIS updates remain USER_PROVIDED / UNVERIFIED.
- No BDMS or N Health LIS access, patient-level export, or private record access
  was requested or performed. Formal PI/IRB-EC/DPO/data-controller permission
  is required before any non-public data work.
STATUS: PUBLIC SOURCE REGISTERED; RECONCILIATION AND COVERAGE AUDITS OPEN.

### RS-07 — ARAYA / TIME CELL / Persistent Knowledge
Existing record: docs/ARAYA_ARCHITECTURE.md and account-wide echo records.
- ARAYA is a local-first information architecture concept: source, permission,
  event time, lineage, echo/ripple envelope and integrity review.
- Cell, membrane, nucleus, growth and echo are metaphors, not biological life,
  consciousness or self-reproduction.
- Knowledge persistence requires preserved record + provenance + integrity
  checks + redundancy/restore tests + reproducible verification.
- MEMORY != TRUTH; PERSISTENCE != PROOF; proof is claim-specific and evidence-
  dependent. A checksum detects byte changes relative to a digest; it does not
  authenticate a sender or establish truth.
STATUS: DESIGN / SIMULATION; NO AUTONOMOUS RUNTIME CLAIM.

### RS-08 — Other NEBULA research boards
The canon index also records MH370, astrophysics/black holes, orbital mechanics,
COGOS-001/cellular concepts, ATP/mitochondria, cytokine and vesicle transport,
plasma/engineering, cryptography, NBTC 6 GHz, Riemann/Lean, Voyager 1, Dvaravati
archaeological evidence, DBD/company checks and Buddhism materials.
These are catalogued domains, not a claim that every source has been re-audited
in this update. Each topic retains its own source ledger and HOLD state.

## 4. Connector symphony — current boundary
The platform connector snapshot is recorded separately in
archive/account-echo/ACCOUNT-WIDE-PLUGIN-SYMPHONY-ECHO-2026-12-07.md and
connectors/platform_symphony_registry.json.
A tool being available does not mean an account is connected, data scope granted,
or live synchronization enabled. Each adapter must report its actual status.
No global broadcast, background cascade or automatic plugin synchronization is
claimed.

## 5. Evidence vocabulary
VERIFIED = claim supported by inspected primary/authoritative evidence within scope.
DISPUTED = credible sources disagree or reconciliation is incomplete.
USER_PROVIDED = user-supplied context not independently verified.
SIMULATION = generated/test/concept data, never real observation.
UNKNOWN = source or evidence insufficient.
HOLD = do not integrate, infer, execute or publish until the missing gate is met.
NOT_FOUND_IN_SEARCH = not returned by the stated search scope; not proof of absence.
PENDING = a defined retrieval, analysis or review has not yet been completed.

## 6. Non-negotiable controls
- ADD MORE, NEVER ERASE; preserve original records and source lineage.
- USER-PROVIDED != VERIFIED; UNKNOWN SOURCE = HOLD.
- Separate mouse/human, species, stage, tissue, modality, time basis and units.
- No private patient, LIS, mailbox or personal account data in public GitHub.
- No credentials, tokens, private keys or recovery codes in repository.
- No live sync, autonomous agent, deployment, clinical validation or real-world
  operation claim without direct observable evidence.
- A HOLD applies to the affected item, not to all unrelated project work.
- Do not modify main; this record targets n001-bridge-live only.

## 7. Immediate next actions
1. Retrieve MELA S2/S3/S4 raw supplementary CSV bytes; record exact file size,
   schema, row counts and digest only after actual retrieval.
2. Retrieve approved HESTA spatial matrices for the male pilot and query GATA6
   by feature ID, stage, embryo, tissue region and spatial bin; report raw and
   normalized layers separately.
3. Run LUDB Stage-1 retrieval/QC on the public dataset; preserve headers,
   annotations, sampling rate, units and license.
4. Reconcile BDMS July/November public snapshots without overwriting either;
   audit each of the 60 numbered facilities and geospatial fields.
5. Build synthetic-only MCP/A2A/REST adapters and test consent, schema,
   replay/idempotency, timeouts, provenance and human approval.
6. Maintain a research changelog and append each completed run to the relevant
   workstream rather than rewriting this master record.

END — TGPSC RESEARCH SYMPHONY MASTER REGISTER
