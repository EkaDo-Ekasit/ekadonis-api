# RUN087 — Synthetic Cell Division Simulator

A deterministic, abstract software simulation of binary node division. This does not simulate real cells or cancer biology.

## Defaults
- Initial synthetic nodes: 1
- Division rounds: 5
- Maximum nodes: 128
- Containment: enabled
- Stop when next generation would exceed the configured limit.

Expected baseline population: 1 → 2 → 4 → 8 → 16 → 32.

## Run
```sh
python3 RUN087/simulator.py --initial-cells 1 --generations 5 --max-cells 128 --output RUN087_SIMULATION_RESULT.json
```

## Safety
No biological action, wet-lab operation, release, network access, external write, or clinical prediction. Spatial coordinates are abstract grid coordinates for visualization only.
