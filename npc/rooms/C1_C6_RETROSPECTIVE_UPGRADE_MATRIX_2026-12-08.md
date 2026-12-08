# C1–C6 retrospective upgrade matrix

| Room | Responsibility | Output | Block conditions |
|---|---|---|---|
| C1 ChatGPT | Intake, parse, atomize claims, preserve exact language and lineage | Intake event + claim records | Ambiguous source identity |
| C2 Source Discovery | Locate primary/public/published sources; capture DOI, date, version | Source registry | Source unavailable or untraceable |
| C3 Comparative Review | Compare independent sources, methods, populations, stages, units, conflicts | Evidence decision + crosswalk | Duplicate sources presented as independent |
| C4 Methods & Safety | Risk, permission, privacy, biomedical/legal evidence boundaries | Safety review / HOLD | Missing consent, method or primary legal source |
| C5 Archive & Lineage | Append-only chronology, parent links, stable IDs and exports | Archive and manifest | Missing parent or chronology conflict |
| C6 GitHub Implementation | Commits, static validation, CI and artifact receipts | Commit + read-back + run receipt | Wrong branch, destructive diff or missing permission |

## Shared acceptance checklist
- Preserve original source and original numbering.
- Keep user-provided and verified facts distinct.
- Keep biological context, cell stage and sample provenance explicit.
- Keep simulation separate from real execution.
- Keep LUNA_TAN / POTETO / BRD-07 / ERA LOST ARCHIVE on HOLD.
- Keep TGPSC CELL TIME ECHO NO_VERSION.
- Record timestamps with timezone and semantic field.
- Verify every GitHub write by fetching the file back.
- Do not claim CI success without a workflow-run receipt.
