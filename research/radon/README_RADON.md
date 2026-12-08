# N001 Radon (Rn-86) Reference Dataset

- Element: radon; symbol Rn; atomic number 86; group 18.
- All known radon isotopes are radioactive; there are no stable isotopes.
- This dataset records selected reference isotopes Rn-211, Rn-219, Rn-220 and Rn-222. It is not an exhaustive nuclide chart.
- Rn-222 has a half-life of about 3.82 days; Rn-220 about 55.6 seconds; Rn-219 about 3.96 seconds.
- Rn-222 decays by alpha emission to Po-218.
- WHO recommends a national residential reference level of 100 Bq/m3; where this cannot be achieved, the chosen level should not exceed 300 Bq/m3. These are public-health policy reference levels, not individual diagnostic thresholds or measurements of the user's location.
- Indoor concentrations vary by site and time. Actual decisions require a qualified measurement following applicable national protocols.

## N001 integration

Six room crosslinks classify radon as an **external environmental exposure context only**. They do not assert a biological role, molecular pathway, causal effect on mitochondria, or an effect on cell-time, organelles, or peptides.

## Evidence labels

- VERIFIED: facts directly attributed to the cited RSC, PubChem and WHO references.
- SYNTHETIC: isolated test fixtures prefixed `SYNTH-`; never real measurements.
- CI_NOT_RUN: until a successful workflow run is inspected for the exact commit.
- HOLD: individual exposure, local concentration, biological mechanisms, clinical interpretation, and any handling/production of radioactive material.

## Safety boundary

This is a reference-data and software-validation project only. It contains no instructions for producing, concentrating, extracting, storing, transporting, or handling radon or radioactive sources. No physical synthesis, laboratory work, environmental measurement, or clinical validation is claimed.

## Sources

- Royal Society of Chemistry: https://periodic-table.rsc.org/element/86/
- PubChem: https://pubchem.ncbi.nlm.nih.gov/element/86
- WHO Radon and health: https://www.who.int/news-room/fact-sheets/detail/radon-and-health/
- WHO Handbook on Indoor Radon: https://iris.who.int/bitstream/handle/10665/44149/9789241547673_eng.pdf
- FAIR: https://www.gofair.foundation/fair-principles
- W3C PROV: https://www.w3.org/TR/prov-overview/

## Noble Gas Unified Engine bridge

The separate N001 Noble Gas Unified Engine remains scoped to its existing operational research gases (He, Ne, Ar). Radon is registered through `research/mitochondria-vesicle-cell-time/N001_RN_REFERENCE_BRIDGE.json` as `REFERENCE_ONLY_NOT_PROCESS_GAS`. This avoids silently treating radioactive radon as a routine process-gas input or extending instrument/process assumptions without a separate safety and evidence review.
