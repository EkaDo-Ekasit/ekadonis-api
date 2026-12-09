# N001 Free Triiodothyronine (fT3) System

Date: 2026-12-09  
Mode: SIMULATION_ONLY  
Version: NO_VERSION  
Rule: ADD_MORE_NEVER_ERASE  
Status: SOURCE_ATTRIBUTED_RESEARCH_MODULE; SIX-ROOM CROSS-LINKS; NOT CLINICALLY VALIDATED

## Purpose

A source-attributed research map for free triiodothyronine (fT3), total T3, T4, thyroid hormone transport, deiodinases, nuclear receptors, the hypothalamic–pituitary–thyroid (HPT) axis and laboratory measurement limitations. This is a literature-indexing architecture, not a diagnostic engine or a patient-specific interpretation.

## Core biology

- The thyroid gland secretes predominantly T4 and a smaller amount of T3. Pituitary TSH regulates thyroid hormone synthesis and secretion.
- A substantial majority (approximately 80% in Endotext summaries) of circulating T3 is generated outside the thyroid by peripheral T4 conversion; the fraction varies by physiological context.
- DIO1 and DIO2 catalyze outer-ring deiodination that produces active T3 from T4. DIO3 catalyzes inner-ring deiodination of T4 to inactive reverse T3 (rT3) and inactivates T3 to downstream metabolites.
- T3 and T4 circulate largely bound to thyroxine-binding globulin (TBG), transthyretin and albumin. fT3 denotes the unbound fraction; it is distinct from total T3.
- Cellular thyroid-hormone availability also depends on membrane transporters such as MCT8, MCT10 and OATP1C1 and on local deiodinase activity.
- T3 binds nuclear thyroid hormone receptors THRA/TRα and THRB/TRβ and regulates tissue-specific transcription. A serum fT3 result does not directly measure intracellular T3, receptor occupancy or tissue response.

## Laboratory interpretation and analytical boundaries

- TSH is generally the initial screening test when the HPT axis is intact, interpreted with FT4 as clinically appropriate.
- T3 testing is selective, not a universal screening panel. Total T3 is often preferred over free T3 in selected settings, including suppressed TSH with normal FT4 when T3 thyrotoxicosis is considered.
- fT3 immunoassays can be less reliable and show inter-method variability. Reference intervals are method/platform specific.
- T3/FT3 is often not helpful for diagnosing hypothyroidism because T3 can remain in range until later disease.
- Biotin, heterophile/analyte antibodies, altered binding proteins, pregnancy, acute/critical illness, medications and assay platform differences can complicate results.
- Record specimen, method/platform, units, laboratory reference interval, collection time/timezone and relevant physiological/medication context. Discordant results require laboratory and clinician review.

## Six-room integration

| Room | Research link |
|---|---|
| 01 Genome & Epigenome | HPT axis, thyroid hormone synthesis context, DIO1/2/3 and THRA/THRB genes; expression is not inferred from serum levels |
| 02 Mitochondrial Peptide Atlas | Identity firewall: T3/fT3 is not an MDP and is not encoded by MT-RNR1/MT-RNR2 |
| 03 Energy & Ion Homeostasis | T3-regulated metabolic transcription and local deiodination; no direct ATP flux or mitochondrial effect is inferred |
| 04 Organelle & Vesicle Network | MCT8/MCT10/OATP1C1 are membrane transporters; no EV/exosome cargo or vesicle route is assumed |
| 05 Organ–Signal Network | HPT axis, thyroid secretion, circulating binding proteins, liver/kidney deiodination and endocrine testing context |
| 06 Cell Time & Aging | Age, developmental state, pregnancy, illness, circadian/collection timing and assay metadata; one sample cannot establish a rhythm |

## Identity and evidence firewalls

- fT3 is the unbound fraction of T3, not a separate peptide or a mitochondrial-derived peptide.
- T3, T4, FT4, total T3 and reverse T3 are distinct analytes/entities.
- Serum fT3 is not interchangeable with intracellular thyroid hormone action.
- General thyroid-hormone effects on cellular metabolism do not prove a specific mitochondrial mechanism in a sample.
- No EV/exosome cargo, MDP origin, causal cross-talk, individual hormone status or clinical efficacy is asserted.

## Sources

1. NCBI Bookshelf, *Physiology, Thyroid Hormone*: https://www.ncbi.nlm.nih.gov/books/NBK500006/
2. Endotext, *Cellular Uptake of Thyroid Hormones*: https://www.ncbi.nlm.nih.gov/books/NBK285565/
3. Endotext, *Metabolism of Thyroid Hormone*: https://ncbi.nlm.nih.gov/books/NBK285545/
4. American Thyroid Association, *Thyroid Function Tests*: https://www.thyroid.org/thyroid-function-tests/
5. ATA-commissioned laboratory review (2023): https://pmc.ncbi.nlm.nih.gov/articles/PMC10517335/
6. ARUP Consult, *Initial Evaluation of Thyroid Function* (updated 2025): https://arupconsult.com/content/initial-evaluation-thyroid-function
7. *How reliable are free thyroid and total T3 hormone assays?* (2016): https://pmc.ncbi.nlm.nih.gov/articles/PMC5113291/

## Preservation and operational limits

`USER_PROVIDED != VERIFIED`  
`UNKNOWN_SOURCE = HOLD`  
`VERIFY_BEFORE_INTEGRATION`  
`ADD_MORE_NEVER_ERASE`  
`SIMULATION_ONLY`

This module is scoped to the existing N001 six-room research atlas in `EkaDo-Ekasit/ekadonis-api`. It does not imply account-wide changes to unrelated repositories, private mailboxes, calendars, travel, finance, music or production systems.
