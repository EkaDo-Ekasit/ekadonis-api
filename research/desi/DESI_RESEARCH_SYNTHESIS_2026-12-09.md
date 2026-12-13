# DESI Research Synthesis — 2026-12-09

Evidence boundary: official DESI collaboration and DESI data-documentation pages reviewed on 2026-12-09. No raw spectra, catalog rows, likelihood chains or posterior samples were downloaded or independently reanalyzed.

## 1. What DESI measures
DESI obtains optical spectra and redshifts for galaxies, quasars and stars. The redshift survey builds a three-dimensional map of cosmic structure. Baryon acoustic oscillations (BAO) provide standard-ruler distance measurements; the Lyman-alpha forest in quasar spectra traces intervening neutral hydrogen and adds information at high redshift. These probes constrain expansion history and structure growth.

## 2. Release-state distinction
| Product | Officially documented state | Safe interpretation |
|---|---|---|
| EDR | Public early release from Survey Validation | Retain distinct pipeline and release labels |
| DR1 | Public first Main Survey release; 18.7M new spectra plus reprocessed SV data | Starting point for public spectra/catalog work |
| DR2 cosmology | BAO/Lyman-alpha publications and cosmology-chain/posterior support data listed | Published constraints can be studied; do not imply all DR2 spectra/redshifts are public |
| DR2 Milky Way | Key publication listed 2026-11-04, with companion modeling papers | Separate stellar-halo analysis stream |

Official DESI documentation says underlying DR2 spectra and redshifts have not yet been released, while DR2 cosmology chains and posterior maximization results are available. Preserve this distinction in every synthesis.

## 3. Scientific synthesis
- BAO and Lyman-alpha are complementary distance probes using different tracers and redshift regimes; joint interpretation depends on calibration, covariance, sample selection and likelihood treatment.
- Evolving-dark-energy claims are model- and dataset-dependent constraints. The collaboration's 2025 results reported strengthened hints when combining DESI BAO with external cosmological datasets; describe this as a preference under specified assumptions, not a confirmed discovery.
- The 2026 DR2 Lyman-alpha publication reports improved constraints from the full distribution of hydrogen absorption traced by quasars. It is a measurement paper, not a standalone verdict on dark energy's fundamental nature.
- DESI Milky Way work is a separate science track from BAO dark-energy inference. Do not merge stellar halo mass modeling conceptually with cosmological distance constraints simply because both use DR2.

## 4. Key quality controls
1. Release compatibility: never silently combine EDR, DR1 and DR2 products.
2. Selection functions: preserve target selection, completeness and redshift-success information.
3. Systematics: track calibration, pipeline versions, fiber assignment, sky/telluric treatment and mock validation.
4. Statistical assumptions: record cosmological model, priors, likelihood, covariance and external datasets.
5. Reproducibility: retain paper version/DOI, data release, code version and supporting-file identifiers.
6. Language discipline: distinguish measured quantity, derived parameter, model preference, hypothesis and confirmed result.

## 5. Priority research questions
- How stable are BAO distance constraints under alternative reconstruction, tracer selection and covariance treatments?
- How do Lyman-alpha constraints compare with galaxy/quasar BAO across overlapping redshift ranges?
- How does evolving-dark-energy preference change across dataset combinations and model parameterizations?
- Which DR2 cosmology chains and posterior products are public, and which exact paper/table/likelihood do they support?
- How are DR2 Milky Way halo-mass results affected by tracer selection, distribution-function assumptions and mock calibration?

## Sources
1. https://data.desi.lbl.gov/doc/releases/
2. https://data.desi.lbl.gov/doc/papers/dr2/
3. https://data.desi.lbl.gov/doc/papers/
4. https://data.desi.lbl.gov/doc/access/
5. https://data.desi.lbl.gov/doc/organization/
6. https://www.desi.lbl.gov/
7. https://www.desi.lbl.gov/2026/07/30/new-desi-dr2-lyman-alpha-results-shed-light-on-dark-energy/

## Status
SOURCE_REVIEWED: official documentation pages
DATA_DOWNLOADED: no
CATALOG_VALIDATED: no
PAPER_REPRODUCED: no
NEW_SCIENTIFIC_RESULT: none
INTEGRATION: draft branch only; not merged
