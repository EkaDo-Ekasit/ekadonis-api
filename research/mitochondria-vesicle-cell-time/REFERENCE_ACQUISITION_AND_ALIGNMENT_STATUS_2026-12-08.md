# N001 Reference Acquisition and MDP Alignment Status
Date: 2026-12-08
Mode: SIMULATION_ONLY
Version: NO_VERSION
Rule: ADD_MORE_NEVER_ERASE
Branch: n001-bridge-live

## Evidence state
| Gate | State | Evidence / next action |
|---|---|---|
| Original RHNumtS.2 workbook | DOWNLOAD_PENDING | Publisher Additional file 1 is identified as `12864_2011_3668_MOESM1_ESM.XLS`; original hg18 coordinates must remain immutable. |
| Full GRCh38.p14 | DOWNLOAD_PENDING | NCBI accession `GCF_000001405.40`; acquire full genomic FASTA, sequence report, NCBI MD5 and locally computed SHA-256. |
| hg18 → GRCh38.p14 liftover | NOT_RUN | Requires original workbook parsing, a pinned hg18ToHg38 chain, and explicit reporting of mapped/unmapped/split/multi-mapped intervals. |
| MDP alignment | NOT_RUN | Align all eight candidate sequences against GRCh38.p14 nuclear FASTA, RHNumtS.2 intervals and MTRNR2L1–13 loci; preserve raw BLAST output. |
| NUMT exclusion | NOT_PASSED | No candidate-specific full-genome alignment or sample-specific check has been verified. |
| Genomic origin | U/HOLD | No origin promotion. Reference availability alone is not origin evidence. |

## Source anchors
- RHNumtS.2 original article: https://doi.org/10.1186/1471-2164-12-517
- RHNumtS.2 Additional file 1: `12864_2011_3668_MOESM1_ESM.XLS`
- NCBI GRCh38.p14: https://www.ncbi.nlm.nih.gov/datasets/genome/GCF_000001405.40/
- NCBI package documentation: https://www.ncbi.nlm.nih.gov/datasets/docs/v2/reference-docs/data-packages/genome/

The RHNumtS.2 paper describes 766 HSP fragments and 585 assembled NumtS, using hg18 nuclear coordinates and rCRS mitochondrial coordinates. Its original supplementary workbook is a source artifact, not the hg19/GRCh38 BED derivatives already in this repository.

## Reproducible commands
NCBI Datasets CLI:
```bash
datasets download genome accession GCF_000001405.40 --include genome,seq-report --filename GRCh38.p14.zip
unzip -q GRCh38.p14.zip -d GRCh38.p14
```

Liftover must be performed only after extracting nuclear intervals from the original XLS:
```bash
# Use a pinned UCSC hg18ToHg38 chain and a documented BED conversion.
liftOver rhnumts2_hg18.bed hg18ToHg38.over.chain.gz rhnumts2_grch38_mapped.bed rhnumts2_grch38_unmapped.bed
```

Do not infer the BED columns from the existing derived files. Record the workbook sheet, row identifiers, coordinate conventions and 0-based/1-based conversion. Keep original coordinates in a separate immutable file.

Candidate alignment plan:
```bash
makeblastdb -in GCF_000001405.40_GRCh38.p14_genomic.fna -dbtype nucl -out grch38p14_nuclear
blastn -task blastn -query MDP_ORF_CANDIDATES_NC_012920_1.fasta \
  -db grch38p14_nuclear -dust no -evalue 1e-3 -outfmt 6 \
  -out MDP_vs_GRCh38p14.tsv
```

Repeat against extracted RHNumtS.2 genomic intervals and MTRNR2L1–13 sequences. Preserve query ID, subject accession, coordinates, strand, identity, alignment length, query/subject coverage, gaps, e-value, bit score, BLAST version and database checksum. Include both strands and retain all HSPs, not only the top hit.

## Guardrails
- A no-hit against a catalogue is not proof that a person has no NUMT; private and individual-specific insertions remain possible.
- RHNumtS.2 hg18 coordinates must never be relabelled GRCh38 without a versioned liftover.
- Candidate alignment is not proof of transcription, peptide translation, biological function or genomic origin.
- NUMT exclusion remains NOT_PASSED until the complete comparison and sample-specific limitations are assessed.


## Append-only update — Human–Mitochondria–Organ–Cell-Time atlas (2026-12-08)
- External research atlas created: `HUMAN_MITO_ORGAN_CELLTIME_RESEARCH_ATLAS_2026-12-08.md`
- Machine-readable map created: `HUMAN_MITO_ORGAN_CELLTIME_MASTER_MAP_2026-12-08.json`
- Six room crosslinks appended; Global Registry now includes tissue/term nodes and source anchors.
- Discussion board: https://github.com/EkaDo-Ekasit/ekadonis-api/issues/9
- New literature anchors: MDP review (2024), Humanin/SHLP6 conservation study (2023), NCBI MT-RNR2 record, Human Cell Atlas portal, human retina BioProject PRJNA1104225, NCBI calcium/phosphate reference, MAM review (2025), inter-organelle crosstalk review (2026).
- Interpretation boundary: literature-supported candidate loci do not prove translation, tissue-specific expression, vesicle cargo, clinical efficacy or sample-specific genomic origin.
- NUMT exclusion remains NOT_PASSED; full MDP alignment remains NOT_RUN; genomic origin remains U/HOLD.
- Original terms “AMPs”, “Exosomes Quinn”, “Function”, “PRP”, “Na+-k+plum” and “Bird” remain preserved with explicit ambiguity/species holds.


## Append-only update — six-room research cycle 02 (2026-12-08)
- Added public evidence anchors for mitochondrial Ca2+ signaling (Nature Reviews Molecular Cell Biology, 2025) and mitochondria–lysosome crosstalk (published 2026-11-17).
- Re-audited all six room scopes: genome/epigenome; MDP candidates; energy/ion homeostasis; organelle/vesicle network; organ/signal network; cell-time/aging.
- New source interpretation: Ca2+ handling and mitochondria–lysosome communication are general mechanisms; neither proves MDP-specific signaling or MDP cargo loading into EVs/exosomes.
- Checked GitHub Actions artifacts for run 48090425531: zero artifacts returned at this check. RHNumtS.2 original workbook and complete GRCh38.p14 package remain DOWNLOAD_PENDING.
- Full MDP alignment NOT_RUN; hg18→GRCh38 liftover NOT_RUN; NUMT exclusion NOT_PASSED; genomic origin U/HOLD.
- Discussion board remains Issue #9; this cycle is appended as a new conversation comment.


## Append-only update — six-room research cycle 02 (2026-12-08)
- Added mitochondrial Ca2+ signaling review (2025) and mitochondria–lysosome crosstalk review (published 2026-11-17).
- Re-audited all six room scopes. General Ca2+ and mitochondria–lysosome mechanisms do not prove MDP-specific signaling or cargo loading into EVs/exosomes.
- GitHub Actions artifact query for run 48090425531 returned zero artifacts. RHNumtS.2 original workbook and complete GRCh38.p14 package remain DOWNLOAD_PENDING.
- Full MDP alignment NOT_RUN; hg18→GRCh38 liftover NOT_RUN; NUMT exclusion NOT_PASSED; genomic origin U/HOLD.
- Discussion board update is appended to Issue #9.
