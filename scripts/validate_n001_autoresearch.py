from pathlib import Path
import csv

ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / "research" / "autoresearch"

REQUIRED_COLUMNS = [
    "experiment_id", "question", "hypothesis", "evidence_snapshot",
    "inclusion_criteria", "baseline_commit", "candidate_commit",
    "exact_command", "environment", "seed", "primary_metric",
    "baseline_value", "candidate_value", "status", "raw_log_path",
    "reviewer", "limitations", "timestamp", "notes",
]

def validate() -> list[str]:
    errors: list[str] = []

    program = (RESEARCH / "N001_AUTORESEARCH_PROGRAM_2026-12-09.md").read_text(encoding="utf-8")
    protocol = (RESEARCH / "N001_AUTORESEARCH_VALIDATION_PROTOCOL_2026-12-09.md").read_text(encoding="utf-8")
    addendum = (RESEARCH / "N001_AUTORESEARCH_ACCOUNT_WIDE_RESEARCH_ADDENDUM_2026-12-09.md").read_text(encoding="utf-8")
    echo = (RESEARCH / "N001_AUTORESEARCH_ECHO_2026-12-09.tzm").read_text(encoding="utf-8")
    results_path = RESEARCH / "N001_AUTORESEARCH_RESULTS_2026-12-09.tsv"

    for label, content, required in [
        ("program", program, ["NO_VERSION", "SIMULATION_ONLY", "BASELINE", "KEEP", "DISCARD", "HOLD"]),
        ("protocol", protocol, ["G0", "G1", "G2", "G3", "G4", "independent scientific review"]),
        ("addendum", addendum, ["Baseline run: NOT_EXECUTED", "12 reciprocal reviews", "RUN023", "175 repositories"]),
        ("echo", echo, ["NO_VERSION", "BASELINE_RUN: NOT_EXECUTED", "REVIEW_STATE: ALL_PENDING", "MAIN: UNTOUCHED", "APPEND_ONLY: TRUE"]),
    ]:
        for token in required:
            if token.casefold() not in content.casefold():
                errors.append(f"{label}: missing required token {token!r}")

    with results_path.open("r", encoding="utf-8", newline="") as handle:
        rows = list(csv.reader(handle, delimiter="\t"))

    if not rows:
        errors.append("results register is empty")
    else:
        header = rows[0]
        if header != REQUIRED_COLUMNS:
            errors.append(f"results header mismatch: expected {len(REQUIRED_COLUMNS)} exact columns, got {len(header)}")
        if len(set(header)) != len(header):
            errors.append("results header contains duplicate column names")
        if len(rows) != 1:
            errors.append("initial results register must contain only its header until a real baseline is executed")

    return errors

if __name__ == "__main__":
    failures = validate()
    if failures:
        for failure in failures:
            print("FAIL:", failure)
        raise SystemExit(1)
    print("N001 AutoResearch structural validation: PASS")
