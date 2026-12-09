# N001 — Human Large Intestine Knowledge Atlas

EVENT = LARGE_INTESTINE_ATLAS_ADDITION
MODE = SIMULATION_ONLY
VERSION = NO_VERSION
RULE = ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION = TRUE

## Purpose
A source-traceable human large-intestine research atlas covering regional anatomy, colonic epithelial cells, crypt renewal, mucus barrier, microbiota, water/electrolyte transport, fermentation, motility and defecation. This is a knowledge architecture, not a validated physiological digital twin, diagnostic instrument, treatment protocol, clinical workflow or biological execution record.

## Anatomical scope
Large intestine includes cecum, colon, rectum and anal canal. Colon is subdivided into ascending, transverse, descending and sigmoid segments. The vermiform appendix is an associated structure attached to the cecum and is represented separately; it is not a colon segment. The ileocecal junction/valve controls passage from terminal ileum into cecum.

## Core functions
1. Recover water and electrolytes (not all ingested water; small intestine performs the majority of absorption).
2. Absorb microbial fermentation products, especially short-chain fatty acids (acetate, propionate, butyrate).
3. Secrete mucus and bicarbonate and maintain an epithelial/mucosal barrier.
4. Host a dense, spatially organized microbial community, particularly in the lumen and outer mucus.
5. Compact, form, propel and store fecal material before evacuation.
6. Coordinate local immune surveillance and tolerance.

## Tissue architecture
- Mucosa: surface epithelium, lamina propria and muscularis mucosae; straight tubular crypts of Lieberkühn; no villi in normal colon.
- Submucosa: connective tissue, blood/lymphatic vessels, nerves and submucosal plexus.
- Muscularis propria: inner circular and outer longitudinal smooth muscle; longitudinal layer forms taeniae coli in most colon, which converge at rectum.
- Outer covering: serosa where peritonealized and adventitia/retroperitoneal attachment in other regions; do not label all segments identically.
- Rectum and anal canal have region-specific transition and sphincter anatomy; do not model them as interchangeable with colon.

## Epithelial cell ecosystem
- LGR5-associated crypt-base stem cells and transit-amplifying progenitors maintain epithelial renewal.
- Colonocytes/absorptive epithelial cells handle electrolyte, water and SCFA transport.
- Goblet cells secrete MUC2-rich mucus.
- Enteroendocrine cells sense luminal and neural inputs and release hormones/peptides.
- Tuft cells are chemosensory epithelial cells; abundance and roles vary by context.
- M cells and antigen-sampling epithelium occur in specialized lymphoid-associated regions, not uniformly throughout colon.
- Immune, endothelial, pericyte, fibroblast/myofibroblast, glial and enteric neuronal populations support tissue homeostasis.
- Paneth cells are not a default abundant cell type in normal adult colon; regional/metaplastic occurrence must be sourced rather than assumed.

## Mucus and microbial geography
The colonic mucus barrier is commonly described as a dense inner layer that limits bacterial access to the epithelium and a looser outer layer that supports microbial colonization. This is a useful model, but thickness, penetrability and architecture vary by segment, host, diet, inflammation and method. Do not equate stool microbiome with mucosa-associated microbiome.

## Transport and metabolism
- Net absorption includes NaCl and water; epithelial secretion of K+, HCO3- and mucus also occurs.
- Colon absorbs SCFAs produced by microbial fermentation of substrates escaping small-intestinal digestion.
- Butyrate is an important oxidative fuel for colonocytes in many physiological contexts; do not claim it is the only fuel or assign universal flux.
- Fermentation and microbial metabolism can modify bile acids and other compounds; effects are context-dependent and not uniformly beneficial.
- Quantitative transport rates require defined human datasets, segment, diet, hydration, assay and clinical state.

## Motility
Represent haustral mixing/segmentation, propagated contractions including high-amplitude propagated contractions, rectal filling, rectoanal inhibitory reflex, internal anal sphincter smooth muscle, external anal sphincter striated muscle and pelvic-floor coordination as distinct events. Transit time and stool form are not inferred without validated measurements.

## Cross-system relationships
- Small intestine → ileocecal valve → cecum: anatomical flow of luminal contents.
- Colon → rectum → anal canal: fecal propulsion/evacuation pathway.
- Colon-derived absorbed metabolites enter portal circulation and reach liver; microbial modification of bile acids is a candidate enterohepatic relationship. These links are typed anatomical/metabolic context, not a single direct causal chain.
- Link to Esophagus Atlas only as upstream transport continuity; esophagus is not an absorptive segment.
- Link to Liver Atlas for portal metabolism and bile-acid circulation, with explicit direction and uncertainty.

## Evidence gates
SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD
- USER_PROVIDED != VERIFIED
- ASSOCIATION != CAUSATION
- PRECLINICAL != CLINICAL
- SIMULATION != BIOLOGICAL_EXECUTION
- UNKNOWN_SOURCE = HOLD
- Species firewall: human colon evidence is not interchangeable with mouse/rat gut; regional anatomy, cell abundance, microbiota and immune architecture differ.
- Single-cell clusters and marker expression are not proof of stable lineage or function.
- Stool samples do not directly represent mucosa-associated microbial communities.
- No patient data, private provider payloads or credentials included.

## Files
- large-intestine-cell-atlas.json
- large-intestine-regional-anatomy.json
- colonic-barrier-transport-motility.json
- large-intestine-crosslinks.json
- evidence-ledger.md
- external-research-synthesis.md
- unknown-hold.md
- ../../../../schemas/large-intestine-atlas-record.schema.json
- ../../../../tools/audit_large_intestine_atlas.py
- ../../../../tests/test_large_intestine_atlas.py

## HIPPOCAMPUS
Use source provenance, contextual retrieval, duplicate-candidate separation, association, conflict tracking and human-reviewed consolidation. Pattern completion is retrieval support only; inferred fields must be labelled. No automatic promotion to verified.

## Preservation
This is an additive ninth organ-domain module. Six shared rooms, Liver Atlas and Esophagus Atlas remain intact. No numbered version is assigned; additions are append-only.
