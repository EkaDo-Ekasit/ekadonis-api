# Kidney Atlas — UNKNOWN / HOLD Register

MODE = SIMULATION_ONLY
RULE = UNKNOWN_SOURCE_HOLD
VERIFY_BEFORE_INTEGRATION = TRUE

| ID | Unresolved item | Why held | Release condition |
|---|---|---|---|
| KID-H01 | Universal nephron count per kidney | Large inter-individual variation and counting-method differences | Human source with method, age and cohort |
| KID-H02 | Universal transporter abundance or segment flux | Depends on segment, assay, age, sex, disease, hormones and sampling | Defined human dataset and assay |
| KID-H03 | One-to-one mapping of all single-cell clusters to stable lineages | Clusters and marker sets are assay/state dependent | Spatial, lineage and functional validation |
| KID-H04 | Human versus rodent injury/fibrosis equivalence | Species-specific biology and model effects | Matched comparative evidence; remain separate |
| KID-H05 | Exact EPO-producing cell identity across all kidney regions | Specialized interstitial subsets and state-dependent expression | Region-resolved human primary evidence |
| KID-H06 | Any inference of an individual's kidney function from this atlas | No patient data or validated clinical model supplied | Appropriate clinical measurements and qualified interpretation |
| KID-H07 | Tissue engineering, organoid or transplant readiness | Atlas does not validate engineered tissue function or safety | Independent preclinical and clinical validation |

No held item is promoted by pattern completion, citation count or structural CI. Preserve conflicts and add source-specific notes rather than overwriting.
