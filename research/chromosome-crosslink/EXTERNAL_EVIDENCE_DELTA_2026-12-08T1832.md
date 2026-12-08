# NEBULA N-001 — External evidence delta
Timestamp: 2026-12-08T18:32:00+07:00
Branch: n001-bridge-live
Mode: RESEARCH_ONLY / SIMULATION_ONLY
Policy: ADD_MORE_NEVER_ERASE / VERIFY_BEFORE_INTEGRATION

## Internal baseline readback
- Current branch head before this append: 539b59f6920e149fe0562b377333821ef10bab63.
- Prior RUN034 mm9 enhanced audit: 41,063 peaks, 26,812 genes and 44,459 FANTOM5 enhancer intervals exact reference-slice PASS; 4,194 positional peak-enhancer overlaps; 47,971 FOCS candidate links with 0 exact enhancer-ID matches. FOCS candidate edges remain HOLD.
- Prior RUN035 human HESTA audit reproducibly partial: 19,236 exact gene feature matches pass, 16,185 unmatched/ambiguous features HOLD, across 35,421 H5AD features. Both retries had guarded FAILURE due to unresolved HOLDs.
- Species firewall remains Mus musculus/mm9/GCF_000001635.18 vs Homo sapiens/GRCh38.p12/GCF_000001405.38. No cross-species joins or liftover.

## External source re-check
1. NCBI GEO sample GSM9629291: public sample, Homo sapiens, CS12-13 Embryo1 Section2; STAR alignment reported against GRCh38.p12; HESTA.h5ad and GEF supplementary files listed. This confirms sample/assembly metadata, not feature-level gene/peak coordinates. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629291
2. GEO series GSE326326: spatial transcriptome atlas spanning 77 sagittal sections and 13 human embryos, CS12–23; raw data are not provided in GEO due to privacy concerns. Source: https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326
3. FOCS download page documents FANTOM5 mouse promoter/enhancer genomic positions as GRanges objects/lists on mm9, and human as hg19. This supports assembly-specific provenance; it does not establish coordinate convention for the separate FOCS interaction table. Source: https://acgt.cs.tau.ac.il/focs/download.html
4. Official FANTOM5 index lists mouse mm9/mm10 and human GRCh37/GRCh38 resource tracks. Source: https://fantom.gsc.riken.jp/5/index.html
5. GenomeInfoDb assembly registry lists GRCh38.p12 as GCF_000001405.38 (2017-12-21). Source: https://rdrr.io/bioc/GenomeInfoDb/src/inst/registered/NCBI_assemblies/Homo_sapiens.R
6. mm9 reference assembly cross-reference: NCBI37/MGSCv37 and GCF_000001635.18. Source: https://epd.expasy.org/mga/AssemblyTable.html

## Reconciliation / safety
- GEO sample metadata corroborates GRCh38.p12 for GSM9629291; no extra coordinate claims were inferred from GEO metadata.
- FANTOM5 GRanges are assembly-specific interval sources. Preserve 1-based closed source intervals and explicitly convert only in the validated FASTA-slicing pipeline.
- Do not apply a guessed coordinate convention to FOCS interaction table rows.
- Do not convert candidate overlap into enhancer activity, target gene identity or causality.
- Human HESTA unmatched/ambiguous feature IDs remain HOLD; no unverified identifier mapping or coordinate promotion.
- Preserve mouse and human species firewall.

## Missing links / next work
- Materialize artifact-level detailed feature rows into repository-native accession-keyed crosslink tables; current chromosome summary is aggregate.
- Resolve room IDs from a real repository schema before assigning any chromosome-room identity.
- Reconcile GSE126400 source coordinate convention and JMJD3 1,004 MACS-only intervals.
- Resolve FOCS enhancer-ID crosswalk before accepting candidate promoter links.
- Extend human HESTA mapping only with authoritative identifier crosswalks; no enhancers or peaks from spatial RNA alone.

## Travel route/time/place and playlist workflow — intake HOLD
- Origin context: Nakhon Pathom, Mueang Nakhon Pathom, Thailand (city-level only).
- Destination: NOT PROVIDED.
- Travel date: NOT PROVIDED.
- Transport mode: NOT PROVIDED.
- Flight Network is for commercial passenger flights only; no flight query until destination/date are known.
- Ground route, travel duration, opening hours and visit times require a selected destination and date; use current source-backed map/business/official place information, not project-genomics data as route evidence.
- Playlist curation can be tailored to the verified route duration, travel time and destination after itinerary inputs. Apple Music batch matching can prepare a draft with verified catalog metadata; it does not automatically save a playlist. Spotify connector was not exposed in the current tool inventory.
- Do not fabricate travel duration, departure time, destination, or playlist save status.

## Connector snapshot
- Supabase: selected org ID iyqftrwqojsksexxttdr; project count 0; current project cost quote USD 0/month. Project not created pending explicit acknowledgement of quoted cost.
- Slack: workspace listing returned no accessible workspaces; no Slack post sent.
- Data settings read failed internally; no Data settings or artifacts changed.
- Binance tools are public market-data endpoints; no order/trading operation.
- Apple Music supports catalog search and batch track metadata; no playlist write operation.
- Flight Network search is available but no route query due to missing destination/date.
- No emails sent, playlist changed, trade executed, project created, or main branch modified.
