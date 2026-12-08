# HIPPOCAMPUS — Neuroscience Synthesis for NEBULA
Date: 2026-12-09
Evidence scope: peer-reviewed review articles and research summaries discovered from PubMed Central, PubMed, Nature Neuroscience and Hippocampus journal pages. No individual patient data or raw experimental datasets were downloaded.

## Core synthesis
The hippocampus is central to episodic memory and spatial learning/navigation, but memory depends on a distributed network that includes entorhinal and neocortical regions. Episodic memory binds elements of an event—what happened, where and when—into an integrated representation.

The canonical trisynaptic route is commonly summarized as entorhinal cortex -> dentate gyrus -> CA3 -> CA1 -> subiculum, with additional direct and recurrent pathways. Treat this as a useful simplified circuit, not the complete wiring diagram.

## Functional principles
1. Pattern separation: DG circuitry is strongly associated with making overlapping experiences more distinguishable, reducing interference.
2. Pattern completion: recurrent CA3 circuitry is associated with retrieving a coherent stored representation from partial cues.
3. Comparison/integration: CA1 receives both processed hippocampal input and direct entorhinal input; models use this architecture to discuss comparison of recalled and current information.
4. Context and navigation: hippocampal-entorhinal networks contribute to episodic context and spatial representations.
5. Consolidation: memory traces evolve through interaction among hippocampus and cortical networks; current models emphasize bidirectional and ongoing interaction rather than a simple one-way transfer.
6. Updating: retrieving a memory does not guarantee exact replay. Retrieval cues, context and later information can affect how memories are accessed and updated.

## NEBULA software analogy
- DG -> separate near-duplicate records rather than merging by similarity.
- CA3 -> use partial cues to find related records, with inferred links clearly marked.
- CA1 -> compare recalled candidates with current source evidence and expose mismatches.
- Entorhinal/context inputs -> retain when, where, source and task context.
- Hippocampal-cortical loops -> allow iterative review and consolidation, preserving the original event records.

These mappings are design metaphors, not claims of biological equivalence or proof that a software memory store works like a brain.

## Practical rules
- Preserve original records and provenance.
- Separate event time, record time and correction time.
- Similarity score is not truth or identity verification.
- Keep user-provided claims distinct from externally verified claims.
- Mark reconstruction from partial cues as INFERRED / CANDIDATE.
- Preserve contradictory versions and cite each source.
- Apply access controls before indexing or retrieval; sensitive records must not flow to public repositories or unrelated contexts.

## Research references
- Episodic Memory formation: https://pubmed.ncbi.nlm.nih.gov/37086812/
- Pattern Separation and Pattern Completion Within the Hippocampal Circuit During Naturalistic Stimuli: https://pmc.ncbi.nlm.nih.gov/articles/PMC11775762/
- Hippocampal–Cortical Circuits and Memory (2026): https://journals.sagepub.com/doi/10.1177/10738584261469147
- Long-Term Memory Engrams From Development to Adulthood (2025): https://onlinelibrary.wiley.com/doi/10.1002/hipo.70032
- Memory Updating and the Structure of Event Representations: https://pmc.ncbi.nlm.nih.gov/articles/PMC12103877/
- Pattern separation and completion review: https://pmc.ncbi.nlm.nih.gov/articles/PMC3812781/

## Status
SOURCE_REVIEWED: yes
RAW_NEUROSCIENCE_DATA_DOWNLOADED: no
PATIENT_DATA_USED: no
CLINICAL_VALIDATION: no
BIOLOGICAL_SIMULATION: no
ACCOUNT_WIDE_SYNC: not configured
