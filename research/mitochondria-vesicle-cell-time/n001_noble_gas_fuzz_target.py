"""Atheris target for synthetic Noble Gas QC inputs. SIMULATION_ONLY."""
import json
import sys

try:
    import atheris
except ImportError:
    atheris = None

with_imports = getattr(atheris, "instrument_imports", None)
if with_imports:
    with with_imports():
        from n001_noble_gas_anomaly_guard import (
            check_isotope_interference, check_calibration_drift,
            check_inventory_balance, check_recovery_balance,
        )
else:
    from n001_noble_gas_anomaly_guard import (
        check_isotope_interference, check_calibration_drift,
        check_inventory_balance, check_recovery_balance,
    )

TARGETS = (
    check_isotope_interference, check_calibration_drift,
    check_inventory_balance, check_recovery_balance,
)

def TestOneInput(data):
    """Decode arbitrary bytes; malformed encodings/JSON are expected rejects."""
    try:
        value = json.loads(data.decode("utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError):
        return
    if not isinstance(value, dict):
        return
    for target in TARGETS:
        result = target(value)
        if not isinstance(result, list):
            raise AssertionError("guard must return a list")
        for issue in result:
            if not isinstance(issue, dict) or not isinstance(issue.get("code"), str):
                raise AssertionError("guard returned malformed issue")

if __name__ == "__main__":
    if atheris is None:
        raise SystemExit("Atheris is required: pip install atheris")
    atheris.Setup(sys.argv, TestOneInput)
    atheris.Fuzz()
