# N001 Neon Research and Data Validation Engine

**Mode:** SIMULATION_ONLY · **Version:** NO_VERSION · **Rule:** ADD_MORE_NEVER_ERASE

## Element identity and correct interpretation
Neon (Ne) is element 10, a monatomic noble gas under ordinary conditions. Ordinary chemical or biological reactions do not synthesize neon atoms. Industrial neon is recovered as a trace constituent of air-separation streams and purified; this is separation/recovery, not elemental synthesis. Specific neon isotopes can be produced by nuclear reactions in specialized contexts, which is a distinct field and is not operationalized here.

## Evidence layers
- Bulk gas composition / Ne mole fraction
- Inventory (P, V, T, composition; optional dissolved amount only if measured)
- Net inventory change, never mislabeled gross source/sink flux
- Stable isotope ratios: 20Ne, 21Ne, 22Ne
- Reference composition, mass discrimination, blank and interference corrections
- Purity/trace impurity profile and traceable calibration
- Complete system boundary and Ne material balance

## Natural stable isotope reference
IUPAC reference mole fractions: 20Ne 0.9048, 21Ne 0.0027, 22Ne 0.0925. Treat these as reference values, not a universal fixed composition for geological, cosmogenic or processed samples. 21Ne and 22Ne can include nucleogenic/cosmogenic components; physical fractionation and source mixing can alter measured ratios.

## Industrial context
Industrial supply chains recover neon from cryogenic air separation units, followed by dedicated purification and quality analysis. Recovery, purification, recycling and blending are distinct operations. No plant design or operating instructions are provided.

## QC engine
- Composes existing N001 Argon → Hydrogen → O2/CO2 validator chain.
- Checks wet/dry gas basis and gas fraction closure.
- Requires explicit Ne calibration provenance and calibration fit.
- Calculates ideal-gas headspace inventory only from absolute pressure, measured Ne fraction, volume and temperature; optional dissolved Ne must be measured.
- Separates bulk composition from isotope ratios and requires 20Ne/21Ne and 20Ne/22Ne.
- Records mass-bias, blank and interference correction status and reference composition.
- Checks Ne material balance and uncertainty tolerance.
- Reports inventory change as net pool change only, not gross source/sink.

## Files
- Engine: research/mitochondria-vesicle-cell-time/n001_neon_data_validation.py
- Schema: research/mitochondria-vesicle-cell-time/n001_neon_validation_input.schema.json
- Tests: research/mitochondria-vesicle-cell-time/tests/test_n001_neon_data_validation.py
- Workflow: .github/workflows/n001-neon-validation.yml
- Atlas: research/mitochondria-vesicle-cell-time/NEON_RESEARCH_ATLAS_2026-12-08.json

## Sources
- PubChem / IUPAC isotope abundance: https://pubchem.ncbi.nlm.nih.gov/element/Ne
- IUPAC Technical Report, IPTEI: https://www.degruyterbrill.com/document/doi/10.1515/pac-2015-0703/html
- USGS Neon isotopes: https://wwwrcamnl.wr.usgs.gov/isoig/period/ne_iig.html
- Linde rare gases and neon recovery: https://www.linde-gas.com/en/products-and-services/gases/rare-gases-for-electronics
- Taiyo Nippon Sanso 2025 neon purification: https://nsc.jp.nipponsanso.com/Portals/0/resources/en/rd/giho/pdf/44/tnscgiho44_E09.pdf
- Neon trace impurity GC method: https://pubmed.ncbi.nlm.nih.gov/27527880/
- NIST traceable calibration gases: https://www.nist.gov/programs-projects/traceable-calibration-gases-srms-ntrms-and-protocol-gases
