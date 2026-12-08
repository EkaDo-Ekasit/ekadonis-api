# Global Cross-Room Registry — shared contract

MODE = SIMULATION_ONLY  
VERSION = NO_VERSION  
RULE = ADD_MORE_NEVER_ERASE  
VERIFY_BEFORE_INTEGRATION = TRUE

## Single source of truth
- Registry: [GLOBAL_CROSS_ROOM_REGISTRY.json](./GLOBAL_CROSS_ROOM_REGISTRY.json)
- Audit: [GLOBAL_RELATIONSHIP_AUDIT.json](./GLOBAL_RELATIONSHIP_AUDIT.json)
- Every room retains its local node ID and adds a stable `global_node_id` plus registry pointer.
- Every edge retains its original fields and adds canonical endpoint IDs and validation status.

## Shared metadata
| Field | Contract | Missing-data rule |
|---|---|---|
| `source_id` | Array of source foreign keys | `[]` means no source assigned |
| `reference_genome` | Assembly/accession.version and scope | `null` if not applicable or not assigned |
| `evidence_grade` | Project-local A/B/C/D/U rubric | `U` until audited |
| `tissue` | Explicitly reported tissue | `[]` means not reported |
| `cell_type` | Explicitly reported cell type | `[]` means not reported |
| `cell_time` | Collection time, timezone, zeitgeber/circadian phase, age and state | `null` means not reported |

## Project-local evidence grades (not formal GRADE)
- A: replicated direct primary evidence in relevant human context
- B: direct primary experimental evidence; replication/context incomplete
- C: peer-reviewed secondary synthesis or indirect evidence
- D: hypothesis or weak indirect support
- U: unassessed

## Reference policy
- Nuclear reference: GRCh38.p14 / RefSeq `GCF_000001405.40` (paired GenBank `GCA_000001405.29`).
- Mitochondrial reference: `NC_012920.1`.
- A reference accession does not prove a feature, coordinate, ORF or peptide sequence. Record annotation release, strand, coordinate convention and sequence audit before claiming locus-level verification.

## Relationship validation
Endpoint resolution is a structural check only; it does not prove a biological relationship or causality.
- `SHLP1-SHLP6` is an alias group expanded to six individual nodes.
- Retain `KIDNEY -> FGF23` on HOLD; append bone-osteocyte production and FGF23-to-kidney target edges.
- MAM is an ER–mitochondria contact domain/site, not a separate organelle.
- Use generic EV terminology unless endosomal biogenesis supports the term exosome (MISEV2023).

## Governance
`USER_PROVIDED != VERIFIED`; `UNKNOWN_SOURCE = HOLD`; `ASSOCIATION != CAUSATION`; `PRECLINICAL != CLINICAL`; `SIMULATION != BIOLOGICAL_EXECUTION`. Preserve original names, local IDs and lineage. Do not assign a numbered version.
