# N001 Lanthanide 59–66 extension to Ion & Trace Element Matrix

**Parent matrix:** `N001-ION-MATRIX-001`  
**Extension:** `N001-LANTHANIDE-59-66-001`  
**Mode:** `SIMULATION_ONLY` · **Version:** `NO_VERSION`

## Included elements
| Z | Element | Main chemical reference | Material context |
|---:|---|---|---|
| 59 | Praseodymium (Pr) | Predominantly Pr3+; selected Pr4+ compounds | Alloys, magnets, optical glass |
| 60 | Neodymium (Nd) | Predominantly Nd3+ | Nd-Fe-B magnets, Nd:YAG and doped glass |
| 61 | Promethium (Pm) | Pm3+; all isotopes radioactive | Radioisotope reference only |
| 62 | Samarium (Sm) | Sm3+; Sm2+ in selected chemistry | Sm-Co magnets, optical materials |
| 63 | Europium (Eu) | Eu3+; Eu2+ in selected compounds | Red/blue phosphors and luminescent materials |
| 64 | Gadolinium (Gd) | Predominantly Gd3+ | Magnetic materials; MRI compounds only as chelated agents |
| 65 | Terbium (Tb) | Tb3+; selected Tb4+ chemistry | Green phosphors, magnetostriction |
| 66 | Dysprosium (Dy) | Predominantly Dy3+ | Nd-based magnets, Tb-Dy-Fe materials |

## Matrix boundary
The existing Mn / Fe / Zn / Ca physiological axes remain intact. The eight lanthanides are a separate chemical/materials subgraph. They are **not classified as essential human trace nutrients**, not inserted into MnSOD/SOD2, Fe-SOD or Cu/Zn-SOD cofactor definitions, and not assigned to human mineral-homeostasis transport pathways.

Gd3+ is not Ca2+. MRI contrast materials use chelated gadolinium compounds; this record does not describe administration or clinical decision-making. Pm has no stable isotope and no standard atomic weight; do not treat a representative isotope mass as a standard atomic weight.

## Synthetic test fixtures
`LANTHANIDE_SYNTHETIC_TEST_FIXTURES.json` contains arbitrary mock detector counts for parser and schema tests only. They are not concentrations, measurements, isotope abundances, biological samples or exposure values.

## Files
- `LANTHANIDE_59_66_REFERENCE.json`: eight source-linked element records; Pm reuses existing canonical PR #41.
- Seven separate lanthanide JSON node files under `research/elements/lanthanides/`; Pm remains at its existing `research/elements/promethium/` reference path.
- `LANTHANIDE_SYNTHETIC_TEST_FIXTURES.json`: isolated synthetic software fixtures.
- `ION_TRACE_MATRIX.json`: append-only matrix extension and typed cross-links.
- `scripts/validate_ion_matrix.py`: static validation.
- `tests/test_ion_matrix_validation.py`: positive and negative tests.

## Sources
- CIAAW Standard Atomic Weights 2024: https://ciaaw.org/atomic-weights.htm
- NIST Periodic Table: https://www.nist.gov/system/files/documents/2019/07/10/nist_periodictable_june_2019-nocrop.pdf
- RSC element pages: Pr 59, Nd 60, Pm 61, Sm 62, Eu 63, Gd 64, Tb 65, Dy 66.
- RSC Advances 2025 review: https://pubs.rsc.org/en/content/articlepdf/2025/ra/d5ra03126e

No wet-lab execution, isotope production/handling, dosing, diagnosis, deployment, merge or account-wide fanout is authorized by this record.


## Conceptual room routing
The matrix includes metadata-only routes for M01–M06: element identity, materials/optics, knowledge graph, source archive, chemistry/safety reference and technology/supply-chain context. These are typed destinations for future review, not actual room writes or automatic fanout.
