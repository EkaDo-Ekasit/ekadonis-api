# N001 Ion Matrix Automated Validation

**Scope:** Matrix schema and evidence integrity; reference-only, simulation-only.

## Checks
1. Matrix identity, governance flags, and NO_VERSION policy.
2. Exactly four expected element nodes and their canonical record/path identities.
3. Unique source-register IDs and HTTPS source URLs.
4. Cross-link endpoints, evidence status, resolvable source IDs, and non-empty HOLD boundaries.
5. Cofactor specificity: Mn for mammalian MnSOD/SOD2; Fe-SOD remains a distinct enzyme family; SOD1 identifies both Cu and Zn with their distinct roles.
6. Mitochondrial redox boundaries, including downstream H2O2 handling and context-specific iron/Fenton chemistry.
7. Separate calcium, iron, zinc, and manganese homeostasis axes.
8. M01-M06 cross-link targets, source-artifact lineage, synthetic/measured separation, and safety exclusions.

## Commands
```bash
python -m unittest discover -s tests -p "test_ion_matrix_validation.py" -v
python scripts/validate_ion_matrix.py
```

For an integration checkout that contains all four source JSON records:
```bash
python scripts/validate_ion_matrix.py --require-source-files
```

The strict file-presence option is intentionally not used in this PR's CI because the four canonical source records are currently on separate open PR branches (#30-#33). Metadata validation must not be misreported as proof that those files are already present in the base branch.

## Source reconciliation
Citation IDs that cannot yet be matched to a bibliographic source are retained in `source_register` with `status: UNKNOWN_SOURCE_HOLD`, an empty URL, and a mandatory hold boundary. The validator rejects unresolved IDs absent from the register and rejects invented URLs for HOLD entries.

## Governance
- This is static reference validation, not biological/clinical validation.
- No supplement dosing, diagnosis, chemical preparation, wet-lab execution, or instrument control.
- Synthetic fixtures (if added later) must be stored separately from measured data.
- A passing workflow proves only that the implemented structural assertions passed.
- No account-wide or all-room update is implied by this repository-scoped workflow.
