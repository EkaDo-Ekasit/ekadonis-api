# RUN094 External Source Register

**Master:** `NS-TC-000001` · **Status:** discovery-stage source inventory · **Data ingested:** none

This register records candidate authoritative sources discovered for the six proposed research rooms. It does not claim that datasets have been downloaded, validated, licensed for every use, or analyzed. Before ingestion, record retrieval timestamp, dataset accession/release, license/terms, access tier, schema, and quality checks.

| Source | Room(s) | Appropriate use | Access / caveat |
|---|---|---|---|
| [NCI Genomic Data Commons API](https://gdc.cancer.gov/developers/gdc-application-programming-interface-api) | R01, R05 | Cancer genomics and metadata discovery | Mixed open/controlled access; controlled data requires authorization. |
| [NCBI GEO](https://www.ncbi.nlm.nih.gov/geo/) | R01, R06 | Public functional-genomics studies | Review each study design, sample metadata, and reuse terms. |
| [Broad Institute MitoCarta 3.0](https://www.broadinstitute.org/mitocarta/mitocarta30-inventory-mammalian-mitochondrial-proteins-and-pathways) | R02, R03 | Mitochondrial protein localization and pathway reference | Curated inventory, not proof of function for each candidate. |
| [UniProt REST API](https://www.uniprot.org/help/api) | R02 | Protein records and identifier mapping | Preserve annotation status and evidence provenance. |
| [Human Protein Atlas downloads](https://www.proteinatlas.org/about/download) | R03, R05 | Tissue/cell protein-expression reference | Expression is not causal evidence. Record release. |
| [NIA AgingResearchBiobank](https://www.nia.nih.gov/research/resource/agingresearchbiobank) | R06 | Aging cohort and related data discovery | Controlled access; qualified investigators only. |

## Initial synthesis and safeguards

- R01/R05 can begin with open GDC metadata and public GEO studies; controlled GDC files remain out of scope unless authorized.
- R02 can use MitoCarta as a mitochondrial localization/pathway reference and UniProt for protein record reconciliation. Neither source alone validates SHLP biological function.
- R03 can use MitoCarta and Human Protein Atlas as reference annotations, not as a substitute for directly measured energy or ion data.
- R06 can index public GEO studies. NIA AgingResearchBiobank is a controlled-access lead, not a public download endpoint.
- No dataset payloads, patient records, credentials, or controlled-access data are included in this PR.
- External discovery is not yet a completed internal analysis. Dataset-level analysis begins only after a specific dataset, access tier, and reproducible retrieval record are approved.
