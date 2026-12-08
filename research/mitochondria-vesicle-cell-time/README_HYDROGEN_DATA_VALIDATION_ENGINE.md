# N001 Integrated O2 / CO2 / H2 Data Validation Engine
Mode: SIMULATION_ONLY / NO_VERSION / ADD_MORE_NEVER_ERASE

This extension composes the existing offline O2/CO2/isotope engine with hydrogen-specific QC. The original engine and schema remain unchanged.

## Run
```bash
python3 research/mitochondria-vesicle-cell-time/n001_hydrogen_data_validation.py integrated_input.json --output qc_report.json
```
Exit 0 = PASS or PASS_WITH_WARNINGS; exit 2 = HOLD.

## Hydrogen checks
- H2 inventory time series: timezone-aware timestamps, duplicates/order/gaps, finite values.
- Headspace H2 inventory: ideal-gas calculation from H2 mole fraction, absolute pressure, headspace volume and absolute temperature; optional dissolved H2 is included only when supplied as measured mol.
- Net inventory flux is reported as net apparent inventory change only. It is not gross H2 production or gross uptake.
- Gross production and uptake are separate, nonnegative, method-backed input streams; missing streams trigger HOLD.
- Gas composition: named component mole fractions, explicit H2, wet/dry basis, and sum-to-one tolerance.
- Calibration: reuses the base engine's calibration records and policy; instrument/standard/time provenance remains required.
- Hydrogenase evidence: gene, transcript, protein and activity are distinct evidence levels. Molecular evidence is never converted into flux. Direct activity claims require direct H2 measurement.
- Hydrogen atom balance: H atom molar inputs = outputs + accumulation within declared uncertainty tolerance, with complete system boundary and all H-bearing streams accounted.

## Integrated O2/CO2 rules
Existing O2, CO2 and oxygen-isotope validation remains delegated to `n001_data_validation_engine.py`. No universal O2:CO2 ratio is assumed. O2 evolution from water oxidation and CO2 fixation are separate measurements/processes.

## Limitations
No experimental dataset, instrument calibration, biological assay or CI execution is supplied by this code addition. Thresholds and calibration policies must be justified by the instrument, certified standards, protocol and uncertainty budget. A PASS means configured data QC only; it does not establish biological mechanism, clinical benefit, organism identity, process safety or causal relationships. Offline research QC only; no instrument control or operational hydrogen production/handling procedure.
