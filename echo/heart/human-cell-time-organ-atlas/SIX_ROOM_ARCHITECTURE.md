# N001 Human Cell Time Organ Atlas — Six-room research architecture

EVENT = SIX_ROOM_EXPANSION
MODE = SIMULATION_ONLY
VERSION = NO_VERSION
RULE = ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION = TRUE

## Rooms
1. [Genome & Epigenome Atlas](./01-genome-epigenome-atlas/README.md)
2. [Mitochondrial Peptide Atlas](./02-mitochondrial-peptide-atlas/README.md)
3. [Energy & Ion Homeostasis](./03-energy-ion-homeostasis/README.md)
4. [Organelle & Vesicle Network](./04-organelle-vesicle-network/README.md)
5. [Organ–Signal Network](./05-organ-signal-network/README.md)
6. [Cell Time & Aging Atlas](./06-cell-time-aging-atlas/README.md)

## Integration model
The six rooms share stable node IDs, typed cross-links, source provenance, evidence state, species/tissue/assay/time metadata and explicit uncertainty. Links express a documented relationship or research hypothesis; they do not imply causation.

## Evidence gates
SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD

## Global rules
- USER_PROVIDED != VERIFIED
- ASSOCIATION != CAUSATION
- PRECLINICAL != CLINICAL
- BIOMARKER != ORGAN_FUNCTION
- SIMULATION != BIOLOGICAL_EXECUTION
- UNKNOWN_SOURCE = HOLD
- No clinical, therapeutic, diagnostic, manufacturing or execution claims.
- Preserve original files and lineage. Append additions; do not overwrite.
- No numbered version assignment.

## Research quality
Every claim must record source URL/DOI, publication year, primary/secondary status, species, tissue/cell type, assay, time context, limitations and evidence status. Genome coordinates require accession.version, assembly, strand, feature definition and coordinate convention. No sequence-level verification is claimed unless an alignment/feature audit was actually performed.

## Global Cross-Room Registry
- [Global Registry](./GLOBAL_CROSS_ROOM_REGISTRY.json)
- [Relationship Audit](./GLOBAL_RELATIONSHIP_AUDIT.json)
- [Shared Metadata Contract](./GLOBAL_REGISTRY_SCHEMA.md)
- Canonical Node IDs: `N001:NODE:<NORMALIZED_LOCAL_ID>`; local IDs remain preserved as aliases.
- Shared metadata: `source_id`, `reference_genome`, `evidence_grade`, `tissue`, `cell_type`, `cell_time`.
- Structural endpoint resolution is not scientific proof; unresolved or directionally inconsistent relationships remain HOLD.

## Primary Evidence Audit
- [PRIMARY_EVIDENCE_AUDIT.json](./PRIMARY_EVIDENCE_AUDIT.json)
- Grades are scoped to specific nodes/relationships; unreviewed nodes remain `U`.
- MDP, FGF23–Klotho and EV audit performed; exosome/MVB biogenesis remains HOLD.

## MDP ORF / NUMT follow-up audit
- [MDP_ORF_NUMT_COORDINATE_AUDIT.json](./MDP_ORF_NUMT_COORDINATE_AUDIT.json)
- Candidate coordinates are literature-derived and conflicting; direct nucleotide extraction/alignment and NUMT exclusion remain pending. Genomic origin remains `U/HOLD`.


## N001 Time Gate test matrix — software-only cross-room reference

- [Six-room routing register](../../../research/time/N001_TIME_GATE_SIX_ROOM_ROUTING.json)
- [42-case synthetic matrix and 121-point Decimal sweep](../../../research/time/N001_TIME_GATE_TEST_MATRIX.json)
- [Time Gate specification](../../../research/time/README.md)

Each room README contains a room-specific distinction note. These links are documentation-only: no biological cross-link, causal claim, clinical interpretation or runtime installation is created. The scalar `t` remains unitless/UNKNOWN.

## HIPPOCAMPUS shared memory reference — 2026-12-09

This room is connected to the NEBULA HIPPOCAMPUS conceptual memory layer for source discovery, context, association, provenance, conflict handling and human-reviewed consolidation.

The six-room atlas uses HIPPOCAMPUS as a shared provenance and retrieval design layer, not as a biological model. Each room retains its own domain-specific evidence rules, species/context boundaries and review authority.

Canonical design and connector contract are maintained in [Draft PR #85](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/85) and [Draft PR #86](https://github.com/EkaDo-Ekasit/ekadonis-api/pull/86). These links are review references until merged. Routing is metadata-only; no automatic fanout, clinical validation, biological simulation or private-data export is implied.

Governance: ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; USER_PROVIDED != VERIFIED; UNKNOWN_SOURCE = HOLD.


## Additional organ-domain module — Liver Atlas (2026-12-09)

The original six shared rooms remain unchanged in identity and scope. A separate seventh organ-domain module is added at [07-liver-atlas](./07-liver-atlas/README.md). It records human liver microanatomy, portal-to-central blood flow, counter-directional bile flow, cell populations, zonation, metabolism, immune niches and regeneration literature. Its cross-links to the six rooms are typed, non-causal research references. The 2026 human live-donor spatial atlas is used with donor/species/assay limitations; mouse zonation is not silently transferred to humans. Structural CI is read-only and does not validate biological or clinical claims.


## Additional organ-domain module — Human Esophagus Atlas (2026-12-09)

The original six shared rooms and the seventh Liver Atlas remain unchanged. A separate eighth module is added at [08-esophagus-atlas](./08-esophagus-atlas/README.md). It documents human esophageal wall layers, epithelial cell populations, regional striated-to-smooth muscle gradient, primary/secondary peristalsis, upper/lower sphincter physiology and mucosal immune barrier. Cross-links to the six rooms and Liver Atlas are typed research-context references, not causal claims. Human-versus-rodent epithelial differences are explicit. Structural CI is read-only and does not validate biological or clinical claims.


## Additional organ-domain module — Human Large Intestine Atlas (2026-12-09)

The six shared rooms and separate Liver and Esophagus Atlases remain intact. A ninth organ-domain module is added at [09-large-intestine-atlas](./09-large-intestine-atlas/README.md). It distinguishes cecum, colon, rectum, anal canal and appendix; models crypt epithelium, regional wall anatomy, inner/outer mucus layers, electrolyte and SCFA transport, microbial fermentation and colonic motility. Cross-links to six shared rooms and the Liver/Esophagus Atlases are typed context references, not automatic causal claims. Stool and mucosal microbiome evidence remain distinct. Structural CI is read-only and does not validate biological or clinical claims.


## Additional organ-domain module — Human Kidney Tissue Atlas (2026-12-09)

The six shared rooms and Liver, Esophagus and Large Intestine Atlases remain intact. A separate tenth organ-domain module is added at [10-kidney-atlas](./10-kidney-atlas/README.md). It maps renal regions, nephron and vascular paths, the three-layer glomerular filtration interface, segment-specific tubular physiology, collecting ducts, interstitium and injury-associated cell states. Cross-links to the six shared rooms and three earlier organ atlases are typed contextual references, not causal claims. Human and animal evidence, healthy and injured states remain distinct. Structural CI is read-only and does not validate biological or clinical claims.
