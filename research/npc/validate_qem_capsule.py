"""Read-only structural checks for the NEBULA QEM portable capsule.
This script validates archive text only; it does not connect to or control QPU hardware.
"""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.670695+07:00; TIMEZONE=Asia/Bangkok
from pathlib import Path

REQUIRED = (
    "CAPSULE_ID=NPC-QUANTUM-HARDWARE-QEM-PORTABLE-2026-12-08",
    "MODE=PORTABLE_SPECIFICATION_ONLY",
    "GLOBAL_FANOUT=HOLD",
    "EXTERNAL_DELIVERY=DISABLED_BY_DEFAULT",
    "AUTOMATIC_EXECUTION=DISABLED",
    "ACK=RECEIPT_ONLY",
    "PRESERVE_SOURCE=TRUE",
    "LOCAL_ONLY=TRUE",
)

def validate(text: str) -> list[str]:
    return [item for item in REQUIRED if item not in text]

def main() -> int:
    path = Path(__file__).with_suffix(".txt")
    if not path.exists():
        print(f"HOLD: expected sibling capsule file not found: {path.name}")
        return 2
    missing = validate(path.read_text(encoding="utf-8"))
    if missing:
        print("FAIL: missing required fields")
        for item in missing:
            print(f"- {item}")
        return 1
    print("PASS: portable specification guardrails present")
    print("NOTE: no provenance, scientific claim, runtime, or hardware validation performed")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
