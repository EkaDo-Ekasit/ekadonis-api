# Liver Atlas — Evidence Ledger

Status vocabulary: SOURCE_VERIFIED (only within the cited scope), REVIEW_SUPPORTED, SOFTWARE_SYNTHESIS, PENDING, UNKNOWN_HOLD.

| ID | Claim / use | Source type | Scope | Status / limitation |
|---|---|---|---|---|
| LIV-E01 | Portal tracts contain portal venous, hepatic arterial and bile duct structures; blood travels through sinusoids to central veins | AASLD educational histology review | Normal human liver histology | SOURCE_VERIFIED for the described normal architecture |
| LIV-E02 | Bile canaliculi drain through canals of Hering and ductules toward larger ducts; bile flow is opposite blood flow at lobular scale | AASLD histology + NCBI Bookshelf | General biliary anatomy | SOURCE_VERIFIED for anatomy; not a quantitative flow model |
| LIV-E03 | Hepatocytes are spatially zonated along portal-central axis; zone 1 is relatively better perfused than zone 3 | Human spatial transcriptomics paper | Human liver; assay and cohort limited | SOURCE_VERIFIED within paper; do not universalize zone-specific functions |
| LIV-E04 | Healthy live-donor human liver spatial atlas used Visium/Visium HD, MERFISH, PhenoCycler and snRNA-seq on 16 samples (8 healthy live donors, 8 adjacent-normal samples from livers with pathology) | Nature 2026 primary research | Human donor samples | SOURCE_VERIFIED; adjacent-normal samples are not equivalent to healthy donor controls |
| LIV-E05 | Human spatial zonation differs in important ways from mouse/other mammals; early steatotic hepatocytes showed mitochondrial transcript/protein programme shifts | Nature 2026 primary research | Cohort and assays described in article | SOURCE_VERIFIED within study; not a clinical biomarker or causal intervention result |
| LIV-E06 | Liver repair/regeneration involves multiple cell types and metabolic/cell-signalling interactions | 2025 review | Mixed preclinical and translational literature | REVIEW_SUPPORTED; not a patient-specific prediction or treatment instruction |
| LIV-E07 | Cell-type crosslinks to the six shared atlas rooms | Internal synthesis | Software metadata | SOFTWARE_SYNTHESIS; associations are non-causal and need claim-specific primary sources |

## Sources
1. AASLD, “Normal Liver Histology 101” (2020): https://www.aasld.org/liver-fellow-network/core-series/pathology-pearls/normal-liver-histology-101
2. StatPearls / NCBI Bookshelf, “Anatomy, Abdomen and Pelvis: Biliary Ducts” (updated 2023): https://www.ncbi.nlm.nih.gov/books/NBK459246/
3. Watson et al., “Spatial transcriptomics of healthy and fibrotic human liver at single-cell resolution,” Nature Communications (2025): https://doi.org/10.1038/s41467-024-55325-4
4. Yakubovsky et al., “A spatial atlas of the healthy human liver from live donors,” Nature 653, 1148–1157 (published 2026-04-15): https://doi.org/10.1038/s41586-026-10377-y
5. Ma et al., “Molecular mechanisms in liver repair and regeneration: from physiology to therapeutics,” Signal Transduction and Targeted Therapy 10, 63 (2025): https://doi.org/10.1038/s41392-024-02104-8

## Interpretation rules
- A review is not primary experimental evidence.
- Human spatial associations do not establish causality.
- Mouse models do not automatically establish human zonation or treatment effects.
- A cell marker is not a complete functional assay.
- A serum biomarker is not interchangeable with tissue-level organ function.
- No exact quantitative flow, oxygen, ATP, bile-acid, enzyme activity or regenerative rate is entered without a dataset and assay definition.
