#!/usr/bin/env python3
"""Read-only, repository-scoped NEBULA room and source-register inventory."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any
from urllib.parse import urlparse

EXCLUDED_DIRS = {
    ".git", ".venv", "venv", "__pycache__", "node_modules", ".pytest_cache",
    ".mypy_cache", ".ruff_cache", ".pio", "dist", "build", "coverage",
}
SENSITIVE_PATH_PARTS = {
    ".env", "secrets", "credentials", "private_keys", "id_rsa",
}
ALLOWED_EVIDENCE = {
    "SOURCE_VERIFIED", "GITHUB_OBSERVED", "USER_REPORTED", "INFERRED",
    "NOT_FOUND_IN_SCOPE", "NOT_QUERIED", "HOLD",
}
REQUIRED_SOURCE_FIELDS = {
    "source_id", "title", "url", "publisher", "published_at",
    "retrieved_at", "evidence_status", "scope",
}


def _is_excluded(path: Path) -> bool:
    return any(part in EXCLUDED_DIRS or part in SENSITIVE_PATH_PARTS
               or part.startswith(".env") for part in path.parts)


def inventory_rooms(root: Path) -> dict[str, Any]:
    """Inventory directory paths and counts; never read file contents."""
    root = root.resolve()
    rooms: list[dict[str, Any]] = []
    for directory in sorted(p for p in root.iterdir()
                            if p.is_dir() and not _is_excluded(p)):
        files = [
            p for p in directory.rglob("*")
            if p.is_file() and not _is_excluded(p.relative_to(root))
        ]
        dirs = [
            p for p in directory.rglob("*")
            if p.is_dir() and not _is_excluded(p.relative_to(root))
        ]
        room_docs = []
        for candidate in ("README.md", "ROOM.md", "room.json"):
            if (directory / candidate).is_file():
                room_docs.append(candidate)
        rooms.append({
            "room_id": directory.name.upper().replace("-", "_"),
            "path": directory.relative_to(root).as_posix(),
            "directory_count": len(dirs),
            "file_count": len(files),
            "room_metadata_files": room_docs,
            "evidence_status": "GITHUB_OBSERVED",
        })
    all_files = [
        p for p in root.rglob("*")
        if p.is_file() and not _is_excluded(p.relative_to(root))
    ]
    return {
        "schema": "nebula-room-inventory/1",
        "mode": "READ_ONLY_DISCOVERY",
        "scope": "CURRENT_CHECKED_OUT_REPOSITORY_ONLY",
        "repository_root": ".",
        "room_definition": (
            "Each non-excluded first-level directory is a candidate logical room; "
            "metadata files are reported but not required."
        ),
        "room_count": len(rooms),
        "file_count": len(all_files),
        "rooms": rooms,
        "limitations": [
            "Path and count inventory only; file contents are not read.",
            "Private repositories outside this checkout are not queried.",
            "A directory is a candidate room, not proof of a deployed runtime.",
        ],
    }


def validate_source_register(data: Any) -> dict[str, Any]:
    """Validate source-register structure; does not fetch or verify URLs."""
    if not isinstance(data, list):
        raise ValueError("source register must be a JSON array")
    results = []
    for index, item in enumerate(data):
        errors = []
        if not isinstance(item, dict):
            results.append({"index": index, "valid": False,
                            "errors": ["entry must be an object"]})
            continue
        missing = sorted(REQUIRED_SOURCE_FIELDS - set(item))
        if missing:
            errors.append("missing fields: " + ", ".join(missing))
        status = item.get("evidence_status")
        if status not in ALLOWED_EVIDENCE:
            errors.append("evidence_status is not an allowed evidence label")
        parsed = urlparse(str(item.get("url", "")))
        if parsed.scheme != "https" or not parsed.netloc:
            errors.append("url must be an absolute HTTPS URL")
        if not isinstance(item.get("scope"), str) or not item.get("scope", "").strip():
            errors.append("scope must be a non-empty string")
        results.append({"index": index, "source_id": item.get("source_id"),
                        "valid": not errors, "errors": errors,
                        "verification_note": (
                            "STRUCTURE_ONLY_URL_NOT_FETCHED"
                            if not errors else "HOLD"
                        )})
    return {
        "entry_count": len(results),
        "valid_count": sum(x["valid"] for x in results),
        "invalid_count": sum(not x["valid"] for x in results),
        "entries": results,
        "verification_boundary": (
            "Schema validation is not source verification. A URL is not proof."
        ),
    }


def build_report(root: Path, sources_path: Path | None = None) -> dict[str, Any]:
    report: dict[str, Any] = {
        "schema": "nebula-discovery-report/1",
        "mode": "READ_ONLY_DISCOVERY",
        "evidence_policy": "USER-PROVIDED != VERIFIED; UNKNOWN SOURCE = HOLD",
        "inventory": inventory_rooms(root),
        "source_register": {
            "entry_count": 0, "valid_count": 0, "invalid_count": 0,
            "entries": [],
            "verification_boundary": "No source register supplied.",
        },
    }
    if sources_path:
        source_data = json.loads(sources_path.read_text(encoding="utf-8"))
        report["source_register"] = validate_source_register(source_data)
    report["summary"] = {
        "rooms": report["inventory"]["room_count"],
        "files": report["inventory"]["file_count"],
        "source_entries": report["source_register"]["entry_count"],
        "source_entries_structurally_valid":
            report["source_register"]["valid_count"],
        "external_fetch_performed": False,
        "repository_mutated": False,
        "credentials_accessed": False,
    }
    return report


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."))
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--sources", type=Path)
    args = parser.parse_args()
    report = build_report(args.root, args.sources)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(json.dumps(report["summary"], ensure_ascii=False, sort_keys=True))
    return 0 if report["source_register"]["invalid_count"] == 0 else 2


if __name__ == "__main__":
    raise SystemExit(main())
