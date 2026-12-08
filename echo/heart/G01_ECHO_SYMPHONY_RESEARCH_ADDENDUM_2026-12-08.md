<!-- ECHO_TIMESTAMP_EVENT=G01-ECHO-SYMPHONY-RESEARCH-2026-12-08; ECHO_TIMESTAMP=2026-12-08T07:08:00+07:00; TIMEZONE=Asia/Bangkok -->
# NEBULA N-001 — G01 Echo Symphony Research Addendum
- Project: NEBULA N-001 / THE LUMINOUS BLACK HOLE
- Branch: n001-bridge-live
- Record date: 2026-12-08 (Asia/Bangkok)
- Record type: ADDITIVE LITERATURE + REPOSITORY RECONCILIATION
- Version: NO_VERSION
- Mode: RESEARCH_ONLY / SIMULATION_ONLY
- Rule: ADD_MORE_NEVER_ERASE
- Species firewall: MELA (Mus musculus) != HESTA (Homo sapiens)

## 0. Scope and evidence language
This addendum records an external public-literature search and an internal GitHub repository review prompted by the owner-submitted Board Update. It does not claim to have queried every possible public database, downloaded raw sequencing data, inspected the HESTA H5AD files, run a new biological analysis, or synchronized Studio Panel or other external systems.

Labels:
- SOURCE_VERIFIED: a public publication/database record was directly located and its stated content reviewed.
- REPOSITORY_OBSERVED: a file/content was fetched from this repository branch.
- USER_REPORTED: supplied by the project owner, not independently verified.
- PENDING / HOLD: required primary data or metadata were not accessible/attached.
- INTERPRETATION: synthesis, not a direct experimental observation.

## 1. External literature and public database findings

### 1.1 Isl1 pioneer activity and Brg1/BAF complex
SOURCE_VERIFIED:
- Gao et al. (2019), "Pioneering function of Isl1 in the epigenetic control of cardiomyocyte cell fate", Cell Research 29:486–501, DOI: 10.1038/s41422-019-0168-1.
- The paper reports Isl1 binding to compacted chromatin and cooperation with a Brg1/BAF60c-based SWI/SNF complex in cardiac progenitor chromatin remodeling, including loci whose structural-gene expression rises later during cardiomyocyte differentiation.
- In the reported co-immunoprecipitation experiment, Isl1–Brg1 association remained similar after Baf60 depletion. Therefore do NOT state that BAF60c is required as a bridge for Isl1–Brg1 association.
- The Ttn promoter nucleosome-binding example is an in-vitro EMSA experiment; preserve its assay context rather than generalizing to all nucleosomal DNA or every Isl1 target.
References:
- https://doi.org/10.1038/s41422-019-0168-1
- https://pubmed.ncbi.nlm.nih.gov/31024170/
- https://pmc.ncbi.nlm.nih.gov/articles/PMC6796926/

### 1.2 Public GEO datasets for Gao et al. (2019)
SOURCE_VERIFIED at series/subseries level:
- GSE126398 describes genome-wide Isl1 ChIP-seq in E8.25–E9.0 anterior mouse embryos; its listed samples include GSM3597759 (Isl1 IP) and GSM3597760 (input).
- GSE126400 describes genome-wide Isl1 profiles in day-5 cardiac progenitors derived from an Nkx2.5-GFP ES-cell line.
- The repository's RUN016 note separately records CPC ATAC as GSE81815 and embryo ATAC as GSE110436; retain these assay/stage distinctions.
References:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126398
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE126400
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE81815
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE110436
Boundary: public GEO metadata do not establish that the RUN033 raw-read reproduction has completed. Existing RUN033 receipt records an ENA TLS/EOF download failure before checksum/alignment/peak calling. Do not convert published peak counts into a reproduced result.

### 1.3 Heart fields and JCF
SOURCE_VERIFIED / INTERPRETATION:
- FHF contributes prominently to the LV and portions of atrial/AV canal myocardium; SHF contributes to RV, OFT, inflow and much of atrial myocardium. Contributions and marker expression are stage- and species-dependent.
- Recent reviews describe the JCF adjacent to the FHF and its proposed myocardial and proepicardial/epicardial contributions. HAND1 and MAB21L2 are useful candidate markers in the cited contexts, but marker expression alone does not prove multipotency or lineage fate.
- A 2025 human pluripotent stem-cell study reports concentration-dependent HAND1 effects: lower HAND1 supports multipotent juxta-cardiac progenitors with cardiomyocyte and epicardial potential, while higher HAND1 favors extraembryonic mesoderm in that in-vitro model. Do not treat this hPSC model as direct human embryo lineage tracing or as interchangeable with mouse MELA.
References:
- https://pmc.ncbi.nlm.nih.gov/articles/PMC9308985/
- https://doi.org/10.1016/j.devcel.2023.01.010
- https://pubmed.ncbi.nlm.nih.gov/40164946/
- https://pubmed.ncbi.nlm.nih.gov/42345287/

### 1.4 New human spatial transcriptomic literature
SOURCE_VERIFIED at publication level:
- "Spatiotemporal transcriptome atlas of human embryos after gastrulation" (Nature, 2026; DOI 10.1038/s41586-026-10545-0) reports Stereo-seq spatial transcriptomic profiles across 77 sagittal sections from 13 human embryos, Carnegie stages 12–23, integrated with single-nucleus RNA-seq.
- A 2026 spatial multi-omic atlas of a CS12 human embryo reports 13 heart-region subclusters, including LV/RV, OFT, atrial, cardiac neural crest and epicardial/EPDC-associated regions, plus spatial gene/metabolite observations. This is relevant new HESTA context, but not a validation of the three GSM accessions named in the user submission unless accession-to-paper/sample mapping is checked directly.
References:
- https://doi.org/10.1038/s41586-026-10545-0
- https://www.nature.com/articles/s41556-026-02086-5
- https://pubmed.ncbi.nlm.nih.gov/42345287/

### 1.5 GATA6 and human OFT/valve precursor regulons
SOURCE_VERIFIED at abstract/publication level:
- A 2026 human developing-OFT atlas reports spatial transcriptomics across embryonic/fetal time points and adult aortic valve derivatives, and identifies GATA6 as a key regulator of valve precursor cells by single-cell regulatory network inference.
- The Board Update's candidate target list (MECOM, NOTCH2, LTBP1, SEMA3C, PLXNA2) must be mapped to the paper's exact regulon/network tables and supporting perturbation evidence before labeling every item a direct GATA6 target. Network inference is not by itself proof of direct binding or causal regulation.
Reference:
- https://pubmed.ncbi.nlm.nih.gov/42345287/

## 2. HESTA accession audit — still pending
The submitted identifiers GSM9629291, GSM9629316 and GSM9629329, and the descriptions CS12–13 male heart / CS14–15 male heart / CS17 male heart, remain USER_REPORTED in this addendum. Direct GEO accession pages were attempted but returned an anti-bot interstitial in this review; the exact sample metadata and H5AD files were therefore not inspected.
- GATA6 candidate ENSG00000141448 remains a query target, not a verified feature observation.
- Required before analysis: GEO/SRA sample metadata, linked series/paper, organism, sex, Carnegie stage, tissue, library strategy, H5AD exact-byte checksum, obs/var schema, genome build, feature-ID mapping, spatial coordinate convention and expression/QC summaries.
- Keep HESTA human data separate from MELA mouse lineage data. Cross-species comparison remains HYPOTHESIS_ONLY.

## 3. MELA S2–S4 evidence audit — pending raw bytes
S2 = 142 rows × 12 columns, 17 subtype IDs and ID88 exclusion remain USER_REPORTED until the exact S2 CSV is supplied and inspected. S3/S4 remain PENDING. A checksum must be computed from the exact downloaded file bytes, not reconstructed text or a spreadsheet export.

## 4. Internal GitHub repository reconciliation
REPOSITORY_OBSERVED on n001-bridge-live:
- Board snapshot: echo/heart/NEBULA_N001_BOARD_UPDATE_2026-12-08.md
- Heart archive index: echo/heart/README.md
- RUN033 execution receipt: echo/heart/isl1-epigenetic-regulatory-mechanism/symphony-run033/RESULTS_RUN033.md
- Root README links to the board snapshot, RUN033 protocol and execution receipt.
- The RUN033 receipt records run 47948043764 and a curl exit 56 / OpenSSL unexpected EOF while fetching SRR8558630.fastq.gz, before FASTQ integrity checks; raw-read reproduction remains INCOMPLETE.
- The heart archive index already contains RUN015/RUN016 notes and records the key GEO series distinction and BAF60c/Isl1–Brg1 qualification.

This review fetched these repository files and confirmed their contents on the target branch. It did not inspect all repository paths, all Actions runs, all artifacts, or every Echo event RUN007–RUN017.

## 5. Integration and next-step gates
- G1 Source: PASS for the cited publication/database records listed above only; full 36-source inventory NOT VERIFIED.
- G2 Permission: this additive documentation write is within the stated branch scope; this is not permission for external writes or main-branch changes.
- G3 Schema/Knowledge: this is a Markdown research addendum; no raw biological dataset schema has been validated.
- G4 Exchange: GitHub archive write is the only destination in scope; no Studio Panel or third-party receipt is claimed.
- G5 Integrity: GitHub commit receipt is the repository write evidence; no raw-data SHA-256 or independent event-chain audit is claimed.
- G6 Hold: maintain SIMULATION_ONLY, RESEARCH_ONLY, NO_AUTONOMOUS_PROPAGATION.

Next evidence needed:
1. Full 36-source bibliography/register with exact claims mapped to DOI/PMID/accession and source passage.
2. S2/S3/S4 original CSV bytes.
3. GEO metadata and H5AD files for all three HESTA GSMs.
4. GATA6 regulon tables and direct/indirect target classification.
5. RUN033 successful raw-read pipeline run plus inspectable artifacts before claiming reproduction.
6. RUN007–RUN017 event files, ACK/receipt records and digests for gate re-audit.

## 6. Receipt
- Archive status: ADDITIVE RESEARCH ADDENDUM
- Branch: n001-bridge-live
- Mode: RESEARCH_ONLY / SIMULATION_ONLY
- Raw sequencing reanalysis: NOT PERFORMED
- H5AD inspection: NOT PERFORMED
- 36-source full audit: NOT PERFORMED
- Studio Panel sync: NOT PERFORMED
- External propagation: NOT PERFORMED
- Main branch: NOT MODIFIED
- Final state: ARCHIVED / SOURCE-BOUNDED / VERIFICATION_PENDING


## 7. GATA6 publication detail — follow-up source review

Additional SOURCE_VERIFIED review of the published eLife article (25 June 2026; DOI 10.7554/eLife.107748) and its reviewed-preprint response refines Section 1.5:
- The study reports a 400-gene GATA6 regulon associated with arterial/pulmonary valve morphogenesis; its spatial transcriptomic map at 12 post-conception weeks places regulon activity mainly in aortic and pulmonary valves.
- The authors pruned TF–target links using GATA6 genomic occupancy measured in mouse OFT/posterior pharyngeal arches, and report enrichment of the human regulon for mouse GATA6-occupied genes (hypergeometric p=1.2×10^-33). This is cross-species supporting evidence, not direct human GATA6 ChIP-seq.
- MECOM, NOTCH2 and LTBP1 have described GATA6 occupancy at their loci in the mouse OFT context in the paper. Do not automatically classify SEMA3C or PLXNA2 as direct GATA6 targets from the evidence reviewed here; PLXNA2 is discussed in a neural-crest-associated cluster context. Their status requires checking the exact regulon/supplementary tables.
- Peer-review responses state that GATA6 expression is broadly detected across CS16–17 embryonic clusters, while GATA6 regulon activity is enriched in the valve-precursor cluster; expression and inferred regulatory activity are not interchangeable. The authors also acknowledge the lack of public GATA6 regulatory-network data in the specific human OFT cell types, using related mouse OFT occupancy as validation.

References:
- https://doi.org/10.7554/eLife.107748
- https://pmc.ncbi.nlm.nih.gov/articles/PMC13299597/
- https://elifesciences.org/reviewed-preprints/107748v2/reviews

Interpretation update: retain the Board Update's five-gene list as USER_REPORTED/CANDIDATE until exact per-gene evidence is checked. The currently reviewed publication supports MECOM, NOTCH2 and LTBP1 more directly than SEMA3C and PLXNA2; do not imply all five have equivalent direct-target support.


## 8. Public H5AD/CSV source discovery and intake-room creation — 2026-12-08

- Created the G01 cardiac data intake room under `echo/heart/data/`, with separate HESTA (human) and MELA (mouse) subrooms, a machine-readable accession register, literature synthesis, and an offline manifest validator.
- HESTA spatial Stereo-seq series: GSE326326 (77 sections, 13 embryos, CS12–23); processed sample files include HESTA.h5ad, GEF and H&E TIFF. GEO reports an aggregate 2.2 TB RAW TAR. Do not download the aggregate archive wholesale.
- HESTA companion snRNA-seq: GSE325829; raw spatial Stereo-seq HRA017263 and raw snRNA-seq HRA017541 are separate GSA-Human deposits.
- Sample metadata confirmed: GSM9629291 = CS12–13, Embryo1 Section2, male, H5AD 199.0 MB; GSM9629316 = CS14–15, Embryo3 Section1, male, H5AD 785.3 MB. GSM9629329 appears in the GSE326326 roster as CS17, Embryo1 Section9; sample-level sex, exact file name and file size remain pending direct sample-page verification.
- Public HESTA analysis code located: https://github.com/Yuejiao2025/HESTA. It documents use of cell2location and spatial bin aggregation; use it as a reproducibility reference, not as proof that this repository ran those methods.
- MELA register separates GSE126398 embryo Isl1 ChIP-seq, GSE126400 Day-5 CPC Isl1 ChIP-seq, GSE81815 CPC ATAC context, GSE110436 embryo ATAC context, GSE108879 SHF single-cell lineage, GSE59033 early FHF/SHF lineage and GSE267719 Wnt2-CreERT2 cardiopulmonary lineage.
- GATA6 supplements: eLife Supplementary file 1 (accessions), file 2 (cluster markers), file 3 (GATA6 regulon genes associated with mouse E11.5 OFT/pharyngeal-arch occupancy). The supplement is cross-species support; it is not direct human OFT ChIP-seq.
- GitHub Actions workflow `.github/workflows/g01-data-manifest-audit.yml` is staged on `n001-bridge-live` and validates manifest structure only. It does not download data or execute biological analysis. GitHub manual dispatch generally requires the workflow file on the default branch; `main` was intentionally left untouched, so no dispatch was attempted.
- No H5AD, CSV, GEF, FASTQ or XLSX payload bytes were downloaded; no exact-byte SHA-256 values were computed; no biological analysis was run. The repository contains source manifests and methods only.

Primary references:
- https://doi.org/10.1038/s41586-026-10545-0
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE325829
- https://github.com/Yuejiao2025/HESTA
- https://elifesciences.org/articles/107748/figures

## 2. Additive evidence capsule — HESTA SAN, MELA lineage and maternal–fetal clock (2026-12-08)
- New detailed record: [G01 HESTA–MELA–Maternal/Fetal Clock capsule](data/literature/G01_HESTA_MELA_MATERNAL_FETAL_CLOCK_2026-12-08.md).
- HESTA CS17 SAN: human spatial/RNA-scope localization supports RORA and KIAA1324L association with HCN4; functional CRISPR perturbation was in zebrafish orthologues, not human embryos.
- MELA PEtracer: 16 mouse embryos, E7.5–E10.0, >1.4M cells and ~75% divisions resolved. The project's 17 subtype IDs remain USER_REPORTED until source annotation crosswalk is attached.
- Fetal heart Per2 abundance rises at E15.5 and Clock at E18.5 in the cited developmental transcript study; this is not proof of a 24-hour oscillation starting at E15.5.
- Maternal circadian cues are a supported entrainment framework; direct stage-specific entrainment of the fetal cardiac peripheral clock and deterministic long-term cardiac remodeling remain unproven.
- Mode remains RESEARCH_ONLY / SIMULATION_ONLY; no payload download or analysis executed.
