# Claim-by-claim evidence ledger — first screening pass

DATE: 2026-12-08 | BRANCH: n001-bridge-live | STATUS: PARTIAL_SCREENING
RULE: A source supports only the claim scope actually stated in its content. A source located by search is not automatically a complete methodological audit.

## Claim decisions
| Claim ID | Atomic claim | Evidence | Decision | Reason / boundary |
|---|---|---|---|---|
| CLM-D01-001 | Thailand Cell Broadcast dataset exists and has public metadata | SRC-001 | SUPPORTED_WITH_SCOPE | Catalog metadata supports existence and stated update metadata; individual alerts require underlying records. |
| CLM-D01-002 | All stated alert thresholds, codes and service SLAs are authoritative | MISSING | HOLD | No complete primary-source standard/manual or agency circular mapped. |
| CLM-D02-001 | ETDA states an AI Governance 2026 direction and toolkits | SRC-002;SRC-003 | SUPPORTED_WITH_SCOPE | Agency material supports program description, not legal force or mandatory compliance. |
| CLM-D02-002 | AIGPC is the current official expanded name/status in every cited event | SRC-003 | PARTIAL | Check publication dates and historical naming; preserve AIGC/AIGPC chronology. |
| CLM-D03-001 | PhoGPT corpus is 102 billion words | SRC-009;SRC-010 | CORRECTED | Sources say 102B TOKENS, not words. |
| CLM-D04-001 | SEA-Spoof covers six SEA languages and >700 hours | SRC-004 | SUPPORTED_WITH_SCOPE | Supported by paper abstract; benchmark claims need methods/results tables. |
| CLM-B01-001 | AELLERGY MF+ is a fixed montelukast + fexofenadine product with specified regulatory status | MISSING | HOLD | Need Thai FDA registration, approved label, dosage form and manufacturer identity. |
| CLM-B02-001 | MDVs and mitoEVs are interchangeable terms | SRC-005;SRC-006;SRC-007 | REJECTED_AS_STATED | Reviews distinguish intracellular MDVs from extracellular mitoEVs/mitovesicles; context-specific terminology. |
| CLM-B02-002 | Specific isolation/filtration/cold-processing parameters produce safe active vesicles | MISSING | HOLD | No validated process dossier, particle characterization, potency, sterility, endotoxin or reproducibility evidence. |
| CLM-B03-001 | Placental extract claims establish clinical efficacy/safety | MISSING | HOLD | Require product-specific regulator dossier and controlled clinical evidence. |
| CLM-B04-001 | PIA-KRASv2-Nb has experimentally validated high affinity | SRC-008 | NOT_ESTABLISHED | Paper describes computational predictions; predicted Kd/ipTM/MD are not measured binding or clinical validation. |
| CLM-P01-001 | Anyonic fractional quantum Hall properties have experimental support | SRC-012 | SUPPORTED_WITH_SCOPE | Evidence is specific to reported device/regime and measured observable. |
| CLM-P02-001 | Infinite-well eigenfunctions are normalized as sqrt(2/L) sin(n pi x/L) | SRC-014 | SUPPORTED_EDUCATIONAL | Standard result for stated 1D infinite-well boundary conditions. |
| CLM-P03-001 | Penrose efficiency 20.7% applies universally to Kerr energy extraction | SRC-015 | REJECTED_AS_STATED | Figure is model/process-specific; distinguish geometric Penrose process from Blandford–Znajek. |
| CLM-P04-001 | Yang–Mills instantons resolve the Millennium mass-gap problem | SRC-013 | NOT_ESTABLISHED | The reviewed problem remains open; instanton literature is not a proof of existence and mass gap. |
| CLM-C03-001 | Thailand opened the entire 6 GHz band for unlicensed Wi-Fi | SRC-011 | REJECTED_AS_STATED | Cited NBTC listing specifies 5925–6425 MHz; 6425–7125 MHz must be treated separately. |
| CLM-C01-001 | Schiff-base spectra and peak assignments are verified | MISSING | HOLD | Original spectra, instrument/method, solvent, units, peak list and source paper absent. |
| CLM-C02-001 | EKASIT 613 F / KA 800 cleaner specifications are verified | MISSING | HOLD | Need manufacturer SDS/TDS, CAS identifiers, test methods and regulatory status. |
| CLM-C04-001 | Mg/carbonate-substituted apatite FTIR peak claims are verified | MISSING | HOLD | Peak positions/intensities and original spectra/source are absent. |
| CLM-L01-001 | Civil-servant Medical Technologist bail-guarantee ranges are official fixed amounts | MISSING | HOLD | Need applicable court/agency regulations, date, jurisdiction, position level and case-specific order. |
| CLM-L02-001 | Named case summaries accurately state procedural history and rulings | MISSING | HOLD | Need case number, court, date, primary order/judgment and current procedural status. |

## Cross-cutting corrections
1. PhoGPT is described as trained on 102B TOKENS, not 102B words.
2. MDVs and mitoEVs/mitovesicles must not be treated as synonymous without context; intracellular trafficking and extracellular release are distinct contexts.
3. PIA-KRASv2-Nb is computational/theoretical; predicted affinity is not experimental binding validation.
4. The cited NBTC source identifies 5925–6425 MHz; it does not establish unlicensed access to the full 5925–7125 MHz band.
5. Penrose 20.7% is tied to a specific geometric process/model in the cited paper; it is not a universal Kerr/BZ efficiency.
6. Yang–Mills mass-gap remains an open mathematical problem according to the cited 2026 review.

## HOLD items
AELLERGY MF+ product/regulatory claims; mitochondrial vesicle isolation/sterility/potency process; placental extract clinical claims; exact V2X CAGR; 49 data-centre project pause count; chemical spectra and cleaning-product specifications; apatite FTIR values; Thai legal bail ranges and named case histories; exact alert thresholds/SLAs. Each requires its exact original claim plus a traceable primary source.

## Review status
No clinical efficacy, treatment, manufacture, sale, court outcome, regulatory authorization, or operational emergency alert capability is established by this screening ledger.
