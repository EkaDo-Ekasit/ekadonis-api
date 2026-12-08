#!/usr/bin/env python3
"""Deterministic, offline numeric interval gate. No clock or network access."""
from decimal import Decimal, InvalidOperation
import argparse
import json


def _decimal(value):
    try:
        result = Decimal(str(value))
    except (InvalidOperation, ValueError, TypeError):
        return None
    return result if result.is_finite() else None


def evaluate_gate(value, lower="11.60", upper="11.70", boundary_mode="CLOSED"):
    """Return a stable gate result; values are unitless until a unit is defined."""
    low = _decimal(lower)
    high = _decimal(upper)
    mode = str(boundary_mode).upper()

    if low is None or high is None or low > high or mode not in {"CLOSED", "OPEN"}:
        return {
            "status": "HOLD_INVALID_CONFIGURATION",
            "in_window": None,
            "input": str(value),
            "lower_bound": str(lower),
            "upper_bound": str(upper),
            "boundary_mode": mode,
            "reason": "Bounds must be finite decimals with lower <= upper; mode must be CLOSED or OPEN.",
        }

    candidate = _decimal(value)
    if candidate is None:
        return {
            "status": "HOLD_INVALID_INPUT",
            "in_window": None,
            "input": str(value),
            "lower_bound": str(low),
            "upper_bound": str(high),
            "boundary_mode": mode,
            "reason": "Input must be a finite decimal-compatible scalar.",
        }

    if mode == "CLOSED":
        passed = low <= candidate <= high
    else:
        passed = low < candidate < high

    return {
        "status": "PASS_IN_WINDOW" if passed else "REJECT_OUT_OF_WINDOW",
        "in_window": passed,
        "input": str(candidate),
        "lower_bound": str(low),
        "upper_bound": str(high),
        "boundary_mode": mode,
        "reason": "Scalar satisfies the configured interval." if passed else "Scalar is outside the configured interval.",
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("value", help="unitless scalar to test; no unit is inferred")
    parser.add_argument("--lower", default="11.60")
    parser.add_argument("--upper", default="11.70")
    parser.add_argument("--boundary-mode", choices=("CLOSED", "OPEN"), default="CLOSED")
    args = parser.parse_args()
    print(json.dumps(evaluate_gate(args.value, args.lower, args.upper, args.boundary_mode), indent=2))


if __name__ == "__main__":
    main()
