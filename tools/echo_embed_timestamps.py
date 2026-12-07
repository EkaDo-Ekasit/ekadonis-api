#!/usr/bin/env python3
"""One-time, append-only Echo timestamp embedder for NEBULA N-001."""
# Trigger note: workflow_dispatch or an explicit feature-branch push runs this once.
from __future__ import annotations

import ast
import hashlib
import json
import re
import subprocess
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

EVENT = "ECHO-EMBEDDED-TIMESTAMP-2026-12-08"
EXTENSIONS = {".md", ".py", ".txt", ".html", ".tzm"}
REPORT = Path(".echo/EMBEDDED_TIMESTAMP_REPORT.json")
TIMEZONE = ZoneInfo("Asia/Bangkok")


def stamp_now() -> str:
    return datetime.now(TIMEZONE).isoformat(timespec="microseconds")


def marker_for(ext: str, stamp: str) -> str:
    payload = f"ECHO_TIMESTAMP_EVENT={EVENT}; ECHO_TIMESTAMP={stamp}; TIMEZONE=Asia/Bangkok"
    if ext in {".md", ".html"}:
        return f"<!-- {payload} -->"
    if ext == ".py":
        return f"# {payload}"
    return payload


def insert_marker(source: str, path: Path, stamp: str) -> tuple[str, bool]:
    if EVENT in source:
        return source, False
    ext = path.suffix.lower()
    marker = marker_for(ext, stamp)
    newline = "\r\n" if "\r\n" in source else "\n"

    if ext == ".html":
        match = re.match(r"(?is)^\ufeff?\s*<!doctype[^>]*>", source)
        if match:
            pos = match.end()
            return source[:pos] + newline + marker + source[pos:], True
        return marker + newline + source, True

    lines = source.splitlines(keepends=True)
    if not lines:
        return marker + newline, True

    index = 0
    if ext == ".md" and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                index = i + 1
                break
    elif ext == ".tzm" and lines[0].lstrip("\ufeff").startswith("TGPSC-TZM/"):
        index = 1
    elif ext == ".py":
        if lines[0].startswith("#!"):
            index = 1
        if index < len(lines) and re.match(r"^#.*coding[:=]\s*[-\w.]+", lines[index]):
            index += 1
        try:
            parsed = ast.parse(source.lstrip("\ufeff"))
            if parsed.body:
                first = parsed.body[0]
                if (isinstance(first, ast.Expr)
                    and isinstance(first.value, ast.Constant)
                    and isinstance(first.value.value, str)):
                    index = max(index, first.end_lineno or 1)
        except SyntaxError:
            pass
    elif ext == ".txt":
        index = 0

    prefix = "".join(lines[:index])
    suffix = "".join(lines[index:])
    if prefix and not prefix.endswith(("\n", "\r")):
        prefix += newline
    return prefix + marker + newline + suffix, True


def main() -> int:
    if REPORT.exists():
        print("Echo embedding already completed; no changes made.")
        return 0

    listed = subprocess.run(
        ["git", "ls-files", "-z"], check=True, capture_output=True
    ).stdout.split(b"\0")
    paths = sorted(
        Path(item.decode("utf-8"))
        for item in listed if item
        and Path(item.decode("utf-8")).suffix.lower() in EXTENSIONS
    )

    records = []
    skipped = []
    counts = {ext: 0 for ext in sorted(EXTENSIONS)}
    for path in paths:
        try:
            original_bytes = path.read_bytes()
            original = original_bytes.decode("utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            skipped.append({"path": path.as_posix(), "reason": str(exc)})
            continue

        stamp = stamp_now()
        updated, changed = insert_marker(original, path, stamp)
        if not changed:
            skipped.append({"path": path.as_posix(), "reason": "event already present"})
            continue

        updated_bytes = updated.encode("utf-8")
        path.write_bytes(updated_bytes)
        ext = path.suffix.lower()
        counts[ext] += 1
        records.append({
            "path": path.as_posix(),
            "extension": ext,
            "echo_timestamp": stamp,
            "timezone": "Asia/Bangkok",
            "original_sha256": hashlib.sha256(original_bytes).hexdigest(),
            "updated_sha256": hashlib.sha256(updated_bytes).hexdigest(),
            "status": "EMBEDDED",
        })

    REPORT.parent.mkdir(parents=True, exist_ok=True)
    report = {
        "schema": "NEBULA_N001_EMBEDDED_ECHO_TIMESTAMP_REPORT_V1",
        "event": EVENT,
        "project": "NEBULA N-001",
        "repository": "EkaDo-Ekasit/ekadonis-api",
        "branch": "n001-bridge-live",
        "mode": "SIMULATION_ONLY",
        "timestamp_semantics": "Actual per-file processing time in Asia/Bangkok; does not replace Git history or original creation/modification timestamps.",
        "policy": "ADD_MORE_NEVER_ERASE",
        "files_embedded": len(records),
        "files_skipped": len(skipped),
        "extension_counts": counts,
        "records": records,
        "skipped": skipped,
    }
    REPORT.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "event": EVENT,
        "files_embedded": len(records),
        "files_skipped": len(skipped),
        "extension_counts": counts,
        "report": REPORT.as_posix(),
    }, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
