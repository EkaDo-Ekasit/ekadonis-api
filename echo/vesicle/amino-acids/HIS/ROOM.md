<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.596750+07:00; TIMEZONE=Asia/Bangkok -->
# Echo Vesicle — Molecular Docking Room Template

**Room identity:** derive the three-letter amino-acid code from this directory name.
**Status:** RESEARCH_TEMPLATE / NOT_YET_RUN / SIMULATION_ONLY.

## Scientific boundary
This room represents one standard amino-acid residue/code in the sequence archive.
It is not, by itself, a complete protein receptor or a small-molecule ligand.
Real molecular docking evaluates a prepared ligand against a prepared receptor
within a defined three-dimensional search region. A peptide/polypeptide/protein
must be represented by an actual sequence and a 3D structure; folder nesting is
only the archive's organizational metaphor.

## Required provenance
- Receptor: PDBx/mmCIF or PDB source accession, chain, biological assembly, source URL.
- Ligand: CCD component ID or external chemical identifier, structure source and format.
- Preparation: protonation/tautomer state, missing atoms/residues, waters/ions policy,
  charges/atom types, software and version.
- Docking: AutoDock Vina version, scoring function, box center/size (angstrom),
  exhaustiveness, number of poses, random seed, command and output checksums.
- Validation: redocking/cross-docking protocol, RMSD method/cutoff, controls,
  replicate strategy and limitations.

## Execution gate
Only run `vina_runner.py` after receptor and ligand have been prepared as PDBQT
and the binding-site box has been justified. No structures are downloaded by this
template. No docking result is implied by the presence of these files.

## Data integrity
Preserve source files and lineage; additions only. Unknown source, missing
permission, ambiguous structure, or failed preparation => HOLD.
External synchronization: NOT_CONNECTED. Clinical validation: NOT_ESTABLISHED.

## References
- AutoDock Vina documentation: https://autodock-vina.readthedocs.io/
- Vina Python scripting: https://autodock-vina.readthedocs.io/en/latest/docking_python.html
- RCSB PDB APIs: https://www.rcsb.org/docs/programmatic-access/web-apis-overview
- RCSB file downloads / CCD: https://www.rcsb.org/docs/programmatic-access/file-download-services
