#!/usr/bin/env python3
"""RUN087 deterministic synthetic cell-division simulation.

This is an abstract software model only. It is not a biological model,
clinical predictor, laboratory protocol, or representation of real cancer.
"""
from __future__ import annotations
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

def simulate(initial_cells: int = 1, generations: int = 5, max_cells: int = 128) -> dict:
    if initial_cells < 1 or generations < 0 or max_cells < initial_cells:
        raise ValueError("Require initial_cells>=1, generations>=0, max_cells>=initial_cells")
    cells = [{"cell_id": f"C{i+1:04d}", "parent_id": None, "generation": 0, "x": i, "y": 0}
             for i in range(initial_cells)]
    events = [{"seq": 1, "event": "CELL_INIT", "generation": 0, "population": len(cells)}]
    counts = [{"generation": 0, "population": len(cells)}]
    next_id = initial_cells + 1
    stopped = False
    for generation in range(1, generations + 1):
        next_cells = []
        for parent in cells:
            # Each abstract node creates two synthetic child nodes.
            if len(cells) + len(next_cells) + 2 > max_cells:
                stopped = True
                events.append({"seq": len(events)+1, "event": "STOP_ON_LIMIT",
                               "generation": generation, "population": len(cells)+len(next_cells),
                               "limit": max_cells})
                break
            for child_index in range(2):
                child = {
                    "cell_id": f"C{next_id:04d}",
                    "parent_id": parent["cell_id"],
                    "generation": generation,
                    "x": (parent["x"] * 2 + child_index),
                    "y": generation
                }
                next_id += 1
                next_cells.append(child)
                events.append({"seq": len(events)+1, "event": "CELL_DIVIDE",
                               "generation": generation, "parent_id": parent["cell_id"],
                               "child_id": child["cell_id"]})
        if stopped:
            break
        cells = next_cells
        counts.append({"generation": generation, "population": len(cells)})
        events.append({"seq": len(events)+1, "event": "GENERATION_COMPLETE",
                       "generation": generation, "population": len(cells)})
    return {
        "extract_id": "NEBULA-CC-EX-000001",
        "run": "RUN087",
        "mode": "DIGITAL_SIMULATION_ONLY",
        "model": "SYNTHETIC_BINARY_DIVISION_ABSTRACT_GRID",
        "parameters": {"initial_cells": initial_cells, "generations_requested": generations,
                       "max_cells": max_cells, "containment": True},
        "population_by_generation": counts,
        "final_population": counts[-1]["population"],
        "synthetic_cells": cells,
        "event_history": events,
        "stopped_on_limit": stopped,
        "generated_at": datetime.now(timezone.utc).isoformat(),
        "safety": {"biological_action": False, "wet_lab": False, "biological_release": False,
                   "network_access": False, "external_write": False,
                   "clinical_prediction": False}
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--initial-cells", type=int, default=1)
    parser.add_argument("--generations", type=int, default=5)
    parser.add_argument("--max-cells", type=int, default=128)
    parser.add_argument("--output", default="RUN087_SIMULATION_RESULT.json")
    args = parser.parse_args()
    result = simulate(args.initial_cells, args.generations, args.max_cells)
    Path(args.output).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"final_population": result["final_population"],
                      "population_by_generation": result["population_by_generation"],
                      "stopped_on_limit": result["stopped_on_limit"]}, indent=2))

if __name__ == "__main__":
    main()
