# Room Audit — Genome & Epigenome Atlas

**Branch:** n001-room-evidence-20261208  
**Mode:** SIMULATION_ONLY / NO_VERSION / append-only

## External → internal review

- **VERIFIED SOURCE:** NCBI provides the human mitochondrial reference sequence `NC_012920.1` and states that the RefSeq mitochondrial sequence is identical to INSDC `J01415.2` in sequence and feature annotation. Source IDs: `SRC-NCBI-MT-REFSEQ`, `SRC-NCBI-REFSEQ-HUMAN`.
- **INTERNAL VERIFIED:** Existing room `crosslinks.json` and global cross-room registry exist on `n001-bridge-live`.
- **HOLD:** Coordinate-level Humanin/MOTS-c/SHLP annotation is not promoted here until sequence version, strand, reading frame, mitochondrial genetic code, and NUMT exclusion are independently checked.
- **HOLD:** Nuclear genome and mitochondrial genome records must remain separate reference spaces; mitochondrial accession is not a substitute for nuclear assembly/version.

## Missing layer added

This audit record links the room to the external source register and defines the minimum acceptance fields for coordinate-level annotations: accession.version, assembly, feature coordinates, strand, frame, translation table, source citation, NUMT screening method, and review status.

## Status

VERIFIED = reference sequence source and existing room files. SYNTHETIC = none. CI_NOT_RUN = no workflow evidence. HOLD = unvalidated coordinate-level annotations.
