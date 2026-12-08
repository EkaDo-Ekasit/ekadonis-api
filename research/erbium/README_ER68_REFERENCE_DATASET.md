# N001 Erbium (Er-68) Reference Dataset

- Atomic number: 68; symbol: Er; element: erbium.
- Dataset mode: SIMULATION_ONLY; version: NO_VERSION; append-only.
- Reference values are sourced and attributed field-by-field; synthetic test fixtures are stored separately and prefixed SYNTH-.
- Six naturally occurring stable isotopes are represented: 162, 164, 166, 167, 168 and 170.
- The reference isotope abundance values in this dataset are the NIST tabulated rounded values and sum to 100.00%.
- This is a reference-data and software-QC artifact. It is not physical erbium synthesis, a laboratory measurement, an assay result, or a certified reference material.

## Source registry
- Royal Society of Chemistry: https://periodic-table.rsc.org/element/68/erbium
- PubChem / IUPAC CIAAW / NIST PML: https://pubchem.ncbi.nlm.nih.gov/element/68
- NIST PML atomic data: https://physics.nist.gov/PhysRefData/Handbook/Tables/erbiumtable1.htm
- NIST Chemistry WebBook: https://webbook.nist.gov/cgi/cbook.cgi?Name=Erbium

## Synthetic controls
- abundance closure pass
- abundance overflow HOLD
- missing isotope HOLD
- isotope mass ordering HOLD

Run: `python -m unittest discover -s research/erbium/tests -v`
