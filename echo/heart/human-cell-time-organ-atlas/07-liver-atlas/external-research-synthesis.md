# External Research Synthesis — Human Liver Atlas

Date: 2026-12-09
Mode: SIMULATION_ONLY
Evidence boundary: literature synthesis; not medical advice, diagnosis or treatment.

## 1. Tissue architecture
AASLD's normal histology overview distinguishes the classic hepatic lobule (blood-flow organization), portal lobule (bile-flow organization) and hepatic acinus (perfusion organization). These are complementary views, not interchangeable geometric units. Portal venous and hepatic arterial inflow mix through sinusoids and drain toward central veins. Hepatocytes form plates; sinusoidal endothelial cells line the sinusoids; Kupffer cells and stellate cells occupy specialized sinusoidal/perisinusoidal niches.

## 2. Two opposed transport directions
Blood flows from portal tracts through sinusoids toward central veins. Bile produced by hepatocytes enters canaliculi, passes canals of Hering and bile ductules, and travels toward portal-tract ducts. At lobular scale, bile flow is opposite to blood flow. The atlas therefore records separate directed graphs for blood and bile; it does not collapse them into one pathway.

## 3. Cell ecosystem
Hepatocytes are the principal parenchymal cells and perform diverse metabolic, synthetic, secretory and biotransformation tasks. Cholangiocytes line bile ducts. LSECs form the sinusoidal endothelial interface. Kupffer cells are resident macrophages. HSCs occupy the space of Disse and participate in matrix homeostasis and injury/fibrogenic responses. Portal fibroblasts and vascular/immune populations add spatial and state-dependent functions.

## 4. Spatial zonation
The classical framework describes periportal zone 1, intermediate zone 2 and pericentral zone 3 along the portal-to-central perfusion axis. Oxygen/nutrient gradients shape metabolic specialization. However, zonation is not a rigid universal map: donor, species, assay, disease and time matter. The 2025 MERFISH/snRNA-seq study mapped healthy and fibrotic human liver cell populations and spatial heterogeneity. A 2026 Nature live-donor atlas used Visium, Visium HD, MERFISH, PhenoCycler and snRNA-seq across 16 samples (8 young healthy live donors and 8 adjacent-normal tissues from livers with pathology). It reports human-specific shifts relative to mice and other mammals and early steatosis-associated expression programmes. Adjacent-normal tissue must not be treated as equivalent to healthy donor tissue.

## 5. Metabolic and secretory modules
The atlas separates carbohydrate homeostasis, lipid/lipoprotein metabolism, amino-acid metabolism and urea formation, plasma protein/coagulation synthesis, bile formation and bilirubin handling, and xenobiotic biotransformation. These modules interact, but each claim requires its own source and assay context. The label “detoxification” is too broad to serve as a measurable pathway by itself.

## 6. Injury, repair and regeneration
Liver repair is a multicellular process involving hepatocytes, endothelial cells, macrophages, stellate cells and other niches, with metabolic reprogramming and signalling crosstalk. Regeneration is context-dependent and is not guaranteed restoration of normal structure or function. Chronic injury and fibrosis are distinct states; no therapeutic protocol or patient-specific prognosis is inferred.

## 7. Software architecture synthesis
- Use stable IDs and typed nodes for cells, structures, zones, pathways, assays and sources.
- Store blood-flow and bile-flow as separate directed relations.
- Attach species, donor context, tissue state, assay, publication date and evidence grade to each spatial claim.
- Keep primary research distinct from reviews and internal software hypotheses.
- Candidate pattern completion is a retrieval hint only; it must label inferred fields and preserve the source record.
- Conflicting zonation assignments remain side-by-side until reviewed.
- Never infer quantitative physiology from an anatomical diagram.

## References
- AASLD (2020): https://www.aasld.org/liver-fellow-network/core-series/pathology-pearls/normal-liver-histology-101
- NCBI Bookshelf (2023): https://www.ncbi.nlm.nih.gov/books/NBK459246/
- Watson et al. (2025): https://doi.org/10.1038/s41467-024-55325-4
- Yakubovsky et al. (2026): https://doi.org/10.1038/s41586-026-10377-y
- Ma et al. (2025): https://doi.org/10.1038/s41392-024-02104-8
