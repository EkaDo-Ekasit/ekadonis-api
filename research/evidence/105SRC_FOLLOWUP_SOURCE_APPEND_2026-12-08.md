# 105SRC follow-up source append — second screening pass

DATE: 2026-12-08 | MODE: RESEARCH_SCREENING / SIMULATION_ONLY
LINEAGE: addendum to 105_SOURCE_MANIFEST_RECONSTRUCTION_2026-12-08.md
IMPORTANT: These are additional working references found after the first commit. They are not asserted to be original items 16–20 in the user's missing bibliography.

## Additional located references
| Working ID | Source | URL | Type | Claim boundary |
|---|---|---|---|---|
| EXT-016 | Automotive V2X Market Size Forecast Report 2026–2030 | https://www.thebusinessresearchcompany.com/report/automotive-v2x-global-market-report | Commercial market forecast | Reports 47.1% forecast CAGR for 2026–2030 and 2025 base market estimate; commercial forecast, not an independently measured physical constant. |
| EXT-017 | Automotive V2X Market Report 2026 (Research and Markets listing TBRC report) | https://www.researchandmarkets.com/reports/5939190/automotive-v2x-market-report | Report distributor listing | Repeats TBRC's 47.1% forecast; not an independent second forecast because it lists the same publisher/report. |
| EXT-018 | Thai FDA drug registration: MILLIFEX 180 (fexofenadine only) | https://ndi.fda.moph.go.th/drug_detail/index/?rcno=6515186&rctype=1A&register=MUEgMTUxODYvNjUoTkcp | Official drug database | Confirms a fexofenadine 180 mg product entry; does NOT establish AELLERGY MF+ or a montelukast/fexofenadine combination. |
| EXT-019 | Thailand pauses 166 data-centre projects to rewrite rules | https://www.nationthailand.com/business/40070670 | News reporting | Reports 49 under construction + 117 awaiting approval as of 4 Sep 2026; obtain committee minutes/official order for primary-source verification. |
| EXT-020 | Thailand overhauls data-centre regulatory framework | https://www.mayerbrown.com/en/insights/publications/2026/11/thailand-overhauls-thailand-data-center-regulatory-framework | Legal analysis | Reports committee regulation effective 14 Aug 2026, project pause 4 Sep 2026 and Cabinet framework 10 Nov 2026; secondary legal commentary, verify Gazette/Cabinet source. |
| EXT-021 | Development and Comprehensive Analysis of New Schiff Base Compounds Originating from Methylpiperazine | https://dergipark.org.tr/en/pub/adyujsci/article/1689333 | Research article | Reports FT-IR/NMR/MS values for compounds 4a–g; not evidence for a different Schiff-base compound unless structures and identity match. |
| EXT-022 | Thai Criminal Procedure Code section 108 (English translation) | https://www.thailawonline.com/thai-criminal-procedure-code/section-108/ | Secondary legal translation | Lists factors considered in provisional release; does not establish fixed bail amounts for Medical Technologists. Use Thai statutory text and case orders. |

## Additional claim decisions
| Claim ID | Atomic claim | Evidence | Decision | Reason / boundary |
|---|---|---|---|---|
| CLM-D03-002 | V2X market CAGR is 47.1% | EXT-016; EXT-017 | SUPPORTED_AS_PUBLISHER_FORECAST_ONLY | 47.1% is the publisher's forecast for 2026–2030; distributor listing repeats same report, so not independent corroboration. |
| CLM-B01-002 | Thai FDA entry for fexofenadine establishes AELLERGY MF+ combination registration | EXT-018 | NOT_SUPPORTED | Record is MILLIFEX 180, fexofenadine only; no evidence of montelukast combination or AELLERGY brand. |
| CLM-D03-003 | 49 data-centre projects were under construction and 117 awaiting approval in Sep 2026 | EXT-019; EXT-020 | SECONDARY_REPORTING_MATCH | Two secondary sources align on reported counts and date; official committee minutes/order still required. |
| CLM-C01-002 | A methylpiperazine-derived Schiff-base research article with FTIR/NMR/MS values exists | EXT-021 | SUPPORTED_WITH_SCOPE | Article is about compounds 4a–g; compare exact molecular identity before mapping to user's compound. |
| CLM-L01-002 | Thai Criminal Procedure Code s.108 establishes fixed bail-security amounts by occupation/position | EXT-022 | NOT_SUPPORTED | Section 108 lists decision factors; no fixed occupation-specific amounts shown. Case-specific orders and applicable rules remain required. |

## Corrections and unresolved work
- Do not present 47.1% as an observed market growth rate; it is a commercial forecast and its forecast period/base must accompany the figure.
- Do not infer AELLERGY MF+ registration from a fexofenadine-only product listing.
- The data-centre count remains secondary-source reporting until the committee's official minutes, resolution or order is found.
- The Schiff-base article can be mapped only if the user's exact structure/name matches the article's compounds.
- Legal bail amounts remain HOLD; statutory factors are not a bail tariff.

## Timestamp rule
Retain source publication date, event date, retrieval date and Git commit timestamp as separate fields. Do not infer exact retrieval clock time from a date-only record.
