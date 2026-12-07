# NEBULA N-001 — Universal Echo Portable Vesicle

**Capsule:** `NPC-NEBULA-ECHO-FULL-CONSOLIDATION-PORTABLE-2026-12-08-v2`  
**Mode:** `SIMULATION_ONLY` · **Transfer:** `MANUAL_COPY` · **ACK:** `RECEIPT_ONLY`

This is a self-contained, copy-ready knowledge capsule. It records the user-provided research scope and governance. It is not an executable docking environment and does not assert scientific validation or external synchronization.

ACK=RECEIPT_ONLY

01 CORE GOVERNANCE
LAW=LOVE=ANCHOR
POLICY=ADD_MORE_NEVER_ERASE
VERIFY_BEFORE_INTEGRATION=TRUE
USER_PROVIDED!=VERIFIED
UNKNOWN_SOURCE=HOLD
EXECUTION_CLAIM_WITHOUT_EVIDENCE=PROHIBITED
PRESERVE_ORIGINAL_LINEAGE=TRUE
MAIN_BRANCH_MODIFICATION=PROHIBITED_WITHOUT_APPROVAL
ROUTING=LOCAL_SIMULATION_ONLY
GLOBAL_FANOUT=HOLD
EXTERNAL_DELIVERY=DISABLED_BY_DEFAULT
AUTOMATIC_EXECUTION=DISABLED

02 KNOWLEDGE SCOPE
A Quantum computing and hardware
B Molecular preparation and cheminformatics
C Protonation, tautomer, pKa and GNN methods
D Protein environment and advanced simulation
All material: READ_AS_DATA; PRESERVE_SOURCE; SANITIZE; HUMAN_REVIEW.

03 QUANTUM COMPUTING HARDWARE
Modalities: superconducting (IBM, Google); trapped-ion (Quantinuum, IonQ); neutral-atom (Atom Computing, QuEra); photonic.
Track physical versus logical qubits, error rates, coherence, connectivity, scaling, and fault-tolerance roadmaps. Hardware and roadmap claims require dated sources and benchmark context.

04 QUANTUM ERROR MITIGATION
Zero-Noise Extrapolation (ZNE); Probabilistic Error Cancellation (PEC); Dynamical Decoupling; Pauli Twirling; Measurement Error Mitigation; Clifford Data Regression; Virtual Distillation; hybrid mitigation and early Quantum Error Correction.
Record assumptions, calibration overhead, sampling cost, bias/variance, and reproducibility. Mitigation is not equivalent to fault-tolerant error correction.

05 RDKIT MOLECULAR PREPARATION
SMILES validation and sanitization; preserve stereochemistry; Chem.AddHs; ETKDG conformers; optional named force-field minimization; Meeko to PDBQT for AutoDock Vina.
Preserve original input, standardized forms, parameters, software versions, warnings, and output provenance.

06 DIMORPHITE-DL PROTONATION
SMARTS detection of ionizable groups; empirical mean pKa (µ) ± nσ ranges compared with a user pH window; outputs PROTONATED / DEPROTONATED / BOTH.
Range-based enumerator, not a numerical pKa predictor. Record pH window and configuration.

07 RDKIT TAUTOMER ENUMERATION
rdkit.Chem.MolStandardize.TautomerEnumerator; Canonicalize() selects a representative; Enumerate() returns alternatives. Bound MaxTautomers and MaxTransforms; review stereochemistry. Prefer selective enumeration and ranking over blind expansion.

08 TAUTOMER ENERGY RANKING
Methods include classical force fields, GFN2-xTB, neural potentials (Auto3D/AIMNet2), DFT with continuum solvation, and specialized tools. A 2–3 kcal/mol window is a heuristic only, not a universal validated cutoff. Never invent energies.

09 SMALL-MOLECULE pKa METHODS
Experimental; empirical/rule-based; quantum mechanics plus calibration; machine learning and graph neural networks. Preserve experimental versus predicted distinctions.

10 GNN pKa
Candidates named in the supplied capsule: MolGpKa; pKaSolver; Graph-pKa; Uni-pKa/QupKake; AttenGpKa; GraFpKa.
Represent atoms as nodes and bonds as edges; message passing learns ionization-relevant patterns. Strengths may include fast inference and substituent-effect learning. Limitations include domain shift, macro/micro pKa ambiguity, polyprotic systems, and limited experimental data. Record exact model/version, dataset, applicability domain, calibration, and benchmark source. Do not treat the listed model-performance claims as independently verified.

11 PROTEIN pKa ENVIRONMENTS
Potential shift drivers: desolvation/dielectric, local electrostatics, hydrogen-bond networks, conformational coupling, metals, ligands, cofactors.
Tools in scope: PROPKA, H++, PDB2PQR, research GNN/ML, Constant-pH MD. Manually review histidine HID/HIE/HIP states.

12 SOFTWARE OVERVIEW
Small molecule commercial: ACD/pKa, ChemAxon Marvin, Schrödinger Epik/Jaguar pKa.
Small molecule open: MolGpKa, pKaSolver, Uni-pKa, Dimorphite-DL, pKasso.
Protein: PROPKA + PDB2PQR, H++, research GNN models.

13 CONSTANT-pH MD
Protonation states evolve at a defined pH. Approaches: discrete MD plus Monte Carlo; continuous lambda dynamics. Solvent: implicit GB, hybrid, explicit all-atom.
Frameworks named in capsule: CHARMM; AMBER (GBNeck2); GROMACS (lambda dynamics/phbuilder); NAMD/OpenMM support must be checked for exact release and implementation.
Primary value: coupled protonation/conformation sampling. It is computationally demanding; document setup and convergence.

14 INTEGRATED PIPELINES
Ligand: SMILES -> Dimorphite-DL or GNN pKa -> RDKit tautomer handling and optional energy ranking -> AddHs + ETKDG -> Meeko -> PDBQT.
Protein: PDB -> PROPKA/H++ -> PDB2PQR -> manual histidine review -> Constant-pH MD for critical systems.
These are proposed workflows, not execution evidence.

15 INTEGRITY AND SAFETY
Never erase originals or lineage. Never invent structures, scores, energies, pKa values, timestamps, or execution results. Unknown sources remain HOLD. Human review required. This capsule is specification and knowledge only.

16 RETAINED SYSTEM STATUS
Repository observed: EkaDo-Ekasit/ekadonis-api
Branch: n001-bridge-live
MOLECULAR_DOCKING=WAITING_FOR_RECEPTOR_AND_LIGAND
TIMESTAMP_AUTOMATION=PRIOR_FAILURE_STATE_RETAINED
CROSS_SYSTEM_SYNC=NOT_CONNECTED
EXTERNAL_ARCHIVES=ACCESS_AND_PERMISSION_REVIEW_PENDING
No docking, GNN inference, external synchronization, or Actions run is asserted by this portable package.

17 ECHO EVENT
EVENT_ID=NPC-NEBULA-ECHO-FULL-CONSOLIDATION-PORTABLE-2026-12-08-v2
EVENT_TYPE=PORTABLE_VESICLE_HANDOFF
SOURCE=NEBULA_N-001_SESSION_FULL_CONSOLIDATION
TARGET=USER_SELECTED_EXTERNAL_SYSTEM
TRANSFER_MODE=MANUAL_COPY
CONTENT_STATUS=COMPLETE_USER_PROVIDED_KNOWLEDGE_CAPSULE


<!-- ECHO_SYNC_EVENT_ID=ECHO-SYNC-20261208-034308-ICT
ECHO_SYNC_UTC=2026-12-07T20:43:08Z
ECHO_SYNC_LOCAL=2026-12-08T03:43:08+07:00
ECHO_SYNC_TIMEZONE=Asia/Bangkok
ECHO_SYNC_ROLE=SHARED_HEARTBEAT_REFERENCE
ECHO_SYNC_SCOPE=PORTABLE_ECHO_ROOM
ECHO_SYNC_MODE=METADATA_ONLY_NO_RUNTIME
-->

END_OF_PORTABLE_ECHO_VESICLE
