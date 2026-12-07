#!/usr/bin/env python3
"""Download and audit public LUDB v1.0.1 without exporting ECG samples.

This tool writes only dataset integrity and annotation metadata summaries.
It does not diagnose, classify patients, or upload source data anywhere.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.668358+07:00; TIMEZONE=Asia/Bangkok
from __future__ import annotations

import argparse
import hashlib
import json
import re
import urllib.request
import zipfile
from collections import Counter
from pathlib import Path

DATASET_URL = "https://physionet.org/content/ludb/get-zip/1.0.1/"
LEADS = ("i", "ii", "iii", "avr", "avl", "avf",
         "v1", "v2", "v3", "v4", "v5", "v6")


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def download_archive(destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    request = urllib.request.Request(
        DATASET_URL, headers={"User-Agent": "NEBULA-N001-public-ECG-audit/1.0"}
    )
    with urllib.request.urlopen(request, timeout=120) as response:
        with destination.open("wb") as output:
            while True:
                chunk = response.read(1024 * 1024)
                if not chunk:
                    break
                output.write(chunk)


def extract_archive(archive: Path, destination: Path) -> Path:
    destination.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(archive) as zf:
        bad = zf.testzip()
        if bad:
            raise RuntimeError(f"ZIP CRC failure: {bad}")
        zf.extractall(destination)
    candidates = list(destination.rglob("RECORDS"))
    if len(candidates) != 1:
        raise RuntimeError(f"Expected one RECORDS file; found {len(candidates)}")
    return candidates[0].parent


def verify_checksums(root: Path) -> dict:
    sums = root / "SHA256SUMS.txt"
    if not sums.exists():
        return {"status": "NOT_FOUND", "checked": 0, "mismatches": []}
    checked, missing, mismatches = 0, [], []
    for line in sums.read_text(errors="replace").splitlines():
        match = re.match(r"^([0-9a-fA-F]{64})\s+[* ]?(.+?)\s*$", line)
        if not match:
            continue
        expected, rel = match.groups()
        rel = rel.lstrip("./")
        candidates = [root / rel, root / Path(rel).name]
        file_path = next((p for p in candidates if p.is_file()), None)
        if file_path is None:
            missing.append(rel)
            continue
        checked += 1
        actual = sha256(file_path)
        if actual.lower() != expected.lower():
            mismatches.append({"file": rel, "expected": expected, "actual": actual})
    return {
        "status": "PASS" if checked and not mismatches else "PARTIAL_OR_FAIL",
        "checked": checked,
        "missing": missing,
        "mismatches": mismatches,
    }


def inspect_with_wfdb(root: Path) -> dict:
    try:
        import wfdb
    except ImportError as exc:
        raise RuntimeError("Install dependency first: pip install wfdb") from exc

    records_file = root / "RECORDS"
    records = [x.strip() for x in records_file.read_text().splitlines() if x.strip()]
    record_results = []
    annotation_totals = Counter()
    annotation_files_found = 0

    for record_name in records:
        record_path = root / record_name
        record = wfdb.rdrecord(str(record_path))
        lead_results = {}
        for lead in LEADS:
            annotation_path = record_path.with_suffix("." + lead)
            if not annotation_path.exists():
                continue
            annotation_files_found += 1
            annotation = wfdb.rdann(str(record_path), extension=lead)
            symbols = Counter(annotation.symbol)
            annotation_totals.update(symbols)
            lead_results[lead] = {
                "annotation_count": len(annotation.sample),
                "symbol_counts": dict(sorted(symbols.items())),
            }
        record_results.append({
            "record_id": record_name,
            "sample_rate_hz": float(record.fs),
            "samples_per_lead": int(record.sig_len),
            "lead_names": list(record.sig_name or []),
            "n_sig": int(record.n_sig),
            "annotation_leads_found": sorted(lead_results),
            "annotations": lead_results,
        })

    return {
        "record_count": len(record_results),
        "annotation_files_found": annotation_files_found,
        "annotation_symbol_totals": dict(sorted(annotation_totals.items())),
        "records": record_results,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--workdir", type=Path, default=Path("ecg_public_data"))
    parser.add_argument("--archive", type=Path, default=None)
    parser.add_argument("--report", type=Path, default=Path("ludb_qc_report.json"))
    args = parser.parse_args()

    archive = args.archive or (args.workdir / "ludb-1.0.1.zip")
    if not archive.exists():
        print(f"Downloading public LUDB archive: {DATASET_URL}")
        download_archive(archive)

    root = extract_archive(archive, args.workdir / "ludb-1.0.1")
    checksum_result = verify_checksums(root)
    waveform_result = inspect_with_wfdb(root)

    report = {
        "dataset": "LUDB",
        "version": "1.0.1",
        "source": DATASET_URL,
        "license": "Open Data Commons Attribution License v1.0",
        "archive_sha256": sha256(archive),
        "checksum_verification": checksum_result,
        "waveform_and_annotation_audit": waveform_result,
        "privacy": {
            "raw_waveforms_in_report": False,
            "direct_identifiers_in_report": False,
            "clinical_interpretation_performed": False,
        },
    }
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(json.dumps({
        "report": str(args.report),
        "archive_sha256": report["archive_sha256"],
        "checksum_status": checksum_result["status"],
        "checksums_checked": checksum_result["checked"],
        "records_inspected": waveform_result["record_count"],
        "annotation_files_found": waveform_result["annotation_files_found"],
    }, indent=2))


if __name__ == "__main__":
    main()
