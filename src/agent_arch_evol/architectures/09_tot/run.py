"""Entry point for 09_tot."""

from __future__ import annotations

import importlib
from typing import Any

ARCH_ID = "09"
ARCH_NAME = "tot"
PRIMITIVES = ["programmatic", "search"]
_MODULE = "agent_arch_evol.architectures.09_tot.solver"


def build() -> Any:
    return importlib.import_module(_MODULE).build_solver()


def run(message: str, **kwargs: Any) -> Any:
    solver = importlib.import_module(_MODULE)
    path = solver.tot_solve()
    return {
        "content": [s.move_description for s in path] if path else None,
        "solved": path is not None,
        "goal_reached": path[-1].is_goal() if path else False,
        "search_used": True,
    }
