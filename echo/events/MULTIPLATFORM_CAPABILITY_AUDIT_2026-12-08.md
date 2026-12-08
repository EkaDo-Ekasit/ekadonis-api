# NEBULA N-001 — Multi-platform capability and evidence audit
Recorded: 2026-12-08 18:17 +07
Branch: n001-bridge-live
Mode: RESEARCH_ONLY / SIMULATION_ONLY / NO_VERSION
Policy: ADD_MORE_NEVER_ERASE
Main: UNTOUCHED

## 1. Repository and workflow state
- Working branch head at audit start: a297a1ad1374f3249e8ca32229cb798ffb98e8a9.
- N001 branch audit #1287 / 48047357899: SUCCESS on that head.
- N001 cardiac evidence integrity #199 / 48047357915: SUCCESS on that head.
- N001 retrospective integrity #205 / 48047357910: SUCCESS on that head.
- The RUN034 base nucleotide audit #1 / 48045900876 remains SUCCESS: 41,063 mouse mm9 BED peaks and 26,812 NCBI GFF3 gene intervals passed exact reference sequence slice checks.
- Enhanced RUN034 #9 / 48047050790 remains IN_PROGRESS at exact mm9 reference/annotation package download. FANTOM5 enhancer sequence results are not yet available.
- Human HESTA RUN035 #1 / 48048390929 is IN_PROGRESS; RUN035 #2 / 48048398751 is PENDING. No human nucleotide PASS counts are claimed.
- Subsequent branch-audit, cardiac-integrity and retrospective-integrity workflows triggered by RUN035 commits were in progress at this snapshot; do not infer success from the earlier #1287 result.

## 2. External source additions
### FANTOM5 / FOCS — mouse mm9
- FOCS download page explicitly labels mouse FANTOM5 enhancer genomic positions as mm9 and describes the enhancer positions as a GRanges list containing chromosome, start, end, name and score.
- The page lists the enhancer-position RData file as 1.1 MB and the mouse mm9 enhancer-promoter interaction table as 8.4 MB.
- The interaction README defines 15 tab-delimited fields, including promoter/enhancer chromosome, start/end, strand, IDs, distance and annotated gene identifiers.
- The README does not state the interaction-table coordinate convention. RUN034 therefore retains these raw interaction coordinates and does not use them for FASTA slicing.
- GRanges positions are interpreted using their native 1-based closed coordinates, then converted to 0-based half-open only for slicing the matching mm9 FASTA.
- FOCS edges remain INFERRED_CANDIDATE_LINK, not proof of causal regulation.

Sources:
- https://acgt.cs.tau.ac.il/focs/download.html
- https://acgt.cs.tau.ac.il/focs/data/README.txt
- https://acgt.cs.tau.ac.il/focs/data/fantom.enh.pos.mm9.RData
- https://acgt.cs.tau.ac.il/focs/data/fantom_mm9_interactions.txt

### HESTA — human GRCh38.p12
- GEO GSE326326 is public Homo sapiens spatial transcriptomics across 77 sagittal sections from 13 embryos, Carnegie stages 12–23.
- GSM9629291 is CS12-13, Embryo1, Section2; sample metadata explicitly states GRCh38.p12 alignment.
- Its processed HESTA.h5ad supplementary file is listed as 199.0 MB; GEF is 5.1 GB. GEO states raw sequencing data are not provided.
- RUN035 reads only the H5AD feature annotation table (var) and maps identifiers to exact NCBI GFF3 gene records before validating gene intervals against GCF_000001405.38 reference sequence.
- This sample is spatial RNA, not ChIP/ATAC; no enhancer or peak coordinates are inferred from expression data.

Sources:
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSE326326
- https://www.ncbi.nlm.nih.gov/geo/query/acc.cgi?acc=GSM9629291

## 3. New human audit workflow
- Workflow: .github/workflows/n001-hesta-human-nucleotide-audit-run035.yml
- Code: research/chromosome-crosslink/hesta-human-run035/hesta_gene_nucleotide_audit_run035.py
- Tests: research/chromosome-crosslink/hesta-human-run035/test_hesta_gene_nucleotide_audit_run035.py
- Reference: GCF_000001405.38 (GRCh38.p12)
- Input: GSM9629291 processed HESTA H5AD
- Exact ID matches only; ambiguous/unmatched feature IDs remain HOLD.
- Exact reference sequence slice SHA-256 recorded for each matched gene interval.
- No mouse-human coordinate joins or liftover.

## 4. Connector capability and action boundary
| Platform | Observed capability/state | Action taken |
|---|---|---|
| GitHub | Repository read/write on n001-bridge-live | Files and workflows added; main untouched |
| Supabase | One organization, free plan; zero projects | No project created; user must choose organization, project name and region before cost quote/creation |
| Slack | No workspace or channel conversations returned | No message posted; channel/workspace unavailable in current connector result |
| Gmail | Four project-keyword matching threads returned | Search only; no messages modified or sent |
| Outlook | Zero matching messages | Search only; no messages modified or sent |
| Spotify | No Spotify connector tool or Spotify plugin result surfaced | No playlist read or write |
| Apple Music | Catalog search and batch track metadata only; no playlist create/edit action | No playlist changed |
| Binance | Public read-only market data tools; no order-placement action exposed | No trade placed |

## 5. Holds and invariants
- Supabase project creation may create billable resources. Do not create until user chooses the organization and specifies project name/region; obtain and present cost before proceeding as required.
- Slack post requires an accessible workspace and exact destination channel; no destination was returned.
- Playlist update requires a target platform, playlist and intended additions/removals. Current Apple Music actions cannot write playlists; no Spotify integration is available in this session.
- Binance connector is read-only for market data; no trade execution action is available.
- Day-5 CPC and Day-7 cardiac EB contexts remain distinct.
- Mouse mm9 and human GRCh38.p12 remain isolated by species firewall.
- GSE126400 coordinate convention and historical 1,004 JMJD3 MACS-only intervals remain HOLD.
- No autonomous runtime, biological intervention, cell/vesicle synthesis, mail/Slack posting, playlist changes, trading, or Supabase project creation occurred.
