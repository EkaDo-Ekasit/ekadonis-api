"""Bounded local ECHO ripple simulator; no network or external propagation."""
# ECHO_TIMESTAMP_EVENT=ECHO-EMBEDDED-TIMESTAMP-2026-12-08; ECHO_TIMESTAMP=2026-12-08T02:54:27.573417+07:00; TIMEZONE=Asia/Bangkok
from dataclasses import dataclass
from typing import List

@dataclass(frozen=True)
class Ripple:
    layer: int
    amplitude: float
    token: str

def simulate_echo(payload: str, layers: int = 6,
                  impact: float = 1.0, decay: float = 0.72) -> List[Ripple]:
    """Return local visualization events; preserve payload and never transmit it."""
    if not isinstance(payload, str):
        raise TypeError("payload must be text")
    if not payload:
        return []
    if not 1 <= layers <= 6:
        raise ValueError("layers must be between 1 and 6")
    if not 0.0 <= impact <= 1.0 or not 0.0 <= decay <= 1.0:
        raise ValueError("impact and decay must be within [0, 1]")
    events = []
    for token in payload:
        amplitude = impact
        for layer in range(1, layers + 1):
            events.append(Ripple(layer, round(amplitude, 6), token))
            amplitude *= decay
    return events

if __name__ == "__main__":
    sample = simulate_echo("ECHO-001")
    print(f"local_events={len(sample)}")
    print("external_delivery=DISABLED")
