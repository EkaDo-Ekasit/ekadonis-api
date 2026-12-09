# NEBULA N-001 — Repository Room Audit Upgrade

- Record: `N001-REPOSITORY-ROOM-AUDIT-20261209`
- Mode: `READ_ONLY_OFFLINE`
- Version: `NO_VERSION`
- Policy: `ADD_MORE_NEVER_ERASE`
- Target extensions: `.py .txt .md .tzm .html`
- Branch: `n001-repo-room-audit-20261209`

## Purpose

Provide a repeatable, non-destructive inspection pass for repository files and room folders. The auditor inventories selected text extensions, parses Python syntax without importing or executing files, performs best-effort HTML parser checks, checks relative Markdown links, identifies multi-format file families, and reports likely secret patterns without printing matched values.

## Current tree inventory

Observed on `n001-lymphatic-pathway-20261209` on 2026-12-09:

| Measure | Count |
|---|---:|
| Git tree entries | 1,769 |
| Files | 1,591 |
| Directories | 178 |
| `.py` | 252 |
| `.txt` | 201 |
| `.md` | 556 |
| `.tzm` | 160 |
| `.html` | 159 |

Largest top-level file areas: `echo/` (560), `research/` (255), `docs/` (92), `npc/` (91), `archive/` (76), `apps/` (66), `.github/` (61), `firmware/` (58), and `reports/` (54). These are inventory counts, not quality scores.

## Audit gates

- `PASS`: inventory and structural checks complete for the selected branch.
- `REVIEW`: line endings, missing newline, broken local link, or HTML parser exception requires inspection.
- `HOLD`: unreadable UTF-8/NUL content, Python syntax error, or a secret-pattern candidate requires human review.
- `INFO`: same-stem multi-format family; compare lineage and keep originals.
- No automatic repair, formatting, deletion, execution, network fetch, or credential scanning outside the checked-out text content.

## Run locally

```bash
python scripts/n001_repository_room_audit.py
python scripts/n001_repository_room_audit.py --json
python -m unittest tests.test_n001_repository_room_audit -v
```

## Known limitations

AST parsing does not prove Python correctness. HTMLParser is not a browser validator. Markdown link checks cover local relative paths only. TXT/TZM are checked as UTF-8 text with basic line-ending checks; no undocumented TZM grammar is imposed. Candidate secret patterns may be false positives. Dependencies, workflows, runtime, permissions, provider sync, clinical validity, and every account repository require separate checks.

## Account-level reconciliation

The current GitHub repository-list call returned 100 repositories at offset 0 and zero at offset 100. An existing Update-Hub record preserves a prior installation-streaming inventory of 176. These results conflict and remain OPEN pending a fresh, comparable inventory. Do not claim all-account completion from either count.

## Governance

This audit is additive and branch-scoped. It does not write to `main`, merge, deploy, publish a GitHub Discussion, modify external provider data, or enable live synchronization.
