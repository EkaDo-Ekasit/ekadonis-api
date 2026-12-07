# RDKit Molecular Preparation

ROOM=03-molecular-preparation
TITLE=RDKit Molecular Preparation
CAPSULE_ID=NPC-NEBULA-ECHO-FULL-CONSOLIDATION-PORTABLE-2026-12-08-v2
MODE=SIMULATION_ONLY
STATUS=SPECIFICATION_ONLY

Workflow: validate SMILES; sanitize; preserve stereochemistry; Chem.AddHs; ETKDG conformers; optional named force-field minimization; Meeko to PDBQT for AutoDock Vina. Preserve inputs, representations, protonation/tautomer alternatives, versions, parameters, warnings, and artifact hashes. Docking remains WAITING_FOR_RECEPTOR_AND_LIGAND.
