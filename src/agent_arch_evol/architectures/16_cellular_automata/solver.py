"""Pathfinding cellular automata — pure programmatic emergence."""

from __future__ import annotations

import copy
from dataclasses import dataclass, field
from typing import List


@dataclass
class CellAgent:
    type: str  # EMPTY | OBSTACLE | GOAL
    pathfinding_value: float = field(default=float("inf"))

    def update(self, neighbors: List["CellAgent"]) -> None:
        if self.type == "OBSTACLE":
            return
        if self.type == "GOAL":
            self.pathfinding_value = 0
            return
        m = min((n.pathfinding_value for n in neighbors), default=float("inf"))
        self.pathfinding_value = min(self.pathfinding_value, m + 1)


def run_ca(grid: List[List[CellAgent]], steps: int = 50) -> List[List[CellAgent]]:
    for _ in range(steps):
        snapshot = [[copy.deepcopy(c) for c in row] for row in grid]
        rows, cols = len(grid), len(grid[0])
        for r in range(rows):
            for c in range(cols):
                neighbors = []
                for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
                    nr, nc = r + dr, c + dc
                    if 0 <= nr < rows and 0 <= nc < cols:
                        neighbors.append(snapshot[nr][nc])
                grid[r][c].update(neighbors)
    return grid


def default_grid() -> List[List[CellAgent]]:
    grid = [[CellAgent("EMPTY") for _ in range(5)] for _ in range(5)]
    grid[4][4] = CellAgent("GOAL")
    grid[2][2] = CellAgent("OBSTACLE")
    return grid


def build_solver() -> dict:
    return {"name": "16_cellular_automata"}
