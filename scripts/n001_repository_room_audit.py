#!/usr/bin/env python3
"""Read-only, offline audit for NEBULA repository rooms and text artifacts.

The scanner never imports or executes repository Python files, follows no
network links, changes no files, and never prints candidate secret values.
"""
from __future__ import annotations

import argparse
import ast
import json
import re
from collections import Counter, defaultdict
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

EXTENSIONS = (".py", ".txt", ".md", ".tzm", ".html")
SKIP_DIRS = {".git", ".venv", "venv", "node_modules", "__pycache__", ".mypy_cache", ".pytest_cache"}
LINK_RE = re.compile(r"!?(?:\[[^\]]*\])\(([^)]+)\)")
SECRET_PATTERNS = (
    ("github_token_candidate", re.compile(r"\b(?:gh[pousr]_[A-Za-z0-9_]{20,}|github_pat_[A-Za-z0-9_]{20,})\b")),
    ("aws_access_key_candidate", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("private_key_header", re.compile(r"-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----")),
    ("api_key_candidate", re.compile(r"\bsk-[A-Za-z0-9]{24,}\b")),
)


class QuietHTMLParser(HTMLParser):
    """HTMLParser wrapper: syntax exceptions only, not full HTML conformance."""


def _read_text(path: Path):
    raw = path.read_bytes()
    if b"\x00" in raw:
        return None, "NUL_BYTE"
    try:
        return raw.decode("utf-8-sig"), None
    except UnicodeDecodeError:
        return None, "NOT_UTF8"


def _local_link_target(source: Path, raw_target: str):
    target = raw_target.strip().strip("<>")
    if not target or target.startswith("#"):
        return None
    parsed = urlparse(target)
    if parsed.scheme or parsed.netloc or target.startswith("mailto:"):
        return None
    path_part = unquote(parsed.path)
    if not path_part:
        return None
    return (source.parent / path_part).resolve()


def audit(root: Path):
    root = root.resolve()
    candidates = []
    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.relative_to(root).parts):
            continue
        if path.is_file() and path.suffix.lower() in EXTENSIONS:
            candidates.append(path)

    extension_counts = Counter()
    room_counts = Counter()
    findings = []
    family_map = defaultdict(list)
    text_cache = {}

    for path in sorted(candidates):
        rel = path.relative_to(root).as_posix()
        ext = path.suffix.lower()
        extension_counts[ext] += 1
        parts = Path(rel).parts
        room = parts[0] if len(parts) > 1 else "(root)"
        room_counts[room] += 1
        family_map[(path.parent, path.stem)].append(rel)

        text, error = _read_text(path)
        if error:
            findings.append({"severity": "HOLD", "kind": error, "path": rel})
            continue
        text_cache[path] = text
        if text and not text.endswith("\n"):
            findings.append({"severity": "REVIEW", "kind": "MISSING_FINAL_NEWLINE", "path": rel})
        if text and "\r\n" in text and "\n" in text.replace("\r\n", ""):
            findings.append({"severity": "REVIEW", "kind": "MIXED_LINE_ENDINGS", "path": rel})

        if ext == ".py":
            try:
                ast.parse(text, filename=rel)
            except SyntaxError as exc:
                findings.append({
                    "severity": "HOLD", "kind": "PYTHON_SYNTAX_ERROR",
                    "path": rel, "line": exc.lineno, "detail": exc.msg,
                })
        elif ext == ".html":
            try:
                parser = QuietHTMLParser()
                parser.feed(text)
                parser.close()
            except Exception as exc:  # parser exception, not a security verdict
                findings.append({
                    "severity": "REVIEW", "kind": "HTML_PARSE_EXCEPTION",
                    "path": rel, "detail": type(exc).__name__,
                })

        for line_no, line in enumerate(text.splitlines(), 1):
            for kind, pattern in SECRET_PATTERNS:
                if pattern.search(line):
                    findings.append({
                        "severity": "HOLD", "kind": kind, "path": rel,
                        "line": line_no, "detail": "candidate only; value suppressed",
                    })

    # Check relative Markdown links only when the target is a local path.
    for path, text in text_cache.items():
        if path.suffix.lower() != ".md":
            continue
        rel = path.relative_to(root).as_posix()
        for line_no, line in enumerate(text.splitlines(), 1):
            for match in LINK_RE.finditer(line):
                target = _local_link_target(path, match.group(1))
                if target is not None and not target.exists():
                    findings.append({
                        "severity": "REVIEW", "kind": "BROKEN_LOCAL_LINK",
                        "path": rel, "line": line_no,
                        "detail": match.group(1)[:180],
                    })

    for (_, stem), members in family_map.items():
        if len(members) > 1:
            findings.append({
                "severity": "INFO", "kind": "MULTIFORMAT_FAMILY",
                "path": members[0], "detail": {"stem": stem, "members": sorted(members)},
            })

    findings.sort(key=lambda x: (x["severity"], x["path"], x["kind"], x.get("line", 0)))
    severity_counts = Counter(item["severity"] for item in findings)
    return {
        "audit": "N001_REPOSITORY_ROOM_AUDIT",
        "mode": "READ_ONLY_OFFLINE",
        "root": str(root),
        "extensions": list(EXTENSIONS),
        "file_count": len(candidates),
        "extension_counts": {ext: extension_counts.get(ext, 0) for ext in EXTENSIONS},
        "top_level_room_file_counts": dict(sorted(room_counts.items())),
        "directory_count": sum(1 for p in root.rglob("*") if p.is_dir()
                               and not any(part in SKIP_DIRS for part in p.relative_to(root).parts)),
        "finding_counts": {key: severity_counts.get(key, 0) for key in ("HOLD", "REVIEW", "INFO")},
        "findings": findings,
        "limitations": [
            "Python files are parsed with AST; they are never imported or executed.",
            "HTMLParser exceptions are not a full HTML conformance or browser test.",
            "Markdown local-link checking is best-effort and does not validate external URLs.",
            "TXT and TZM receive encoding/line-ending checks only; no undocumented TZM grammar is assumed.",
            "Secret-pattern matches are candidates, not proof; matched values are never emitted.",
            "This audit does not test runtime behavior, dependencies, CI execution, permissions, or clinical validity.",
        ],
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--json", action="store_true", help="emit machine-readable JSON")
    args = parser.parse_args()
    result = audit(args.root)
    if args.json:
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(f'{result["audit"]}={result["mode"]}')
        print(f'FILES={result["file_count"]} DIRS={result["directory_count"]}')
        print("EXTENSIONS=" + json.dumps(result["extension_counts"], sort_keys=True))
        print("FINDINGS=" + json.dumps(result["finding_counts"], sort_keys=True))
        for item in result["findings"]:
            print(f'{item["severity"]} {item["kind"]} {item["path"]}:{item.get("line", "-")}')


if __name__ == "__main__":
    main()
