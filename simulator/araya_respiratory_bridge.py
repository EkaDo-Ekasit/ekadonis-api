#!/usr/bin/env python3
"""ARAYA Respiratory Bridge: offline-first local search and governed handoff.
Searches only folders explicitly supplied by the operator. No network or execution.
Python standard library only.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.688616+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations
import argparse
import json
import os
from pathlib import Path
from typing import Iterable

VERSION = "0.1.0"
TEXT_SUFFIXES = {".txt", ".md", ".json", ".jsonl", ".csv", ".yaml", ".yml"}
MAX_FILE_BYTES = 2_000_000
MAX_RESULTS = 500

def iter_files(roots: Iterable[str]) -> Iterable[Path]:
    for raw_root in roots:
        root = Path(raw_root).expanduser()
        if not root.exists() or not root.is_dir():
            continue
        for current, dirs, names in os.walk(root, followlinks=False):
            dirs[:] = sorted(d for d in dirs if not d.startswith(".") and not (Path(current) / d).is_symlink())
            for name in sorted(names):
                path = Path(current) / name
                if path.is_symlink() or path.suffix.lower() not in TEXT_SUFFIXES:
                    continue
                try:
                    if path.stat().st_size <= MAX_FILE_BYTES:
                        yield path
                except OSError:
                    continue

def search_local(roots: Iterable[str], query: str, limit: int = 50) -> list[dict]:
    terms = [term.casefold() for term in query.split() if term.strip()]
    if not terms:
        return []
    found: list[dict] = []
    for path in iter_files(roots):
        try:
            lines = path.read_text(encoding="utf-8", errors="replace").splitlines()
        except OSError:
            continue
        for line_no, line in enumerate(lines, start=1):
            folded = line.casefold()
            if all(term in folded for term in terms):
                found.append({
                    "source_path": str(path.resolve()),
                    "line": line_no,
                    "excerpt": line.strip()[:500],
                    "source_status": "USER_PROVIDED",
                    "verification_status": "UNVERIFIED",
                    "permission_status": "LOCAL_FOLDER_SELECTED_BY_OPERATOR",
                    "execution_authorized": False,
                })
                if len(found) >= min(max(limit, 1), MAX_RESULTS):
                    return found
    return found

def make_handoff(results: list[dict], query: str) -> dict:
    return {
        "record_type": "ARAYA_RESPIRATORY_HANDOFF",
        "version": VERSION,
        "mode": "OFFLINE_EXPORT",
        "status": "SIMULATED",
        "query": query,
        "results": results,
        "governance": {
            "append_only_intent": True,
            "source_records_mutated": False,
            "evidence_promoted": False,
            "execution_authorized": False,
            "external_transmission_authorized": False,
            "human_review_required": True,
        },
    }

def write_handoff(path: str, payload: dict) -> None:
    target = Path(path).expanduser()
    target.parent.mkdir(parents=True, exist_ok=True)
    with target.open("x", encoding="utf-8", newline="\n") as handle:
        json.dump(payload, handle, ensure_ascii=False, indent=2)
        handle.write("\n")

def main() -> int:
    parser = argparse.ArgumentParser(description="ARAYA offline-first respiratory bridge")
    parser.add_argument("--roots", required=True, help="Comma-separated local folders explicitly selected")
    parser.add_argument("--query", required=True, help="Literal words to search")
    parser.add_argument("--output", help="New JSON handoff path; existing files are never overwritten")
    parser.add_argument("--limit", type=int, default=50)
    args = parser.parse_args()
    roots = [p for p in args.roots.split(",") if p.strip()]
    results = search_local(roots, args.query, args.limit)
    payload = make_handoff(results, args.query)
    if args.output:
        write_handoff(args.output, payload)
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
