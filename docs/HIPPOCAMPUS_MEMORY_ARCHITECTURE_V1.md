# NEBULA HIPPOCAMPUS — Memory Architecture

Status: RESEARCH SYNTHESIS + SOFTWARE DESIGN / NOT A BIOLOGICAL MODEL
Project: NEBULA N-001
Mode: APPEND-ONLY / PROVENANCE-FIRST / HUMAN-REVIEWED
Policy: ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION

## Purpose
Use hippocampal memory research as an inspiration for a software knowledge architecture. This is an engineering analogy, not a claim that software reproduces neural tissue or consciousness.

The hippocampal formation contributes to episodic memory, contextual association and spatial learning/navigation. It works with entorhinal and wider cortical networks; memory is distributed and dynamic, not stored as a single file in one brain region. Recent reviews emphasize bidirectional hippocampal-cortical interactions during encoding, consolidation and retrieval.

## Research-grounded design translation
- Entorhinal input / context: attach time, source, place/context and related entities to incoming records.
- Dentate gyrus (DG) / pattern separation: keep similar but distinct episodes separate; do not merge records solely because wording or entities overlap.
- CA3 / pattern completion: retrieve candidate related records from partial cues, but label reconstructed associations as candidates, not verified facts.
- CA1 / comparison and integration: compare retrieved candidates against current evidence and identify match, mismatch or unresolved conflict.
- Subiculum / output: return a traceable, permission-checked result to downstream project rooms.
- Neocortical interaction / consolidation: promote stable, repeatedly supported abstractions into curated knowledge while retaining links to original episodes and sources.

These mappings are useful software metaphors. They are not one-to-one biological equivalences and should not be described as experimentally proven software implementations of brain circuits.

## Memory lifecycle
INGEST -> CONTEXTUALIZE -> SEPARATE -> ASSOCIATE -> VERIFY -> CONSOLIDATE -> RETRIEVE -> REASSESS

1. Ingest only from an authorized source and preserve the original payload or a permitted immutable reference.
2. Contextualize with event time, observation time, source, project, people/entities and scope.
3. Separate near-duplicate or overlapping events into distinct records until identity is verified.
4. Associate with related records using explicit relation types and confidence labels.
5. Verify claims independently; user-provided content remains USER_PROVIDED until corroborated.
6. Consolidate only after provenance, privacy, permission and conflict checks.
7. Retrieve by exact evidence first; return related memories as candidates with provenance.
8. Reassess when new evidence arrives; append corrections and superseding records without erasing history.

## Logical rooms
- episodic: time-bounded events with what/where/when/context.
- semantic: stable concepts distilled from multiple sources.
- spatial-context: locations, routes, maps and contextual relations, with precise location access gated.
- source-provenance: immutable source references, licenses, retrieval dates and integrity metadata.
- association-graph: typed links among memories, entities, events and concepts.
- consolidation-review: candidate abstractions awaiting review.
- retrieval-audit: queries, selected evidence, rejected candidates and reasons.
- conflict-and-hold: contradictory, incomplete, sensitive or unauthorized records.

These are logical repository rooms, not a claim that all GitHub repositories, discussion rooms or external boards were created or synchronized.

## Record contract
Each memory record should include:
- memory_id: stable unique identifier (not a real hash unless computed from bytes).
- memory_type: EPISODIC, SEMANTIC, SPATIAL, PROCEDURAL or SOURCE.
- event_time and recorded_time, each with timezone or explicit UNKNOWN.
- source_id and source_url/reference, or USER_PROVIDED with explicit source status.
- original_text/reference and language where permitted.
- entities and context, with typed relationships.
- evidence_status: USER_PROVIDED, SOURCE_VERIFIED, DATA_OBSERVED, DERIVED, INFERRED, DISPUTED, UNKNOWN or HOLD.
- confidence_basis: explain the evidence basis; do not fabricate a numeric probability.
- privacy_class: PUBLIC, INTERNAL, PRIVATE or SENSITIVE.
- permission_scope and retention_rule.
- related_memory_ids and relation types.
- supersedes_memory_id only when a later record explicitly supersedes an earlier one; never delete the prior record.

## Retrieval and anti-confabulation rules
- Exact source-backed record outranks a semantic similarity match.
- Similarity is a retrieval hint, never proof of identity or truth.
- Pattern completion may propose missing context; every proposed field must be marked INFERRED or UNKNOWN until checked.
- Never fill unknown dates, locations, identities, motives or causal links by narrative completion.
- Return contradictions side by side with provenance; do not average incompatible claims.
- Distinguish event time from ingestion time and correction time.
- Do not use sensitive personal or health memories for unrelated personalization or public publication.
- Do not ingest private email, calendar, chat, financial or location records without explicit scope and appropriate connector permission.
- A deletion/retention request must be handled under the source system's controls; append-only project history does not override privacy rights or retention obligations.

## Consolidation gate
Promote a memory to a semantic concept only when:
1. sources are permitted and provenance is complete;
2. independent support or explicit user confirmation exists;
3. contradictions are recorded and resolved or clearly retained as disputed;
4. privacy and retention checks pass;
5. transformation steps are reproducible;
6. a reviewer approves the consolidation.

## Boundaries
This system does not diagnose memory disorders, infer a person's mental state, emulate consciousness, or establish clinical validity. The biological hippocampus is a distributed neural system; this repository design is only an information-management analogy.

## Primary research
- Episodic memory input pathways review: https://pubmed.ncbi.nlm.nih.gov/37086812/
- Pattern separation and completion in naturalistic stimuli: https://pmc.ncbi.nlm.nih.gov/articles/PMC11775762/
- Hippocampal-cortical circuits and memory (2026 review): https://journals.sagepub.com/doi/10.1177/10738584261469147
- Long-term memory engrams review (2025): https://onlinelibrary.wiley.com/doi/10.1002/hipo.70032
- Memory updating and event representations: https://pmc.ncbi.nlm.nih.gov/articles/PMC12103877/

## Implementation status
This specification and its validator are a first-stage scaffold. No external account-wide memory ingestion, personal-data synchronization, model training or neural simulation is performed.
