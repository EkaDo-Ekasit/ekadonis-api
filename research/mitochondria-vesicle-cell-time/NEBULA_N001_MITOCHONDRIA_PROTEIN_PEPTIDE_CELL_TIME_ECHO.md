# NEBULA N-001 — Mitochondria / Protein / Peptide / Cell-Time Vesicle Echo

CAPSULE_ID=NEBULA_N001_MITOCHONDRIA_PROTEIN_PEPTIDE_CELL_TIME_ECHO
PROJECT=NEBULA N-001
BRANCH=n001-bridge-live
RECORDED_DATE=2026-12-08
TIMEZONE=Asia/Bangkok
MODE=SIMULATION_ONLY
VERSION_POLICY=NO_VERSION
PRESERVATION=ADD_MORE_NEVER_ERASE
PARENT_CAPSULE=NEBULA_N001_VESICLE_CELL_TIME_ECHO

## Purpose
A portable, evidence-linked research data model for representing mitochondrial cargo, protein/peptide targeting annotations, and vesicle-associated cell-time signals. This is a digital research capsule, not a biological vesicle, treatment, or wet-lab protocol.

## Architecture layers
LAYER_1=VESICLE_CONTAINER
LAYER_2=MITOCHONDRIAL_CARGO
LAYER_3=PROTEIN_AND_PEPTIDE_ANNOTATION
LAYER_4=CELL_TIME_OSCILLATOR
LAYER_5=MEASUREMENT_AND_PROVENANCE

## Vesicle taxonomy — do not merge categories
EV=EXTRACELLULAR_VESICLE
MDV=MITOCHONDRIA_DERIVED_VESICLE
MITOEV=MITOCHONDRIAL_EXTRACELLULAR_VESICLE
SV=SYNTHETIC_VESICLE
GUV=GIANT_UNILAMELLAR_VESICLE
DIGITAL_VESICLE=PORTABLE_DATA_PACKAGE_NOT_BIOLOGICAL_PARTICLE

MDV and mitoEV are related but not interchangeable. MDVs bud from mitochondria and can route selected cargo toward lysosomes, peroxisomes, multivesicular bodies or EV pathways. MitoEVs are extracellular vesicle populations with mitochondrial material; cargo may range from selected proteins/lipids/nucleic acids to mitochondrial fragments or, in selected contexts, intact mitochondria. Cargo and destination must be demonstrated for each study.

## Cargo ontology
MITOCHONDRIAL_CARGO:
- protein: OMM / IMM / IMS / matrix; record exact protein and evidence
- nucleic_acid: mtDNA / mitochondrial RNA; record molecule and assay
- lipid: identify lipid species where measured
- organelle_material: fragment / intact mitochondrion; require structural and functional evidence
- metabolite_or_cofactor: exact identity and assay required

PROTEIN_PEPTIDE_ANNOTATION:
- MTS=MITOCHONDRIAL_TARGETING_SEQUENCE; a protein-targeting signal, not a vesicle-loading guarantee
- TOM_TIM_IMPORT=MITOCHONDRIAL_IMPORT_PATHWAY_ANNOTATION
- PEPTIDE_ID=UNKNOWN_UNTIL_USER_TERM_OR_SEQUENCE_IS_DEFINED
- DRIVE_PEPTIDE_TERM=UNKNOWN_HOLD
- Do not silently reinterpret "drive peptide" as MTS. MTS is included as a plausible adjacent annotation only; exact intended peptide remains unresolved until specified.
- A targeting sequence that supports protein import into mitochondria does not itself prove vesicle encapsulation, cellular uptake, endosomal escape, or functional delivery.

## Cell-time layer
OSCILLATOR_REFERENCE=KAIABC_POST_TRANSLATIONAL_OSCILLATOR
SYNTHETIC_CONTAINER_REFERENCE=GUV
SIGNALS=PHASE_PERIOD_AMPLITUDE
READOUT=FLUORESCENCE_OR_OTHER_SOURCE_SPECIFIED_ASSAY
TIME_TRANSFER_STATUS=UNKNOWN
KAIABC_GUV_AUTONOMOUS_RHYTHM=SUPPORTED_IN_PUBLISHED_SYNTHETIC_SYSTEM
EV_TRANSFER_OF_COMPLETE_SELF_SUSTAINING_CLOCK=UNKNOWN

KaiABC-GUV published work supports autonomous circadian oscillations in an engineered synthetic-cell system. It does not establish that mitochondrial cargo or extracellular vesicles carry a complete circadian oscillator, nor that a mammalian clock can be transferred as a functional unit.

## Minimum data record
record_id
sample_id
vesicle_class
vesicle_origin
membrane_composition_if_known
mitochondrial_cargo_class
cargo_identity
protein_accession_or_sequence_id
peptide_name_or_sequence_id
targeting_annotation
subcellular_compartment
cargo_assay
vesicle_characterization_method
recipient_system
uptake_evidence
endosomal_escape_evidence
functional_delivery_evidence
oscillator_system
phase_value_and_unit
period_value_and_unit
amplitude_value_and_unit
readout_method
timestamp_iso8601
timezone
source_doi_pmid_pmcid
evidence_class
limitations
reviewer_status

## Evidence register
E1 | PRIMARY_RESEARCH | 2025 | DOI:10.1038/s41467-025-61844-5 | KaiABC post-translational oscillator reconstituted in GUVs; single-vesicle circadian oscillations reported.
E2 | REVIEW | 2026 | PMCID:PMC13078680 | MDV and mitoEV biology, cargo classes, trafficking and quality-control pathways.
E3 | REVIEW | 2024 | DOI:10.1016/j.phrs.2024.107307 | EV–mitochondria interactions and mitochondrial material transfer; mechanisms and limitations.
E4 | REVIEW | 2024 | DOI:10.1016/j.mito.2024.101935 | EVs as carriers for mitochondrial components and organelles.
E5 | REVIEW | 2024 | DOI:10.1111/febs.17103 | MDV formation, selective protein/lipid cargo and intracellular routing.
E6 | REVIEW | 2024 | PMCID:PMC11452304 | Mitochondrial inner-membrane protein insertion and TOM/TIM pathways; MTS terminology.
E7 | REVIEW | 2024 | DOI:10.1038/s41392-024-02081-y | Engineered mitochondria and targeting strategies, including MTS domains.

## Evidence grading
SUPPORTED: only the specific result demonstrated by a cited publication.
REVIEW_SUPPORTED: mechanism discussed in review literature; verify primary studies before stronger claims.
UNKNOWN: not established by current sources in this capsule.
HOLD: ambiguous term, missing sequence/accession, unverified cargo, or unsupported functional claim.
USER_PROVIDED!=VERIFIED
REFERENCE_GENOME_OR_PROTEOME=REQUIRED_WHEN_SEQUENCE_LEVEL_ANALYSIS_IS_REQUESTED
NO_INVENTED_ACCESSIONS_OR_SEQUENCES

## Validation boundaries
WET_LAB=NOT_EXECUTED
CLINICAL_VALIDATION=NOT_ESTABLISHED
THERAPEUTIC_DELIVERY=NOT_ESTABLISHED
COMPLETE_CLOCK_TRANSFER_BY_EV=UNKNOWN
MITOCHONDRIAL_CARGO_FUNCTIONALITY=REQUIRES_CASE_SPECIFIC_EVIDENCE
GITHUB_ACTIONS=NOT_CLAIMED
RUNTIME_ACTIVATION=FALSE

## Guardrails
LAW=LOVE=ANCHOR
VERIFY_BEFORE_INTEGRATION
UNKNOWN_SOURCE=HOLD
ADD_MORE_NEVER_ERASE
SIMULATION_ONLY


## User clarification — mitochondrial-derived peptides (MDPs)
USER_TERM_AS_RECEIVED=Mito organelle mitochondria drive peptide
INTERPRETED_TERM_FOR_RESEARCH=MITOCHONDRIA_DERIVED_PEPTIDES (MDPs)
INTERPRETATION_STATUS=PROVISIONAL_TERM_MAPPING; confirm exact intended meaning if "drive peptide" means a different engineered peptide.

MDPs are short bioactive microproteins encoded by short ORFs within mitochondrial DNA (mtDNA). Published MDPs commonly discussed are Humanin, MOTS-c, and SHLP1–6 (eight described peptides in the cited reviews). They are signaling/regulatory peptides associated with mitochondrial-to-cell and systemic communication; they are not MTS import sequences and should not be described as a proven mechanical "drive" for transporting an organelle.

GENOMIC_ORIGIN:
- MOTS-c: MT-RNR1 (mitochondrial 12S rRNA region)
- Humanin and SHLP1–6: MT-RNR2 (mitochondrial 16S rRNA region)

MDP_VESICLE_ASSOCIATION=RESEARCH_QUESTION; do not assume every MDP is vesicle-encapsulated or that MDP loading transports an intact mitochondrion.
MDP_AS_CARGO=REQUIRES_DIRECT_ASSAY
MDP_AS_SIGNAL=SUPPORTED_AS_RESEARCH_CONCEPT; physiological roles vary by peptide and model
MTS=SEPARATE_PROTEIN_IMPORT_SIGNAL; NOT_SYNONYMOUS_WITH_MDP

ADDED_REFERENCES:
- Miller et al., J Clin Invest 2022;132(9):e158449. DOI:10.1172/JCI158449; PMID:35499074; PMCID:PMC9057581.
- Kim et al., Am J Physiol Endocrinol Metab 2020;319:E659-E666. DOI:10.1152/ajpendo.00249.2020; PMID:32776825; PMCID:PMC7750512.
- Mitochondrial-derived peptides: Antidiabetic functions and evolutionary perspectives. PMCID:PMC10838678 (2024).
- Gruschus et al., Scientific Reports 2023;13:14110. DOI:10.1038/s41598-023-41053-0.

EVIDENCE_LIMITS:
- MDP biology does not establish a vesicle delivery platform by itself.
- No complete cell-time oscillator transfer via MDPs or EVs is established here.
- No therapeutic or clinical use is asserted.
- Preserve "drive peptide" as the user's original wording; map to MDP provisionally, not as a verified synonym.
