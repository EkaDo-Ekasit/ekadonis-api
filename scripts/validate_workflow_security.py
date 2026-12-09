#!/usr/bin/env python3
"""Dependency-free static contract checks for N001 GitHub Actions workflows."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
WORKFLOW_DIR = ROOT / ".github" / "workflows"
WRITE_ALLOWLIST = {
    "n001-cardiac-geo-refresh.yml",
    "n001_echo_heartbeat.yml",
    "n001_embed_echo_timestamps.yml",
}

def audit():
    errors = []
    workflows = sorted(p for p in WORKFLOW_DIR.glob("*.yml"))
    if not workflows:
        errors.append("No workflow YAML files found.")

    counts = {"workflows": len(workflows), "read": 0, "write": 0, "actions": 0}
    observed_write = set()

    for path in workflows:
        text = path.read_text(encoding="utf-8")
        name = path.name
        permission = re.search(r"(?m)^permissions:\s*\n((?:^[ \t]+[^\n]*\n)+)", text)
        if not permission:
            errors.append(f"{name}: missing explicit top-level permissions block")
        else:
            block = permission.group(1)
            if re.search(r"(?m)^\s+contents:\s*read\s*$", block):
                counts["read"] += 1
            elif re.search(r"(?m)^\s+contents:\s*write\s*$", block):
                counts["write"] += 1
                observed_write.add(name)
                if name not in WRITE_ALLOWLIST:
                    errors.append(f"{name}: contents: write is not allowlisted")
            elif re.search(r"(?m)^\s+[^:]+:\s*write\s*$", block):
                errors.append(f"{name}: unexpected write permission in {block.strip()!r}")
            else:
                errors.append(f"{name}: contents permission must be explicitly read or write")
            if "write-all" in block:
                errors.append(f"{name}: write-all is prohibited")

        for match in re.finditer(r"(?m)^\s*uses:\s*([^\s#]+)", text):
            action = match.group(1)
            if action.startswith("./") or action.startswith("docker://"):
                continue
            counts["actions"] += 1
            if not re.search(r"@[0-9a-f]{40}$", action):
                errors.append(f"{name}: action is not pinned to a full 40-character SHA: {action}")

        if re.search(r"(?m)^\s*pull_request_target\s*:", text):
            errors.append(f"{name}: pull_request_target requires separate security review")
        if re.search(r"(?m)^\s*workflow_run\s*:", text):
            errors.append(f"{name}: workflow_run requires separate security review")

    if observed_write != WRITE_ALLOWLIST:
        errors.append(
            "Write allowlist mismatch: expected "
            + ", ".join(sorted(WRITE_ALLOWLIST))
            + "; observed "
            + ", ".join(sorted(observed_write))
        )

    print(
        "WORKFLOW_SECURITY_CONTRACT "
        + " ".join(f"{key}={value}" for key, value in counts.items())
    )
    if errors:
        for error in errors:
            print("FAIL: " + error)
        return 1
    print("PASS: explicit least-privilege permissions, write allowlist, immutable action SHAs")
    return 0

if __name__ == "__main__":
    sys.exit(audit())
