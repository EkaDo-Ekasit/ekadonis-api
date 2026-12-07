<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.617589+07:00; TIMEZONE=Asia/Bangkok -->
# Echo Vesicle Molecular Docking Research Layer

This layer adds a real, reproducible molecular-docking workflow to the existing
20-room amino-acid archive. It does not reinterpret folder nesting as molecular
bonds or claim that docking has been executed.

## Correct structural model
Amino-acid codes identify residues in a polymer sequence. Residues form a peptide
chain; longer chains form polypeptides/proteins. A molecular structure is an
atomic 3D coordinate model (typically PDBx/mmCIF/PDB), not a nested folder tree.
Docking is normally between a prepared receptor and a prepared ligand, with a
defined search box.

## Workflow
1. Select a biologically relevant receptor entry/chain/assembly from RCSB PDB.
2. Select ligand from a documented chemical component/source (CCD or other cited source).
3. Inspect biological assembly, missing residues/atoms, alternate conformations,
   waters, ions, cofactors and binding-site evidence.
4. Prepare receptor and ligand as PDBQT using a documented preparation toolchain;
   record protonation, tautomer, charges and atom typing.
5. Define search center and dimensions in angstroms from structural evidence.
6. Run `vina_runner.py` with AutoDock Vina; archive exact parameters, version,
   seed and pose output.
7. Validate by redocking/cross-docking where a reference pose exists, report RMSD,
   controls and uncertainty. Vina scores are model scores, not measured affinities.

## Run
Install AutoDock Vina according to its official documentation, then:
```bash
python vina_runner.py --receptor receptor.pdbqt --ligand ligand.pdbqt \
  --center X Y Z --size SX SY SZ --exhaustiveness 8 --poses 9 --out poses.pdbqt
```
This runner requires already-prepared PDBQT inputs. It does not fetch, prepare,
or validate biological structures automatically.

## Folder mapping
The 20 amino-acid folders remain sequence/residue knowledge rooms. Their five
format files are shared templates whose room code is derived from the folder path.
Use a full sequence and a separate structure record to define peptide/protein
constructs. Preserve original vesicle/peptide/polypeptide/protein lineage.

## Safety and provenance
SIMULATION_ONLY until a documented local run exists. USER_PROVIDED != VERIFIED.
UNKNOWN SOURCE = HOLD. External sync = NOT_CONNECTED. No clinical validation implied.

## Authoritative references
- AutoDock Vina: https://autodock-vina.readthedocs.io/
- Vina Python API: https://autodock-vina.readthedocs.io/en/latest/docking_python.html
- Vina basic workflow and exhaustiveness: https://autodock-vina.readthedocs.io/en/stable/docking_basic.html
- RCSB PDB APIs: https://www.rcsb.org/docs/programmatic-access/web-apis-overview
- RCSB PDB/CCD downloads: https://www.rcsb.org/docs/programmatic-access/file-download-services
