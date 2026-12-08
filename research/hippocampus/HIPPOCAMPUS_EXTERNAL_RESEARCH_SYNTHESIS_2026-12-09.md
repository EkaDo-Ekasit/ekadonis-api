# HIPPOCAMPUS External Research Synthesis — 2026-12-09

Status: RESEARCH SYNTHESIS / DESIGN GUIDANCE / NOT A BIOLOGICAL SIMULATION

## 1. Scope
This note synthesizes external neuroscience literature and W3C provenance guidance for the NEBULA N-001 HIPPOCAMPUS software architecture. The hippocampal circuit is an analogy for organizing memory operations. Software modules are not biological structures, and the architecture makes no clinical, diagnostic or biological-equivalence claim.

## 2. Neuroscience findings relevant to the analogy
### 2.1 Subfield heterogeneity
The hippocampus is not a single undifferentiated memory processor. Dentate gyrus (DG), CA subfields and subiculum have distinguishable contributions. The canonical trisynaptic route is commonly described as entorhinal cortex → DG → CA3 → CA1, with CA1 and subiculum contributing to downstream output. Direct entorhinal inputs to CA1 and parallel pathways also matter; the trisynaptic route is not the only route.

### 2.2 Pattern separation and completion
- DG and proximal CA3 are often associated with separating overlapping inputs into more distinguishable representations.
- Recurrent CA3 circuitry is commonly modeled as an auto-associative network that can support pattern completion from partial cues.
- CA1 participates in retrieval/representation processes and can be considered in comparison or integration models, but no single software operation is a literal CA1 equivalent.
- Recent work emphasizes functional heterogeneity within CA3 and parallel processing streams; avoid simplistic one-region/one-function claims.

### 2.3 Human evidence and limits
A 2024 report of two rare, near-selective hippocampal injury cases found different mnemonic discrimination and recognition deficits associated with DG versus CA1 damage. This is useful evidence that subfields can make dissociable contributions, but two individual cases do not establish a universal algorithm or prove the software analogy.

## 3. Software design implications (explicitly analogical)
| Neuroscience concept | HIPPOCAMPUS software role | Required safeguard |
|---|---|---|
| Entorhinal/context input | Context and source adapters | Keep original source ID, timestamp and permission |
| DG / pattern separation | Candidate duplicate and near-duplicate separation | Similarity is not identity; retain both records until reviewed |
| CA3 / pattern completion | Associative retrieval from partial cues | Mark reconstructed fields as inferred; never fabricate source evidence |
| CA1 / comparison | Compare recalled candidates with current evidence and conflicts | Surface disagreement; do not silently overwrite |
| Subiculum / output | Controlled retrieval/export boundary | Apply destination permissions and privacy class |
| Cortical consolidation (broad analogy) | Human-reviewed promotion from working records to durable knowledge | Require evidence grade, reviewer and retention rule |

This mapping is a design metaphor, not a claim of mechanistic equivalence. Pattern completion must never be allowed to turn a plausible association into a verified fact.

## 4. Provenance standards
### W3C PROV-DM
PROV-DM models provenance through entities, activities, agents, derivations, bundles and collections. It supports reasoning about the origin and history of information, not automatic truth verification.
Source: https://www.w3.org/TR/prov-dm/

### W3C Data on the Web Best Practices
Relevant recommendations include descriptive and structural metadata, license information, provenance, data-quality information, version indicators, version history, persistent identifiers and machine-readable formats.
Source: https://www.w3.org/TR/dwbp/

## 5. HIPPOCAMPUS implementation requirements
1. Preserve immutable source reference and append transformations as separate records.
2. Keep user-provided, connector-observed, externally published and independently verified evidence classes distinct.
3. Deduplicate by proposing candidate relationships, not by deleting or merging source records.
4. Pattern completion may return partial matches with explicit missing fields and inference labels.
5. Conflict resolution is human-reviewed; keep competing claims side by side.
6. Retrieval/export rechecks permissions and privacy class at the destination.
7. Each durable record carries source, retrieval time, method, version, license/permission, transformation history and verification state.
8. No provider credential, token, private message body, personal health detail, or financial account payload is written into a public repository.
9. No persistent sync, webhook, scheduler or background worker is implied by this document.

## 6. Evidence classes
- PRIMARY_RESEARCH: peer-reviewed experimental work or authoritative specification.
- REVIEW_OR_MODEL: review/theoretical account; useful for design hypotheses, not definitive biological mapping.
- SOFTWARE_ANALOGY: proposed implementation mapping; not a neuroscience fact.
- UNKNOWN/HOLD: unresolved or unsupported claim.

## 7. References
1. Knierim, J.J. (2020). Parallel processing streams in the hippocampus. https://pubmed.ncbi.nlm.nih.gov/32502734/
2. Differential contributions of the hippocampal dentate gyrus and CA1 subfield to mnemonic discrimination (first published 2024-03-19). https://doi.org/10.1002/hipo.23604
3. Pattern Separation and Pattern Completion Within the Hippocampal Circuit During Naturalistic Stimuli. https://pmc.ncbi.nlm.nih.gov/articles/PMC11775762/
4. W3C PROV-DM. https://www.w3.org/TR/prov-dm/
5. W3C Data on the Web Best Practices. https://www.w3.org/TR/dwbp/

## 8. Governance
ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION; USER_PROVIDED != VERIFIED; CONNECTOR_OBSERVED != SOURCE_VERIFIED; UNKNOWN_SOURCE = HOLD.
