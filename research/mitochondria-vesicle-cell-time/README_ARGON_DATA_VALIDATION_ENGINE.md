# N001 Argon Data Validation Engine

Append-only module composed with the existing O2/CO2/isotope and H2 validation stack.

## Scientific scope
- Ar is a noble element; ordinary chemical reactions and human metabolism do not synthesize elemental argon.
- Industrial argon is recovered from air-separation processes, commonly cryogenic separation/rectification with nitrogen and oxygen.
- K-Ar and 40Ar/39Ar geochronology require standards, corrections and closed-system assumptions.
- Bulk concentration, gas inventory, isotope ratios and radiogenic-age inference are distinct outputs.

## QC domains
1. Timestamp provenance, ordering, duplicates and gaps.
2. Gas composition with wet/dry basis and fraction closure.
3. Headspace inventory from Ar mole fraction, absolute pressure, volume and temperature; dissolved Ar only if measured.
4. Traceable Ar calibration: instrument, standard, timestamp and reference/observed points.
5. Isotope-ratio metadata, mass-bias and blank-correction status.
6. Complete-boundary Ar mass balance with uncertainty tolerance.
7. Upstream O2/CO2/H2 checks delegated to existing engines.

## Guardrails
- Net inventory change is not gross source/sink flux.
- Isotope ratio is not bulk concentration.
- K-Ar/Ar-Ar age must not be reported without sample preparation, standards, atmospheric/excess/radiogenic corrections, irradiation/interference corrections and closed-system assessment.
- Biological/medical Ar literature is experimental context only, not clinical advice or proof of efficacy.
- PASS means configured data QC only, not purity, age, mechanism, clinical benefit or safety certification.

Run: `python n001_argon_data_validation.py input.json --output report.json`

Offline research QC only; no instrument control or operational gas-separation instructions.


## Integration audit note
The Argon module is linked to the O2/CO2/H2 validation stack. A first CI attempt exposed a pre-existing malformed escaped newline in the upstream H2 engine; that syntax line was repaired on this branch. The next integrated test run must be observed before claiming CI success.
