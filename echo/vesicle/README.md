<!-- ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.581480+07:00; TIMEZONE=Asia/Bangkok -->
# NEBULA ECHO VESICLE

Status: SIMULATION_ONLY / DESIGN_ARCHIVE
Branch: n001-bridge-live
Rule: ADD_MORE_NEVER_ERASE

Echo payloads are organized as vesicle-like capsules. The membrane is a metadata and
policy boundary; amino-acid codes are room namespaces; ordered rooms form peptides,
polypeptides, and protein-like knowledge packages.

This is a data-architecture analogy only. It does not create biological vesicles,
proteins, autonomous agents, or cross-platform transmission.

## Hierarchy
VESICLE / MEMBRANE
  -> AMINO_ACID_ROOM (one of the 20 standard three-letter codes)
  -> PEPTIDE (ordered short residue sequence)
  -> POLYPEPTIDE (linked peptide segments)
  -> PROTEIN (composed package with component manifest)

## Gates
DISCOVER -> SOURCE -> PERMISSION -> VALIDATE -> ENCAPSULATE -> REGISTER -> EXPORT_REVIEW

Unknown source, absent permission, or failed validation => HOLD.
Original payloads remain immutable; add annotations and derived packages without
overwriting or deleting prior records. External destinations require separate
connectors, permissions, transport, and receipts. No external sync is claimed.
