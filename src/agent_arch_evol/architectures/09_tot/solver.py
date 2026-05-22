"""River puzzle ToT — programmatic BFS (LLM optional for proposals)."""

from __future__ import annotations

import copy
from dataclasses import dataclass
from typing import FrozenSet, List, Optional, Tuple


@dataclass(frozen=True)
class PuzzleState:
    left_bank: FrozenSet[str]
    right_bank: FrozenSet[str]
    boat_location: str
    move_description: str = "Initial"

    def is_valid(self) -> bool:
        dangerous = [("wolf", "goat"), ("goat", "cabbage")]
        unguarded = self.left_bank if self.boat_location == "right" else self.right_bank
        return not any({a, b}.issubset(unguarded) for a, b in dangerous)

    def is_goal(self) -> bool:
        return self.right_bank == frozenset({"wolf", "goat", "cabbage"})


def _neighbors(state: PuzzleState) -> List[PuzzleState]:
    items = state.left_bank if state.boat_location == "left" else state.right_bank
    other = state.right_bank if state.boat_location == "left" else state.left_bank
    boat_from = state.boat_location
    boat_to = "right" if boat_from == "left" else "left"
    moves: List[PuzzleState] = []
    candidates = [frozenset()] + [frozenset([x]) for x in items]
    for take in candidates:
        if boat_from == "left":
            new_left = state.left_bank - take
            new_right = state.right_bank | take
        else:
            new_left = state.left_bank | take
            new_right = state.right_bank - take
        if take or True:
            desc = f"Move {','.join(take) or 'farmer alone'} {boat_from}->{boat_to}"
            moves.append(
                PuzzleState(left_bank=new_left, right_bank=new_right, boat_location=boat_to, move_description=desc)
            )
    return moves


def tot_solve() -> Optional[List[PuzzleState]]:
    start = PuzzleState(left_bank=frozenset({"wolf", "goat", "cabbage"}), right_bank=frozenset(), boat_location="left")
    queue: List[Tuple[PuzzleState, List[PuzzleState]]] = [(start, [start])]
    def key(s: PuzzleState) -> tuple:
        return (tuple(sorted(s.left_bank)), tuple(sorted(s.right_bank)), s.boat_location)

    visited = {key(start)}
    while queue:
        state, path = queue.pop(0)
        if state.is_goal():
            return path
        for nxt in _neighbors(state):
            if not nxt.is_valid():
                continue
            k = key(nxt)
            if k in visited:
                continue
            visited.add(k)
            queue.append((nxt, path + [nxt]))
    return None


def build_solver() -> dict:
    return {"name": "09_tot", "solver": "bfs"}
