# DESI Research & Synthesis System

Status: SPECIFICATION + VALIDATION SCAFFOLD ADDED / NOT DATA-VERIFIED
Project: NEBULA N-001
Mode: READ_ONLY / REPRODUCIBLE / SOURCE-TRACEABLE
Policy: ADD_MORE_NEVER_ERASE; VERIFY_BEFORE_INTEGRATION

## Mission
Create a traceable workspace for the Dark Energy Spectroscopic Instrument (DESI), separating survey facts, released observations, derived measurements, cosmological interpretation and open hypotheses.

DESI is a five-year optical spectroscopic redshift survey using the Mayall 4-m telescope at Kitt Peak. It maps galaxies, quasars and stars to constrain cosmic expansion, dark energy, large-scale structure and related cosmological parameters. The collaboration reports that the originally planned five-year observing program was completed in April 2026 and observations are continuing to extend the map.

## Evidence pipeline
SOURCE -> PERMISSION -> RELEASE CHECK -> RECORD VALIDATION -> ANALYSIS -> SYNTHESIS -> INTEGRITY -> HOLD

1. Discover official DESI releases, papers, tutorials and supporting data.
2. Record exact release, product, publication date, URL, license and access state.
3. Separate observations/catalog fields from derived quantities and model-dependent conclusions.
4. Validate record structure and value domains before analysis.
5. Preserve conflicting results, alternative models and analysis choices.
6. Publish only reproducible, source-linked summaries; never convert a hint into a confirmed discovery.

## Initial evidence map (checked 2026-12-09)
- DR1: first public Main Survey release; documentation reports 18.7 million new spectra from May 2021 through June 2022, plus reprocessed Survey Validation data.
- DR2 cosmology: official pages list BAO and Lyman-alpha results and cosmology-chain/posterior support files. Official documentation states the underlying DR2 spectra and redshifts have not yet been released.
- DR2 Milky Way: publications page lists a November 4, 2026 key publication on Milky Way mass using DR2, with supporting papers.
- Data access: official documentation describes public web access, subset downloads, database access, SPARCL and Globus. Data use requires CC BY 4.0 terms and official acknowledgments.
- Interpretation: evolving-dark-energy preferences are conditional on datasets, model parameterization and statistical analysis, not proof of evolution.

## Logical research rooms
- instrument-and-survey: instrument, observing strategy, targeting, calibration and footprint.
- spectra-and-redshifts: spectra, redshift estimates, classifications, quality flags and release provenance.
- bao-and-cosmology: BAO measurements, distance scales, likelihoods, chains and constraints.
- lyman-alpha: forest measurements, quasar samples, covariance and cross-correlations.
- milky-way: stellar samples, halo tracers, selection functions and mass-profile inference.
- simulations-and-mocks: mocks, systematics, validation and reproducibility.
- synthesis-and-hold: cross-paper comparisons, disagreements and unresolved issues.

These are logical research rooms; this does not claim matching GitHub discussion rooms or external boards have been created.

## Data and interpretation rules
- A release page is not a downloaded/validated dataset.
- A paper abstract is not a substitute for methods, likelihood, covariance, selection function or supporting data.
- Record release, product, target_id, redshift, redshift_warning, spectral_type, survey, program, source_url, license and evidence_status where applicable.
- Never infer redshift, class, uncertainty or quality flag from a chart image.
- Never mix DR1 spectra with DR2 cosmological chains without explicit release labels and compatible definitions.
- Record cosmological model, priors, likelihood, covariance and external datasets.
- Keep observed, derived, inferred, disputed and unknown claims distinct.
- The validator checks local record structure only; it does not authenticate sources, download data, validate FITS files, reproduce papers or establish scientific correctness.

## Integration and privacy
This work is public scientific documentation and validation scaffolding in EkaDo-Ekasit/ekadonis-api. Do not copy private messages, personal records, credentials, private repository contents or external account data into it.
The existing NEBULA discovery system inventories the checked-out repository only. Account-wide GitHub scanning and cross-provider synchronization remain unconfigured. No email, Slack, Vercel, calendar, financial or flight actions are part of this scientific pipeline.

## Reproducibility gates
1. Capture exact source URL, retrieval date and release label.
2. Verify licensing and include required DESI acknowledgments.
3. Record checksums only after bytes have actually been downloaded and hashed.
4. Validate schema and preserve raw source files unchanged.
5. Store transformations and analysis parameters separately from source data.
6. Reproduce published tables/figures before making new scientific claims.
7. Require review before merging or publishing conclusions.

## Primary references
- https://data.desi.lbl.gov/doc/releases/
- https://data.desi.lbl.gov/doc/papers/dr2/
- https://data.desi.lbl.gov/doc/papers/
- https://data.desi.lbl.gov/doc/access/
- https://data.desi.lbl.gov/doc/organization/
- https://www.desi.lbl.gov/

All references were reviewed as web pages. No DESI catalog or spectrum file was downloaded into this repository in this change.
