# N001 — Human Esophagus Knowledge Atlas

EVENT = ESOPHAGUS_ATLAS_ADDITION
MODE = SIMULATION_ONLY
VERSION = NO_VERSION
RULE = ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION = TRUE

## Purpose
A source-traceable human esophagus research atlas describing its transport function, wall histology, epithelial renewal/barrier, glandular lubrication, neuromuscular control, swallowing and esophagogastric junction. This is a knowledge architecture, not a physiological digital twin, diagnostic instrument, treatment protocol, clinical workflow or biological execution record.

## Core function
The esophagus transports a swallowed bolus from pharynx to stomach through coordinated swallowing, peristalsis and sphincter relaxation. It is not a principal site of enzymatic digestion or nutrient absorption and is not designed as a food-storage organ.

## Atlas modules
1. Gross anatomy: cervical, thoracic and short abdominal segments; relations to pharynx, trachea, mediastinum, diaphragm and stomach.
2. Four wall layers: mucosa, submucosa, muscularis propria/externa and adventitia (most of its length); a short abdominal segment may have serosal covering.
3. Epithelial barrier: human non-keratinized stratified squamous epithelium, basal/progenitor compartments, differentiation and renewal.
4. Submucosal glands and mucus: lubrication and protection; distinguish gland secretion from epithelial barrier function.
5. Neuromuscular system: upper striated, middle mixed and lower smooth muscle; myenteric and submucosal plexuses; vagal and enteric coordination.
6. Swallowing and transport: oropharyngeal transfer, primary/secondary peristalsis, upper and lower esophageal sphincter high-pressure zones, crural diaphragm contribution.
7. Esophagogastric junction: transition from squamous esophageal lining to gastric columnar epithelium; antireflux barrier is composite, not a single valve.
8. Mucosal immune/microbial interface: local epithelial and immune responses; microbiome findings remain context-dependent.
9. Injury/remodelling research: reflux-associated injury, metaplasia, eosinophilic inflammation and neoplasia as research contexts only, not diagnostic rules.

## Histology layers
- Mucosa: non-keratinized stratified squamous epithelium, lamina propria and muscularis mucosae.
- Submucosa: connective tissue, blood/lymphatic vessels, nerves and esophageal glands; Meissner (submucosal) plexus.
- Muscularis propria: inner circular and outer longitudinal layers; Auerbach (myenteric) plexus between them.
- Outer covering: predominantly adventitia; do not incorrectly label the whole esophagus as serosa.

## Regional muscle composition
The proximal esophagus is predominantly striated muscle; the middle region is mixed; the distal region is predominantly smooth muscle. This is a regional gradient, not three perfectly sharp boundaries. The exact transition varies across descriptions and individuals.

## Transport model
- Swallowing initiates coordinated transfer from pharynx.
- Primary peristalsis follows the swallow.
- Secondary peristalsis can clear residual distension/bolus without a new swallow.
- Upper esophageal sphincter relaxes to permit entry and normally remains tonically closed between swallows.
- Lower esophageal sphincter is a physiological high-pressure zone; crural diaphragm, intra-abdominal segment and junctional anatomy contribute to the antireflux barrier.
- Do not reduce swallowing to a single linear muscle contraction or the LES to a standalone anatomical ring.

## Cross-room integration
Six typed, non-causal research references connect the esophagus to the existing six shared rooms. An additional route-context link points to the Liver Atlas: nutrients are absorbed principally downstream in the small intestine and then reach the liver via portal circulation; this is a digestive-system route, not direct esophageal absorption or a direct esophagus-to-liver vascular connection.

## Evidence gates
SOURCE → PERMISSION → KNOWLEDGE → EXCHANGE → INTEGRITY → HOLD
- USER_PROVIDED != VERIFIED
- ASSOCIATION != CAUSATION
- PRECLINICAL != CLINICAL
- SIMULATION != BIOLOGICAL_EXECUTION
- UNKNOWN_SOURCE = HOLD
- Species firewall: human esophagus is not interchangeable with mouse or rodent esophagus; epithelial keratinization and tissue architecture differ.
- A cell marker is not a complete functional assay; a single-cell atlas does not establish cell function or causality.
- No patient data, private provider payloads or credentials are included.

## Files
- esophagus-cell-atlas.json
- esophagus-wall-and-regional-anatomy.json
- esophagus-swallowing-motility-model.json
- esophagus-crosslinks.json
- evidence-ledger.md
- external-research-synthesis.md
- unknown-hold.md
- ../../../../schemas/esophagus-atlas-record.schema.json
- ../../../../tools/audit_esophagus_atlas.py
- ../../../../tests/test_esophagus_atlas.py

## HIPPOCAMPUS
Use source provenance, contextual retrieval, duplicate-candidate separation, association, conflict tracking and human-reviewed consolidation. Pattern completion is a retrieval aid only; inferred fields must be labelled. No automatic promotion to verified.

## Preservation
This is an additive eighth organ-domain module. The six original rooms and Liver Atlas remain intact. No numbered version is assigned; additions are append-only.
