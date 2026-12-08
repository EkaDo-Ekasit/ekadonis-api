# NEBULA N-001 — Vesicle Cell-Time Echo Capsule

**Status:** SIMULATION ONLY / research synthesis / not a wet-lab protocol  
**Scope:** portable digital representation of vesicle-associated biological timekeeping  
**Rule:** ADD MORE, NEVER ERASE; preserve source lineage and distinguish evidence from hypotheses.

## Purpose

This capsule connects three separate research areas without conflating them:

1. **Biological clocks:** cell-autonomous oscillators and circadian time-series.
2. **Vesicles:** extracellular vesicles (EVs), synthetic vesicles (SVs), and giant unilamellar vesicles (GUVs) as distinct entities.
3. **Portable data:** timestamps, molecular cargo annotations, sequence/reference identifiers, provenance, and validation status.

A vesicle can physically encapsulate clock-related molecules or a reconstituted oscillator. A digital capsule can preserve observations and metadata. Neither means that abstract time itself is a transferable molecular cargo.

## Evidence anchors

| ID | Evidence | What it supports | What it does not establish |
|---|---|---|---|
| E1 | Li et al., Nature Communications (2025), DOI: 10.1038/s41467-025-61844-5 | Reconstitution of KaiABC post-translational circadian oscillator in GUVs; single-vesicle tracking; oscillator fidelity depends on protein levels and vesicle size | A living mammalian cell clock, or EV-mediated transfer of an intact oscillator |
| E2 | Church et al., npj Biological Timing and Sleep (2025), DOI: 10.1038/s44323-025-00053-1 | Circadian regulation of EV biogenesis, cargo composition and release is a research-supported connection | That EVs universally carry a self-sustaining clock |
| E3 | MISEV2023, J Extracell Vesicles (2024), PMCID: PMC10850029 | Nomenclature, separation, characterization, controls, functional assays and reporting standards | A single universal marker or one-size-fits-all isolation method |
| E4 | Cell-Free Gene Expression Dynamics in Synthetic Cell Populations (2022), PMCID: PMC8787815 | Liposomes can encapsulate cell-free expression systems; membrane permeability affects expression dynamics | A complete autonomous circadian oscillator in every liposome |
| E5 | Minakawa & Yamashita (2024), DOI: 10.1186/s41232-024-00318-5 | EV-mediated intercellular information transfer and synchronization as a research direction | Direct proof of time transfer as a physical entity |

## Terminology guardrails

- **EV:** cell-released, lipid-bilayer-delimited particle that cannot replicate independently.
- **SV:** synthetic vesicle assembled de novo from molecular components; do not call it a naturally released EV.
- **GUV:** giant unilamellar vesicle; the relevant compartment used in the KaiABC synthetic-clock study.
- **Circadian oscillator:** biochemical network generating approximately 24-hour rhythms.
- **Cell-time data:** timestamped observations of oscillator phase, period, amplitude, cargo, cell state and experimental context.
- **Digital vesicle:** this project's portable data package; not a biological particle.

## Portable data model

Each observation should retain:
- sample_id, vesicle_type, source_system, collection_timestamp_utc, timezone, elapsed_time
- oscillator_system, molecular_components, sequence_accession, reference_genome_build (if applicable)
- phase, period, amplitude, reporter/readout, measurement_method, replicate_id
- temperature, light/dark conditions, media/context, storage and handling metadata
- source_doi_or_url, evidence_class, limitations, reviewer_status

Do not invent sequence accessions, genome builds, coordinates, measured values, timestamps, hashes or experimental outcomes. Unknown values remain `UNKNOWN`; unsupported records remain `HOLD`.

## MISEV-aligned quality gates

1. State source and operational nomenclature; avoid assuming exosome biogenesis without evidence.
2. Document pre-analytical variables and collection time.
3. Describe separation/concentration and storage.
4. Characterize by orthogonal methods; quantify particle abundance and assess non-vesicular co-isolates.
5. Report protein/RNA characterization and detection limits where relevant.
6. Include appropriate negative controls, dose-response and time-course controls for functional claims.
7. Preserve raw data, analysis version, provenance and reproducibility metadata.

## Research synthesis

The most direct proof-of-concept for vesicle-contained timekeeping is the 2025 KaiABC GUV reconstitution study (E1). The EV/circadian literature (E2) supports a separate connection: circadian state may regulate EV production, release and cargo. These are complementary but not interchangeable evidence streams.

**Current conclusion:** a research-backed synthetic vesicle can contain a biochemical oscillator; EVs can carry molecular information and show time-of-day-dependent biology. A portable digital capsule can encode those observations. An EV that transfers a complete, self-sustaining clock between mammalian cells remains unestablished by these sources.

## References

1. Li AZT, LiWang A, Subramaniam AB. Reconstitution of circadian clock in synthetic cells reveals principles of timekeeping. *Nature Communications*. 2025;16:6686. https://doi.org/10.1038/s41467-025-61844-5
2. Church JD, Kadukhina E, Aiello I, Finkielstein CV, et al. Circadian regulation of extracellular vesicle biogenesis, composition, and release. *npj Biological Timing and Sleep*. 2025;2:37. https://doi.org/10.1038/s44323-025-00053-1
3. Welsh JA, et al. Minimal information for studies of extracellular vesicles (MISEV2023): From basic to advanced approaches. *Journal of Extracellular Vesicles*. 2024. https://pmc.ncbi.nlm.nih.gov/articles/PMC10850029/
4. *Cell-Free Gene Expression Dynamics in Synthetic Cell Populations*. *ACS Synthetic Biology*. 2022. https://pmc.ncbi.nlm.nih.gov/articles/PMC8787815/
5. Minakawa T, Yamashita JK. Versatile extracellular vesicle-mediated information transfer: intercellular synchronization of differentiation and of cellular phenotypes, and future perspectives. *Inflammation and Regeneration*. 2024. https://doi.org/10.1186/s41232-024-00318-5

---
**Project status:** conceptual research capsule only. No biological sample, wet-lab procedure, molecular docking, genome coordinate validation, or clinical use is claimed.


## Related NEBULA philosophy and identity records

- Cross-system philosophy register: `../../archive/account-echo/NEBULA-CROSS-SYSTEM-PHILOSOPHY-ECHO-2026-12-08.md`
- Mintra symbolic identity (Mercury / 5): `identity/mintra-mercury-05.md`
- Canon index: `../../docs/NEBULA_CANON_INDEX.md`

These are conceptual and archival cross-links only. Buddhist terminology is not treated as a biological mechanism, and the Time-Cell research remains distinct from project metaphors about spirit, wisdom, or consciousness.
