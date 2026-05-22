"""Entry point for 16_cellular_automata."""

from __future__ import annotations

import importlib
from typing import Any

ARCH_ID = "16"
ARCH_NAME = "cellular_automata"
PRIMITIVES = ["programmatic"]
_MODULE = "agent_arch_evol.architectures.16_cellular_automata.solver"


def build() -> Any:
    return importlib.import_module(_MODULE).build_solver()


def run(message: str, **kwargs: Any) -> Any:
    solver = importlib.import_module(_MODULE)
    grid = solver.default_grid()
    grid = solver.run_ca(grid, steps=50)
    origin_value = grid[0][0].pathfinding_value
    return {
        "content": origin_value,
        "emerged_path_value": origin_value < float("inf"),
        "goal_value": grid[4][4].pathfinding_value == 0,
        "programmatic_only": True,
    }
