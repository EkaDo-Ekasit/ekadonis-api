#!/usr/bin/env python3
"""Offline, deterministic demonstration of NEBULA ant pheromone matching.

This simulator uses synthetic in-memory records only. It does not connect to
GitHub, a database, agents, people, networks, or external resources. It stops
at proposing matches; it never claims or dispatches a task.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.637887+07:00; TIMEZONE=Asia/Bangkok
from dataclasses import dataclass
from typing import Tuple


@dataclass(frozen=True)
class Task:
    signal_id: str
    title: str
    required_skills: Tuple[str, ...]
    state: str = "OPEN"


@dataclass(frozen=True)
class Resource:
    signal_id: str
    title: str
    skills: Tuple[str, ...]
    state: str
    evidence: str
    permission: str


def propose_matches(tasks, resources):
    """Return deterministic proposals; never mutate task/resource state."""
    proposals = []
    for task in sorted(tasks, key=lambda item: item.signal_id):
        if task.state != "OPEN":
            continue
        for resource in sorted(resources, key=lambda item: item.signal_id):
            if resource.state != "AVAILABLE":
                continue
            if resource.evidence != "VERIFIED":
                continue
            if resource.permission != "AUTHORIZED":
                continue
            overlap = sorted(set(task.required_skills) & set(resource.skills))
            if overlap:
                proposals.append({
                    "signal_type": "P05_EXCHANGE_SCENT",
                    "task_id": task.signal_id,
                    "resource_id": resource.signal_id,
                    "matched_skills": overlap,
                    "status": "PROPOSED_ONLY",
                    "owner_acceptance_required": True,
                })
    return proposals


def main():
    # Synthetic examples only. No real people, accounts, or resources.
    tasks = [
        Task("T-001", "Prepare a public-source bibliography", ("research", "citation")),
        Task("T-002", "Validate a sample dataset schema", ("data-quality",)),
        Task("T-003", "Already assigned task", ("research",), state="CLAIMED"),
    ]
    resources = [
        Resource("R-001", "Verified public documentation index",
                 ("research", "citation"), "AVAILABLE", "VERIFIED", "AUTHORIZED"),
        Resource("R-002", "Unverified dataset lead",
                 ("data-quality",), "AVAILABLE", "UNKNOWN", "AUTHORIZED"),
        Resource("R-003", "Restricted data sample",
                 ("data-quality",), "AVAILABLE", "VERIFIED", "NOT_GRANTED"),
    ]
    proposals = propose_matches(tasks, resources)
    print("NEBULA ANT PHEROMONE — OFFLINE SIMULATION")
    print("Synthetic records only; no dispatch, claim, or resource transfer.\n")
    if not proposals:
        print("No eligible matches.")
    for proposal in proposals:
        print(
            f"{proposal['signal_type']}: task={proposal['task_id']} "
            f"resource={proposal['resource_id']} "
            f"skills={','.join(proposal['matched_skills'])} "
            f"status={proposal['status']} "
            f"approval={proposal['owner_acceptance_required']}"
        )
    print("\nUnknown evidence and ungranted permission were held back.")


if __name__ == "__main__":
    main()
